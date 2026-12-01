"""Lekce 14: z korelace k pravidlu, se striktnim oddelenim hledani a testu.

Spuštění (po aktivaci prostředí, viz code/README.md):
  python code/14_pravidlo.py             -> synteticka data se znamym vztahem
  python code/14_pravidlo.py SPY QQQ     -> realna data z 11_lead_lag.py

Pravidlo se odvozuje POUZE z ladicí poloviny (směr podle korelace posunu 1).
Nevidená polovina se jen vyhodnotí - uz se v ní nic nehledá.
Naklad 0,1 % za kazdou zmenu pozice (jako v lekci 7).
"""
import random
import sys
from pathlib import Path

import pandas as pd

NAKLAD = 0.001


def nahodna_data():
    """B vznikne z vceresiho A + sum - vztah je tam tedy SKUTECNY."""
    rng = random.Random(7)
    n = 2514
    a = [100.0]
    for _ in range(n - 1):
        a.append(a[-1] * (1 + rng.gauss(0, 0.01)))
    b = [100.0]
    for i in range(1, n):
        vcer_a = a[i - 1] / a[i - 2] - 1 if i >= 2 else 0.0
        b.append(b[-1] * (1 + vcer_a + rng.gauss(0, 0.005)))
    return pd.DataFrame({"A": a, "B": b})


def nacti_real(A, B):
    soubor = Path(__file__).parent / "data" / f"lead_lag_{A}_{B}.csv"
    if not soubor.exists():
        sys.exit(f"Není data. Nejdřív: python code/11_lead_lag.py {A} {B} 10")
    return pd.read_csv(soubor, index_col=0, parse_dates=True)[[A, B]]


def rocne(r):
    return (1 + r).prod() ** (252 / len(r)) - 1


def zhodnot(df, A, B, nazev):
    ra, rb = df[A].pct_change().fillna(0), df[B].pct_change().fillna(0)
    pul = len(df) // 2
    korelace = ra.shift(1).corr(rb.iloc[:pul])

    # Pravidlo: smer urci LADICI cast. Kladna korelace -> kup pri rustu A.
    rostlo = ra.shift(1) > 0
    signal = rostlo if korelace > 0 else ~rostlo
    pozice = signal.astype(int)           # uz pouziva VCEREJSI A -> bez vyhledu
    zmeny = pozice.diff().fillna(pozice.iloc[0]).abs()
    strategie = pozice * rb - NAKLAD * zmeny

    print(f"\n{nazev}")
    print(f"  korelace posunu 1 v ladění: {korelace:+.3f}")
    print(f"  pravidlo: kup {B}, když {A} včera {'rostlo' if korelace > 0 else 'kleslo'}")
    print(f"  {'cast':<10} {'strategie':>11} {'kup a drz':>11}")
    for jmeno, od, do in [("ladění", 0, pul), ("nevidená", pul, len(df))]:
        s = rocne(strategie.iloc[od:do])
        b = rocne(rb.iloc[od:do])
        print(f"  {jmeno:<10} {s:>+10.1%} {b:>+11.1%}")


if len(sys.argv) > 2:
    A, B = sys.argv[1], sys.argv[2]
    df = nacti_real(A, B)
    zhodnot(df, A, B, f"REÁLNÁ DATA: {A} -> {B}")
else:
    df = nahodna_data()
    zhodnot(df, "A", "B", "SYNTETICKÁ DATA: A předbíhá B o 1 den (vztah je tam jistě)")

print("\nPravidlo se nesmi nikdy odvozovat z nevidené části - to by byl jen další backtest.")
