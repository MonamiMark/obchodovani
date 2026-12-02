"""Překřížení 20denního a 50denního průměru na Apple, nákup při dalším otevření."""
from pathlib import Path

import pandas as pd

from indikatory import sma

DATA = Path(__file__).parent / "data" / "AAPL.csv"
NAKLAD = 0.001
OBDOBI = (
    ("Před rokem 2023", "2017-01-01", "2022-12-31"),
    ("Od roku 2023", "2023-01-01", "2026-11-30"),
    ("Po vydání videa", "2026-09-18", "2026-11-30"),
)


def prubeh_backtestu(ceny, od, do, naklad=NAKLAD, *, rychly=20, pomaly=50):
    """Denní závěrečné ocenění účtů a stav pozice po otevření seance."""
    close, open_ = ceny["Close"], ceny["Open"]
    rozdil = sma(close, rychly) - sma(close, pomaly)
    vcera = rozdil.shift(1)
    nakup = rozdil.gt(0) & vcera.le(0)
    prodej = rozdil.lt(0) & vcera.ge(0)

    # Tržní pokyn vytvořený po závěru je proveden až příští seanci.
    signal = pd.Series(pd.NA, index=ceny.index, dtype="boolean")
    signal.loc[nakup] = True
    signal.loc[prodej] = False
    pozice = signal.shift(1).loc[od:do].ffill().fillna(False)
    vcerejsi_pozice = pozice.shift(1, fill_value=False)
    zmeny = pozice.ne(vcerejsi_pozice)

    # Přes noc se počítá pozice před obchodem, od otevření pozice po obchodu.
    pres_noc = open_.div(close.shift(1)).loc[od:do].where(vcerejsi_pozice, 1)
    pres_den = close.div(open_).loc[od:do].where(pozice, 1)
    ztrata_obchodem = zmeny.map({True: 1 - naklad, False: 1})
    strategie = (pres_noc * ztrata_obchodem * pres_den).cumprod()
    strategie.iloc[-1] *= 1 - naklad * pozice.iloc[-1]

    benchmark = close.loc[od:do].div(open_.loc[od:do].iloc[0]) * (1 - naklad)
    benchmark.iloc[-1] *= 1 - naklad
    return pd.DataFrame({"Strategie": strategie, "Držet AAPL": benchmark, "Pozice": pozice})


def main():
    if not DATA.exists():
        raise SystemExit("Chybí data. Spusť nejdřív: python code/01_stahni_data.py AAPL 11")
    ceny = pd.read_csv(DATA, index_col="Date", parse_dates=True).sort_index()
    if ceny[["Open", "Close"]].isna().any().any() or ceny[["Open", "Close"]].le(0).any().any():
        raise ValueError("Chybí platné otevírací nebo zavírací ceny.")
    for nazev, od, do in OBDOBI:
        vysledek = prubeh_backtestu(ceny, od, do)
        hodnoty = vysledek[["Strategie", "Držet AAPL"]]
        propady = (hodnoty / hodnoty.cummax().clip(lower=1) - 1).min()
        pozice = vysledek["Pozice"]
        nakupy = pozice & ~pozice.shift(1, fill_value=False)
        bez_nakladu = prubeh_backtestu(ceny, od, do, naklad=0)["Strategie"].iloc[-1] - 1
        print(f"\n{nazev} | {hodnoty.index[0]:%Y-%m-%d} až {hodnoty.index[-1]:%Y-%m-%d}")
        for varianta in hodnoty:
            print(f"{varianta:<12} {hodnoty[varianta].iloc[-1] - 1:>+9.2%}"
                  f" | max. propad {propady[varianta]:.2%}")
        print(f"{nakupy.sum()} nákupů | strategie v pozici {pozice.mean():.1%} seancí"
              f" | výnos strategie bez nákladů {bez_nakladu:+.2%}")


if __name__ == "__main__":
    main()
