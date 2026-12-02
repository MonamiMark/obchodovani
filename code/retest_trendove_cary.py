"""Měří přínos čekání na návrat k proražené klesající trendové čáře."""
import argparse
from pathlib import Path

import pandas as pd


TICKERY = ("SPY", "QQQ", "GLD", "XLE")
DATA = Path(__file__).parent / "data" / "retest_trendove_cary.csv"
NAKLAD = 0.001
DRZENI = 20


def prurazy(ceny):
    highs = ceny["High"].to_numpy()
    closes = ceny["Close"].to_numpy()
    vrcholy = []
    pouzite = set()
    for i in range(4, len(ceny)):
        # Vrchol svíčky j lze znát teprve po zavření svíčky j+2.
        j = i - 2
        if highs[j] > max(highs[j - 2:j]) and highs[j] > max(highs[j + 1:i + 1]):
            vrcholy.append(j)
        if len(vrcholy) < 2:
            continue
        a, b = vrcholy[-2:]
        if (a, b) in pouzite or b - a < 5 or i - a > 60 or highs[b] >= highs[a]:
            continue
        sklon = (highs[b] - highs[a]) / (b - a)
        vcera = highs[b] + (i - 1 - b) * sklon
        dnes = vcera + sklon
        if closes[i - 1] <= vcera and closes[i] > dnes and all(
            closes[k] <= highs[a] + (k - a) * sklon for k in range(a + 1, i - 1)
        ):
            pouzite.add((a, b))
            yield i, dnes, sklon


def porovnani(ceny):
    high, low, close = (ceny[k] for k in ("High", "Low", "Close"))
    vcera = close.shift(1)
    tr = pd.concat([high - low, (high - vcera).abs(), (low - vcera).abs()], axis=1).max(axis=1)
    atr = tr.rolling(14).mean().to_numpy()
    oteviraci = ceny["Open"].to_numpy()
    vysledky = []
    for i, cara, sklon in prurazy(ceny):
        if i < 13 or i + 1 + DRZENI >= len(ceny):
            continue
        # Obě varianty vystoupí na stejném otevření, 20 seancí po přímém vstupu.
        vystup = oteviraci[i + 1 + DRZENI] * (1 - NAKLAD)
        ihned = vystup / (oteviraci[i + 1] * (1 + NAKLAD)) - 1
        retest = None
        tolerance = 0.25 * atr[i]
        for den in range(i + 1, i + 11):
            uroven = cara + (den - i) * sklon
            if close.iat[den] < uroven - tolerance:
                break
            if low.iat[den] <= uroven + tolerance and close.iat[den] >= uroven:
                retest = vystup / (oteviraci[den + 1] * (1 + NAKLAD)) - 1
                break
        vysledky.append((ceny.index[i], ceny.index[i + 1 + DRZENI], ihned, retest))
    return pd.DataFrame(vysledky, columns=["Průraz", "Výstup", "Hned", "Retest"])


def kontrolni_dny(ceny, signaly, od, do):
    """Výnos na signál proti stejnému ETF, čtvrtletí a stavu vůči 50dennímu SMA."""
    oteviraci = ceny["Open"].loc[od:do]
    close = ceny["Close"]
    sma = close.rolling(50).mean().loc[od:do]
    dny = pd.DataFrame({
        "vynos": oteviraci.shift(-1 - DRZENI) * (1 - NAKLAD)
        / (oteviraci.shift(-1) * (1 + NAKLAD)) - 1,
        "nad_sma": close.loc[od:do].gt(sma),
        "ctvrtleti": oteviraci.index.to_period("Q"),
        "pruraz": oteviraci.index.isin(signaly),
    }).loc[sma.notna()].dropna()
    kontroly = dny.loc[~dny["pruraz"]].groupby(["ctvrtleti", "nad_sma"])["vynos"].mean()
    return dny.loc[dny["pruraz"], ["vynos", "ctvrtleti", "nad_sma"]].join(
        kontroly.rename("kontrola"), on=["ctvrtleti", "nad_sma"],
    ).dropna()[["vynos", "kontrola"]]


def obchodni_ucet(ceny, signaly, od, do, naklad):
    """Jedna kapitálová část účtu, otevřená nejvýše jedna pozice."""
    okno = ceny.loc[od:do]
    vstupy = pd.Series(okno.index.isin(signaly), index=okno.index).shift(1, fill_value=False)
    hotovost, kusy = 1.0, 0.0
    planovany_vystup = None
    obchody = 0
    zaznamy = []
    for i, (signal, o, c) in enumerate(zip(vstupy, okno["Open"], okno["Close"])):
        if i == planovany_vystup:
            hotovost = kusy * o * (1 - naklad)
            kusy = 0.0
        if signal and not kusy:
            kusy = hotovost / (o * (1 + naklad))
            hotovost = 0.0
            planovany_vystup = i + DRZENI
            obchody += 1
        zaznamy.append((hotovost + kusy * c, hotovost))
    prubeh = pd.DataFrame(zaznamy, index=okno.index, columns=["ucet", "hotovost"])
    prubeh.iloc[-1, 0] -= kusy * okno["Close"].iloc[-1] * naklad
    return prubeh, obchody


