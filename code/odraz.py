"""Lekce 30: odrazové zóny z dokončených poklesů a růstů.

Pokles = souvislá série dnů, kdy Close < předchozí Close.
Vrchol = Close před sérií, dno = poslední Close série.
Velikost poklesu = (vrchol - dno) / vrchol * 100 %.
Pokles je dokončený v den, kdy Close znovu stoupne nebo zůstane.
"""
from pathlib import Path

import numpy as np
import pandas as pd

from vztah import rozdel

DATA = Path(__file__).parent / "data"


def dokoncene_poklesy(close):
    """Na den potvrzení odrazu vrátí velikost dokončeného poklesu v %."""
    out = pd.Series(np.nan, index=close.index, dtype=float)
    in_down = False
    peak = bottom = None
    for i in range(1, len(close)):
        c, prev = close.iloc[i], close.iloc[i - 1]
        if c < prev:
            if not in_down:
                peak = prev
                in_down = True
            bottom = c
        elif in_down:
            out.iloc[i] = (peak - bottom) / peak * 100
            in_down = False
    return out


def dokoncene_rusty(close):
    """Na den potvrzení otočení dolů vrátí velikost dokončeného růstu v %."""
    out = pd.Series(np.nan, index=close.index, dtype=float)
    in_up = False
    trough = top = None
    for i in range(1, len(close)):
        c, prev = close.iloc[i], close.iloc[i - 1]
        if c > prev:
            if not in_up:
                trough = prev
                in_up = True
            top = c
        elif in_up:
            out.iloc[i] = (top - trough) / trough * 100
            in_up = False
    return out


def _prah(dokoncene, okno, metoda):
    """Rolling medián nebo průměr z dokončených hodnot v okně (ignoruje NaN)."""
    hodnoty = dokoncene.values.astype(float)
    out = np.full(len(hodnoty), np.nan)
    for i in range(len(hodnoty)):
        okno_hodnoty = hodnoty[max(0, i - okno + 1): i + 1]
        okno_hodnoty = okno_hodnoty[~np.isnan(okno_hodnoty)]
        if len(okno_hodnoty) == 0:
            continue
        if metoda == "median":
            out[i] = float(np.median(okno_hodnoty))
        else:
            out[i] = float(np.mean(okno_hodnoty))
    return pd.Series(out, index=dokoncene.index)


def priprav(df, okno=60, metoda="median"):
    """Spočítá odrazové signály a výnos dalšího dne."""
    t = df.copy()
    close = t["Close"]
    pok = dokoncene_poklesy(close)
    rus = dokoncene_rusty(close)
    t["pokles_dokoncen"] = pok
    t["rust_dokoncen"] = rus
    t["prah_pokles"] = _prah(pok, okno, metoda)
    t["prah_rust"] = _prah(rus, okno, metoda)

    # aktuální (nedokončený) pokles/růst
    akt_pok = np.full(len(close), np.nan)
    akt_rus = np.full(len(close), np.nan)
    in_down = False
    peak = bottom = None
    in_up = False
    trough = top = None
    for i in range(1, len(close)):
        c, prev = close.iloc[i], close.iloc[i - 1]
        if c < prev:
            if not in_down:
                peak = prev
                in_down = True
            bottom = c
            akt_pok[i] = (peak - bottom) / peak * 100
            in_up = False
        elif c > prev:
            if in_down:
                in_down = False
            if not in_up:
                trough = prev
                in_up = True
            top = c
            akt_rus[i] = (top - trough) / trough * 100
        else:
            in_down = False
            in_up = False
    t["akt_pokles"] = akt_pok
    t["akt_rust"] = akt_rus

    signal = np.zeros(len(close), dtype=float)
    stav = 0  # 0 mimo trh, 1 držím
    for i in range(len(close)):
        ap = akt_pok[i]
        ar = akt_rus[i]
        pp = t["prah_pokles"].iloc[i]
        pr = t["prah_rust"].iloc[i]
        if not np.isnan(ap) and not np.isnan(pp) and ap > pp:
            stav = 1
        if not np.isnan(ar) and not np.isnan(pr) and ar > pr:
            stav = 0
        signal[i] = stav
    t["signal"] = signal
    t["vysledek"] = (close / close.shift(1) - 1) * 100
    t["vysledek_pot"] = t["vysledek"].shift(-1)
    t["vydelek"] = t["signal"] * t["vysledek_pot"]
    if hasattr(t.index, "year"):
        t["rok"] = t.index.year
    else:
        t["rok"] = np.arange(len(t))
    return t


def report(t, ticker, okno, metoda):
    platne = t["vysledek_pot"].notna()
    mask_test = t.index >= pd.Timestamp("2023-01-01")
    print(f"\n== {ticker} | okno {okno} | {metoda} ==")
    for label, mask in [("cele", platne), (">=2023", platne & mask_test)]:
        vzdy = t.loc[mask, "vysledek_pot"]
        vy = t.loc[mask, "vydelek"]
        mimo = int((t.loc[mask, "signal"] == 0).sum())
        print(
            f"  {label:6s} vzdy {ticker:3s} | {vzdy.mean():+.4f}% | suma {vzdy.sum():+.2f}%"
        )
        print(
            f"  {label:6s} odraz    | {vy.mean():+.4f}% | suma {vy.sum():+.2f}% | mimo {mimo}"
        )


def main(ticker="SPY", okno=60):
    df = pd.read_csv(DATA / f"{ticker}.csv", index_col=0, parse_dates=True)
    print(f"Odrazové zóny: {ticker}, {df.index.min().date()} -> {df.index.max().date()}, {len(df)} dni")
    for metoda in ["median", "mean"]:
        t = priprav(df, okno=okno, metoda=metoda)
        report(t, ticker, okno, metoda)
    print("\nPozor: výuka, ne investiční poradenství. Bez poplatků, skluzu, daní.")
