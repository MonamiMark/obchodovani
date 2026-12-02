"""Lekce 28: souhlas více časových oken.

Každé okno se dívá na stejnou cenu, jen na jinou vzdálenost do minulosti.
Výnos okna n: (Close / Close před n dny - 1) * 100.

Souhlas = všechny vybraná okna ukazují stejným směrem:
  nahoru    - všechna okna > 0
  dolu      - všechna okna < 0
  nesouhlas - směry se liší, nebo chybí data
"""
from pathlib import Path

import pandas as pd

from vztah import rozdel

DATA = Path(__file__).parent / "data"


def vynos_okna(df, okna=(5, 20, 60)):
    """Procentní výnos za každé okno, jako sloupce okno_n."""
    v = pd.DataFrame(index=df.index)
    close = df["Close"]
    for n in okna:
        v[f"okno_{n}"] = (close / close.shift(n) - 1) * 100
    return v


def souhlas(v, okna=(5, 20, 60)):
    """Vrátí nahoru/dolu/nesouhlas podle směru všech oken."""
    sloupce = [f"okno_{n}" for n in okna]
    cast = v[sloupce]
    nahoru = (cast > 0).all(axis=1)
    dolu = (cast < 0).all(axis=1)
    platne = cast.notna().all(axis=1)
    s = pd.Series("nesouhlas", index=v.index, dtype="object")
    s[nahoru & platne] = "nahoru"
    s[dolu & platne] = "dolu"
    return s


def priprav(df, okna=(5, 20, 60)):
    """Přidá výnosy oken, souhlas a výnos následujícího dne."""
    t = df.copy()
    v = vynos_okna(t, okna=okna)
    for sl in v.columns:
        t[sl] = v[sl]
    t["souhlas"] = souhlas(t, okna=okna)
    t["vysledek"] = (t["Close"] / t["Close"].shift(1) - 1) * 100
    t["vysledek_pot"] = t["vysledek"].shift(-1)
    t["rok"] = t.index.year
    return t


def _radek(cast, hodnota, nazev):
    m = (cast["souhlas"] == hodnota) & cast["vysledek_pot"].notna()
    n = int(m.sum())
    pr = cast.loc[m, "vysledek_pot"].mean() if n else float("nan")
    return f"   {nazev:18s} | n={n:4d} | dalsi den {pr:+.3f}%"


def main():
    okna_def = (5, 20, 60)
    print("1) Tri casova okna: 5, 20 a 60 dni.")
    print("   Vynos okna n = (Close / Close pred n dny - 1) * 100.")

    df = pd.read_csv(DATA / "SPY.csv", index_col=0, parse_dates=True)
    t = priprav(df, okna=okna_def)
    print(f"\n2) Data: {t.index.min().date()} -> {t.index.max().date()} | {len(t)} dni")
    for h in ["nahoru", "dolu", "nesouhlas"]:
        print(f"   {h:10s}: {int((t['souhlas'] == h).sum())}")

    train, test = rozdel(t, "2023-01-01")
    for nadpis, cast in [("3) Cele obdobi", t), ("4) Ladici <=2022", train), ("5) Nevidena >=2023", test)]:
        print(f"\n{nadpis}")
        for h in ["nahoru", "dolu", "nesouhlas"]:
            print(_radek(cast, h, h))

    print("\n6) Stabilita po letech (souhlas nahoru, n>0).")
    for rok, cast in t.groupby("rok"):
        m = (cast["souhlas"] == "nahoru") & cast["vysledek_pot"].notna()
        n = int(m.sum())
        if n == 0:
            continue
        pr = cast.loc[m, "vysledek_pot"].mean()
        print(f"   {rok}: {pr:+.3f}% (n={n})")

    print("\n   Okna se dívají na stejná čísla jinou vzdáleností; nejsou nezávislá.")
    print("   Vyuka, ne investicni poradenstvi.")
