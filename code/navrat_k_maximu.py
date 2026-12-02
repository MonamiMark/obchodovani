"""Cenová varianta pravidla: nákup v propadu a prodej při novém maximu."""
import argparse
from pathlib import Path

import pandas as pd


SEKTORY = ("XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY")
DATA = Path(__file__).parent / "data" / "navrat_k_maximu.csv"
NAKLAD = 0.001
OBDOBI = (
    ("Starší období", "2012-01-01", "2022-12-31"),
    ("Novější období", "2023-01-01", "2026-11-30"),
    ("Po vydání videa", "2026-11-01", "2026-11-30"),
)


def stahni_data():
    import yfinance as yf

    return yf.download(
        [*SEKTORY, "SPY"], start="2010-12-01", end="2026-12-01",
        auto_adjust=True, progress=False,
    )


def backtest(ceny, od, do, naklad=NAKLAD, *, limit_propadu=None):
    """Rozhodnutí po závěru seance, provedení pokynů na dalším otevření."""
    otevreni = ceny["Open"]
    zaver = ceny["Close"]
    maximum = ceny["High"].rolling(252).max()
    propad = (1 - zaver / maximum).shift(1)
    novy_vrchol = zaver.gt(maximum.shift(1)).shift(1, fill_value=False)
    dny = zaver.loc[od:do].index
    if dny.empty:
        raise ValueError(f"Chybí seance pro období {od} až {do}.")
    hotovost, vrchol = 1.0, 1.0
    pozice = {}
    nakupy = prodeje = 0
    zastaveno = False
    hodnoty = []

    for den in dny:
        dnesni_otevreni = otevreni.loc[den]
        if not zastaveno:
            for ticker in tuple(pozice):
                if novy_vrchol.at[den, ticker]:
                    hotovost += pozice.pop(ticker) * dnesni_otevreni[ticker] * (1 - naklad)
                    prodeje += 1

            ucet = hotovost + sum(kusy * dnesni_otevreni[t] for t, kusy in pozice.items())
            kandidati = propad.loc[den, list(SEKTORY)].sort_values(ascending=False, kind="stable")
            for ticker, pokles in kandidati.items():
                if len(pozice) >= 5 or hotovost <= 1e-12:
                    break
                if ticker in pozice or not 0.075 <= pokles <= 0.70:
                    continue
                rozpocet = min(hotovost, 0.2 * ucet)
                pozice[ticker] = rozpocet / (dnesni_otevreni[ticker] * (1 + naklad))
                hotovost -= rozpocet
                nakupy += 1

        akcie = sum(kusy * zaver.at[den, t] for t, kusy in pozice.items())
        hodnota = hotovost + akcie
        vrchol = max(vrchol, hodnota)
        if limit_propadu is not None and hodnota / vrchol <= 1 - limit_propadu:
            zastaveno = True
        hodnoty.append((hodnota, hotovost / hodnota))

    # Na konci všechny varianty oceňujeme po modelovaném výstupním nákladu.
    prubeh = pd.DataFrame(hodnoty, index=dny, columns=["Strategie", "Podíl hotovosti"])
    prubeh.loc[dny[-1], "Strategie"] -= akcie * naklad
    pasivne = zaver.loc[dny] / otevreni.loc[dny[0]] / (1 + naklad)
    prubeh["Držet sektory"] = pasivne[list(SEKTORY)].mean(axis=1)
    prubeh["Držet SPY"] = pasivne["SPY"]
    prubeh.loc[dny[-1], ["Držet sektory", "Držet SPY"]] *= 1 - naklad
    return prubeh, nakupy, prodeje, zastaveno


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stahni", action="store_true", help="obnovit cenová data z Yahoo Finance")
    args = parser.parse_args()
    ceny = stahni_data() if args.stahni else pd.read_csv(
        DATA, header=[0, 1], index_col=0, parse_dates=True,
    )
    sloupce = pd.MultiIndex.from_product([["Open", "High", "Close"], [*SEKTORY, "SPY"]])
    ceny = ceny.reindex(columns=sloupce).sort_index()
    if ceny.empty or ceny.isna().any().any() or ceny.le(0).any().any():
        raise SystemExit("Neúplné nebo neplatné ceny.")
    if args.stahni:
        DATA.parent.mkdir(exist_ok=True)
        ceny.to_csv(DATA)

    for nazev, od, do in OBDOBI:
        prubeh, nakupy, prodeje, _ = backtest(ceny, od, do)
        hodnoty = prubeh[["Strategie", "Držet sektory", "Držet SPY"]]
        propady = (hodnoty / hodnoty.cummax().clip(lower=1) - 1).min()
        print(f"\n{nazev} | {prubeh.index[0]:%Y-%m-%d} až {prubeh.index[-1]:%Y-%m-%d}")
        for varianta in hodnoty:
            print(f"{varianta:<14} {hodnoty[varianta].iloc[-1] - 1:+.2%}"
                  f" | max. propad {propady[varianta]:.2%}")
        bez_nakladu, *_ = backtest(ceny, od, do, naklad=0)
        s_limitem, _, _, zastaveno = backtest(ceny, od, do, limit_propadu=0.25)
        print(f"{nakupy} nákupů, {prodeje} prodejů | průměrná hotovost"
              f" {prubeh['Podíl hotovosti'].mean():.1%}"
              f" | bez nákladů {bez_nakladu['Strategie'].iloc[-1] - 1:+.2%}"
              f" | s pojistkou {s_limitem['Strategie'].iloc[-1] - 1:+.2%}"
              f" (zastavena: {'ano' if zastaveno else 'ne'})")


if __name__ == "__main__":
    main()
