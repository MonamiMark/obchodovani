"""Srovnání koše elektrické infrastruktury se SPY na pevných obdobích."""
import argparse
from pathlib import Path

import pandas as pd

TICKERY = ["GRID", "XLU", "SPY"]
NAKLAD = 0.001
DATA = Path(__file__).parent / "data" / "ai_infrastruktura_2019_2026.csv"
OBDOBI = (
    ("Před rokem 2023", "2019-01-01", "2022-12-31"),
    ("Od roku 2023", "2023-01-01", "2026-11-30"),
    ("Po vydání videa", "2026-07-10", "2026-11-30"),
)


def prubeh_backtestu(ceny, od, do, naklad=NAKLAD):
    """Hodnoty investice z jednotky kapitálu, včetně nákupní a prodejní ztráty."""
    ceny_obdobi = ceny.loc[od:do, TICKERY]
    if len(ceny_obdobi) < 2:
        raise ValueError(f"V období {od} až {do} chybí nejméně dvě společné seance.")
    if ceny_obdobi.isna().any().any() or ceny_obdobi.le(0).any().any():
        raise ValueError(f"V období {od} až {do} chybí platné závěrečné ceny.")

    normalizovane = ceny_obdobi.div(ceny_obdobi.iloc[0])
    normalizovane.insert(0, "Koš", normalizovane[["GRID", "XLU"]].mean(axis=1))
    hodnoty = normalizovane * (1 - naklad)
    hodnoty.iloc[-1] *= 1 - naklad
    return hodnoty


def stahni_data():
    import yfinance as yf

    # Yahoo Finance používá výlučný konec, proto zde 1. prosinec.
    obchodni_data = yf.download(
        TICKERY, start=OBDOBI[0][1], end="2026-12-01",
        interval="1d", auto_adjust=True, progress=False,
    )
    ceny = obchodni_data["Close"].loc[:, TICKERY]
    if ceny.empty or ceny.isna().any().any():
        raise ValueError("Yahoo Finance nedodal úplné společné závěry tří ETF.")
    DATA.parent.mkdir(exist_ok=True)
    ceny.to_csv(DATA)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stahni", action="store_true", help="Stáhne data do code/data.")
    args = parser.parse_args()
    if args.stahni:
        stahni_data()
    if not DATA.exists():
        parser.error("Chybí data. Spusť skript s volbou --stahni.")
    ceny = pd.read_csv(DATA, index_col="Date", parse_dates=True).sort_index()

    for nazev, od, do in OBDOBI:
        hodnoty = prubeh_backtestu(ceny, od, do)
        vynosy = hodnoty.iloc[-1] - 1
        propady = (hodnoty / hodnoty.cummax().clip(lower=1) - 1).min()
        print(f"\n{nazev} | {hodnoty.index[0]:%Y-%m-%d} až {hodnoty.index[-1]:%Y-%m-%d}"
              f" | {len(hodnoty)} závěrů")
        print(f"{'ETF':<8} {'Čistý výnos':>12} {'Proti SPY':>12} {'Max. propad':>12}")
        for fond in hodnoty:
            rozdil = (vynosy[fond] - vynosy["SPY"]) * 100
            print(f"{fond:<8} {vynosy[fond]:>+12.2%} {rozdil:>+8.2f} p. b."
                  f" {propady[fond]:>12.2%}")


if __name__ == "__main__":
    main()
