"""Vstup po průrazu vs. stejný čas na dnech s kladným gapem bez signálu."""
import argparse
from pathlib import Path

import pandas as pd


JADRO = ("AMD", "MU", "NVDA")
POLOVODICE = (*JADRO, "ADI", "AMAT", "ARM", "AVGO", "INTC", "KLAC", "LRCX",
              "MCHP", "MRVL", "NXPI", "ON", "QCOM", "TER", "TSM", "TXN")
DATA = Path(__file__).parent / "data"
NAKLAD = 0.001


def stahni(konec):
    import yfinance as yf

    for interval, zacatek in [("1d", konec - pd.Timedelta(days=450)),
                               ("5m", konec - pd.Timedelta(days=57))]:
        ceny = yf.download(
            list(POLOVODICE), start=zacatek.date(), end=konec.date(),
            interval=interval, prepost=interval == "5m", group_by="ticker",
            auto_adjust=True, progress=False, threads=5,
        )
        if ceny.empty or any(ceny[t]["Close"].dropna().empty for t in POLOVODICE):
            raise SystemExit(f"Neúplné ceny Yahoo Finance pro interval {interval}.")
        ceny.to_csv(DATA / f"pruraz_{interval}.csv")


def kandidati(denni, intradenni):
    """Výstupní výnos pro každý čas vstupu a čas prvního průrazu, pokud nastal."""
    filtr = denni[["Close", "High"]].shift(1)
    filtr["SMA"] = denni["Close"].rolling(200).mean().shift(1)
    vysledky = []
    objemy = []
    for datum, den in intradenni.groupby(intradenni.index.normalize().tz_localize(None)):
        rano = den.between_time("04:00", "09:25")
        seance = den.between_time("09:30", "15:55")
        if len(seance) != 78 or datum not in filtr.index:
            continue
        seance = seance.copy()
        seance.index = seance.index.strftime("%H:%M")
        objem = seance["Volume"].cumsum()
        historie = pd.DataFrame(objemy[-14:])
        objemy.append(objem)
        vcera = filtr.loc[datum]
        if (
            len(historie) < 14 or rano.empty or not vcera["Close"] > vcera["SMA"]
            or seance.at["09:30", "Open"] / vcera["Close"] - 1 < 0.03
        ):
            continue

        zavery = seance["Close"]
        limit = max(rano["High"].max(), vcera["High"])
        vysoky_objem = objem.ge(2 * historie.mean())
        signal = zavery.gt(limit) & zavery.gt(seance["High"].cummax().shift(1)) & vysoky_objem
        # Svíčka značená 10:00 skončí v 10:05. Teprve tehdy lze vstoupit.
        vstup = signal.shift(1, fill_value=False).loc["10:05":"15:30"]
        cista_cena = seance.at["15:55", "Open"] * (1 - NAKLAD)
        vynosy = cista_cena / (seance.loc[vstup.index, "Open"] * (1 + NAKLAD)) - 1
        prvni = vstup[vstup].index.min() if vstup.any() else None
        vysledky.append((datum, prvni, vynosy, vysoky_objem.shift(1, fill_value=False)))
    return vysledky


def porovnej(dny):
    radky = []
    for datum, cas, vynosy, _ in dny:
        if cas is None:
            continue
        # Kontrola může prorazit později, výběr využívá pouze stav k času vstupu.
        kontroly = [
            (jiny_den, jine_vynosy[cas], jiny_objem[cas])
            for jiny_den, jiny_cas, jine_vynosy, jiny_objem in dny
            if jiny_den != datum and (jiny_cas is None or jiny_cas > cas)
        ]
        uvnitr = [vynos for _, vynos, objem in kontroly if objem]
        radky.append((datum.date(), cas, vynosy[cas],
                      ", ".join(str(den.date()) for den, _, _ in kontroly),
                      pd.Series([vynos for _, vynos, _ in kontroly], dtype=float).mean(),
                      len(uvnitr), pd.Series(uvnitr, dtype=float).mean()))
    return pd.DataFrame(radky, columns=[
        "Datum", "ET", "Průraz", "Kontrolní dny", "Bez průrazu",
        "Počet kontrol s objemem", "Bez průrazu při objemu",
    ])


