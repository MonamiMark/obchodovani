"""Lekce 27: býčí pohlcení jako vztah dvou svíček.

Svíčka = čtyři čísla za jedno časové okno: Open (otevření), High (maximum),
Low (minimum), Close (zavření). Tělo svíčky je úsek mezi Open a Close.

Býčí pohlcení:
  - včerejší svíčka je červená: Close < Open
  - dnešní svíčka je zelená:   Close > Open
  - dnešní tělo pohlcuje včerejší: Open <= včerejší Close a Close >= včerejší Open

Signál se pozná až na závěru dnešního dne. Výsledek měříme proto až další den.
"""
from pathlib import Path

import pandas as pd

from vztah import korelace, po_rocich, rozdel

DATA = Path(__file__).parent / "data"


def je_pohlceni(df):
    """Vrátí True na řádcích, kde dnešní svíčka býčím způsobem pohlcuje včerejší."""
    o, c = df["Open"], df["Close"]
    po, pc = o.shift(1), c.shift(1)
    cervena = pc < po
    zelena = c > o
    obali = (o <= pc) & (c >= po)
    return (cervena & zelena & obali).fillna(False)


def nad_ma(df, okno=20):
    """True, když je zavírací cena nad klouzavým průměrem posledních `okno` dní."""
    prumer = df["Close"].rolling(okno).mean()
    nad = df["Close"] > prumer
    return nad.where(prumer.notna())


def priprav(df):
    """Přidá denní výnos, signál pohlcení, MA20 filtr a výnos následujícího dne."""
    t = df.copy()
    t["vysledek"] = (t["Close"] / t["Close"].shift(1) - 1) * 100
    t["pohlceni"] = je_pohlceni(t)
    t["nad_ma20"] = nad_ma(t, okno=20)
    t["vysledek_pot"] = t["vysledek"].shift(-1)
    t["rok"] = t.index.year
    return t


def _souhrn(cast, maska, nazev):
    vzor = cast[maska & cast["vysledek_pot"].notna()]
    bez = cast[~maska & cast["vysledek_pot"].notna()]
    return (
        f"   {nazev:24s} | n={len(vzor):4d} | "
        f"prumer po vzoru {vzor['vysledek_pot'].mean():+.3f}% | "
        f"ostatni dny {bez['vysledek_pot'].mean():+.3f}%"
    )


def main():
    print("1) Svíčka = 4 čísla: Open, High, Low, Close.")
    print("   Býčí pohlcení = včerejší červená + dnešní zelená + dnešní tělo pohlcuje včerejší.")

    df = pd.read_csv(DATA / "SPY.csv", index_col=0, parse_dates=True)
    t = priprav(df)
    print(f"\n2) Data: {t.index.min().date()} -> {t.index.max().date()} | {len(t)} dní")
    print(f"   pohlcení: {int(t['pohlceni'].sum())} z {len(t)}")

    maska = t["pohlceni"]
    print("\n3) Výnos následujícího dne (v %).")
    print(_souhrn(t, maska, "vse"))
    train, test = rozdel(t, "2023-01-01")
    print(_souhrn(train, train["pohlceni"], "ladici <=2022"))
    print(_souhrn(test, test["pohlceni"], "nevidena >=2023"))

    print("\n4) Kombinace dvou časových oken: denní pohlcení + cena nad 20denním průměrem.")
    nad = t["nad_ma20"].fillna(False)
    combo = t["pohlceni"] & nad
    print(_souhrn(t, combo, "pohlceni + nad MA20"))
    print(_souhrn(train, train["pohlceni"] & train["nad_ma20"].fillna(False), "ladici <=2022"))
    print(_souhrn(test, test["pohlceni"] & test["nad_ma20"].fillna(False), "nevidena >=2023"))

    print("\n5) Stabilita po letech (pohlcení, n>0).")
    for rok, cast in t.groupby("rok"):
        m = cast["pohlceni"] & cast["vysledek_pot"].notna()
        n = int(m.sum())
        if n == 0:
            continue
        pr = cast.loc[m, "vysledek_pot"].mean()
        print(f"   {rok}: {pr:+.3f}% (n={n})")

    print("\n   Korelace neni kauzalita; maly pocet vzoru = maly vzorek.")
    print("   Vyuka, ne investicni poradenstvi.")