def vytiskni_ucet(nazev, hodnoty):
    roky = (hodnoty.index[-1] - hodnoty.index[0]).days / 365.25
    konec = hodnoty.iloc[-1]
    propad = (hodnoty / hodnoty.cummax().clip(lower=1) - 1).min()
    print(f"{nazev} | celkem {konec - 1:+.2%} | ročně {konec ** (1 / roky) - 1:+.2%}"
          f" | max. propad {propad:.2%}")


def porovnej_ziskovost(ceny):
    ceny = {ticker: ceny[ticker].dropna() for ticker in TICKERY}
    signaly = {
        ticker: rada.index[[i for i, _, _ in prurazy(rada)]]
        for ticker, rada in ceny.items()
    }
    for od, do in [("2005-01-01", "2022-12-31"), ("2023-01-01", "2026-11-30"),
                   ("2005-01-01", "2026-11-30")]:
        print(f"\n{od} až {do}")
        pary = pd.concat({
            ticker: kontrolni_dny(rada, signaly[ticker], od, do) for ticker, rada in ceny.items()
        })
        for nazev, skupina in [*pary.groupby(level=0), ("Celkem", pary)]:
            rozdil = skupina["vynos"] - skupina["kontrola"]
            print(f"{nazev}: {len(skupina)} srovnání | průraz {skupina['vynos'].mean():+.2%}"
                  f" | kontrola {skupina['kontrola'].mean():+.2%}"
                  f" | rozdíl {rozdil.mean() * 100:+.2f} p. b."
                  f" | medián {rozdil.median() * 100:+.2f} p. b.")

        for naklad in (NAKLAD, 2 * NAKLAD):
            ucty = [obchodni_ucet(rada, signaly[ticker], od, do, naklad)
                    for ticker, rada in ceny.items()]
            celkem = sum(ucet for ucet, _ in ucty) / len(ucty)
            vytiskni_ucet(f"Průraz, náklad {naklad:.1%} za stranu", celkem["ucet"])
        print(f"{sum(n for _, n in ucty)} nákupů | průměrná hotovost"
              f" {(celkem['hotovost'] / celkem['ucet']).mean():.1%} při dvojích nákladech")

        pasivne = {}
        for ticker, rada in ceny.items():
            okno = rada.loc[od:do]
            hodnoty = okno["Close"] / (okno["Open"].iloc[0] * (1 + NAKLAD))
            hodnoty.iloc[-1] *= 1 - NAKLAD
            pasivne[ticker] = hodnoty
        kos = pd.DataFrame(pasivne).mean(axis=1)
        vytiskni_ucet("Držet stejný koš", kos)
        vytiskni_ucet("Na začátku 40 % koš, 60 % hotovost", 0.6 + 0.4 * kos)
        vytiskni_ucet("Držet SPY", pasivne["SPY"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stahni", action="store_true")
    parser.add_argument("--ziskovost", action="store_true", help="kontrola bez signálu a simulace účtu")
    args = parser.parse_args()
    if args.stahni:
        import yfinance as yf

        ceny = yf.download(list(TICKERY), start="2005-01-01", end="2026-12-01",
                           group_by="ticker", auto_adjust=True, progress=False)
        if ceny.empty or any(ceny[t]["Close"].dropna().empty for t in TICKERY):
            raise SystemExit("Neúplná data.")
        DATA.parent.mkdir(exist_ok=True)
        ceny.to_csv(DATA)
    else:
        ceny = pd.read_csv(DATA, header=[0, 1], index_col=0, parse_dates=True)

    if args.ziskovost:
        porovnej_ziskovost(ceny)
        return

    souhrn = pd.concat([porovnani(ceny[t].dropna()).assign(Ticker=t) for t in TICKERY])
    for od, do in [("2005-01-01", "2022-12-31"), ("2023-01-01", "2026-11-30"),
                   ("2026-10-30", "2026-11-30")]:
        print(f"\n{od} až {do}")
        cast = souhrn[souhrn["Průraz"].ge(od) & souhrn["Výstup"].le(do)]
        if cast.empty:
            print("Žádný průraz s dokončeným výstupem v tomto období.")
            continue
        for ticker, radky in [*(cast.groupby("Ticker")), ("Celkem", cast)]:
            pary = radky.dropna(subset=["Retest"])
            rozdil = pary["Retest"] - pary["Hned"]
            print(f"{ticker:6} | průrazy {len(radky):3} | retesty {len(pary):3}"
                  f" | hned {radky['Hned'].mean():+.2%}"
                  f" | retest/hotovost {radky['Retest'].fillna(0).mean():+.2%}"
                  f" | retest při vstupu {pary['Retest'].mean():+.2%}"
                  f" | rozdíl v párech {rozdil.mean() * 100:+.2f} p. b."
                  f" | medián {rozdil.median() * 100:+.2f} p. b."
                  f" | lepší v {(rozdil > 0).sum()} párech")


if __name__ == "__main__":
    main()