def ceny_syncster(ticker):
    """Seance z jedné cenové řady včetně předobchodní fáze."""
    sloupce = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    cesta = DATA / f"pruraz_syncster_{ticker}.parquet"
    minutove = pd.read_parquet(cesta, columns=["ts", *sloupce]).set_index("ts").sort_index()
    minutove = minutove.tz_convert("America/New_York")
    if minutove.index.has_duplicates:
        raise ValueError(f"{ticker}: duplicitní čas v minutových datech.")
    petiminutove = minutove.resample("5min").agg(sloupce).dropna(subset=["open", "close"])
    petiminutove.columns = petiminutove.columns.str.capitalize()
    seance = petiminutove.between_time("09:30", "15:55")
    denni = seance.groupby(seance.index.normalize().tz_localize(None)).agg(
        High=("High", "max"), Close=("Close", "last"),
    )
    return denni, petiminutove


def delsi_historie():
    useky = (
        ("Celá dostupná historie po zahřátí", "2016-01-01", "2026-10-23"),
        ("Do konce roku 2022", "2016-01-01", "2022-12-31"),
        ("Od roku 2023", "2023-01-01", "2026-10-23"),
        ("Po zveřejnění videa", "2026-06-22", "2026-10-23"),
    )
    vsechny_dny = {}
    for ticker in JADRO:
        denni, petiminutove = ceny_syncster(ticker)
        vsechny_dny[ticker] = kandidati(denni, petiminutove)
        print(f"{ticker}: {denni.index[0].date()} až {denni.index[-1].date()}")
    for nazev, od, do in useky:
        print(f"\n{nazev}")
        casti = []
        for ticker, dny in vsechny_dny.items():
            okno = [den for den in dny if pd.Timestamp(od) <= den[0] <= pd.Timestamp(do)]
            tabulka = porovnej(okno)
            print(f"{ticker}: {len(okno)} kandidátů, {len(tabulka)} signálů")
            for kontrola in ("Bez průrazu", "Bez průrazu při objemu"):
                vypis_porovnani(kontrola, tabulka, kontrola)
            if not tabulka.empty:
                casti.append(tabulka)
        if casti:
            souhrn = pd.concat(casti, ignore_index=True)
            for kontrola in ("Bez průrazu", "Bez průrazu při objemu"):
                vypis_porovnani(f"Celkem – {kontrola}", souhrn, kontrola)


def vypis_porovnani(nazev, obchody, kontrola="Bez průrazu"):
    pary = obchody.dropna(subset=[kontrola])
    if pary.empty:
        print(f"{nazev}: 0 párů")
        return
    rozdily = pary["Průraz"] - pary[kontrola]
    print(f"{nazev}: {len(pary)} párů | průraz {pary['Průraz'].mean():+.2%}"
          f" | kontrola {pary[kontrola].mean():+.2%}"
          f" | průměrný rozdíl {rozdily.mean() * 100:+.2f} p. b."
          f" | medián {rozdily.median() * 100:+.2f} p. b."
          f" | průraz lepší v {(rozdily > 0).sum()} případech")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    zdroj = parser.add_mutually_exclusive_group()
    zdroj.add_argument("--stahni-do", type=pd.Timestamp, help="datum konce stahování (bez tohoto dne)")
    zdroj.add_argument("--syncster", action="store_true", help="delší historie ze souborů Syncster")
    args = parser.parse_args()
    if args.syncster:
        delsi_historie()
        return
    if args.stahni_do:
        stahni(args.stahni_do)
    denni, intradenni = [
        pd.read_csv(DATA / f"pruraz_{interval}.csv", header=[0, 1], index_col=0)
        for interval in ("1d", "5m")
    ]
    denni.index = pd.to_datetime(denni.index)
    intradenni.index = pd.to_datetime(intradenni.index, utc=True).tz_convert("America/New_York")
    print(f"Intradenni data: {intradenni.index[0].date()} až {intradenni.index[-1].date()}")
    vysledky = []
    for ticker in POLOVODICE:
        dny = kandidati(denni[ticker].dropna(), intradenni[ticker].dropna())
        vysledek = porovnej(dny).assign(Ticker=ticker)
        vysledky.append(vysledek)
        print(f"{ticker:5} | {len(dny):2} kandidátů | {len(vysledek):2} průrazů")
    tabulky = [r for r in vysledky if not r.empty]
    if not tabulky:
        return
    obchody = pd.concat(tabulky, ignore_index=True)
    print(obchody.to_string(index=False))
    for nazev, kos in [("Tři původní akcie", JADRO), ("Celý koš", POLOVODICE)]:
        vypis_porovnani(nazev, obchody[obchody["Ticker"].isin(kos)])


if __name__ == "__main__":
    main()
