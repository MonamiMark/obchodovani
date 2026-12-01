"""Lekce 13: kontrola, zda výsledek neni díky jedinému výjimečnému roku.

Spuštění (po aktivaci prostředí, viz code/README.md):
  python code/13_jeden_rok.py [TICKER_A] [TICKER_B]
Příklad:
  python code/13_jeden_rok.py SPY QQQ

Používá data, která už stáhl 11_lead_lag.py. Postup:
pro každý rok zvlášť ho vyřadí z ladicí poloviny a znovu změří korelaci
posunu 1. Když jeden rok udělá celý výsledek, bude to v tabulce vidět.
"""
import sys
from pathlib import Path

import pandas as pd

A = sys.argv[1] if len(sys.argv) > 1 else "SPY"
B = sys.argv[2] if len(sys.argv) > 2 else "QQQ"
soubor = Path(__file__).parent / "data" / f"lead_lag_{A}_{B}.csv"

if not soubor.exists():
    sys.exit(f"Není data. Nejdřív spusť: python code/11_lead_lag.py {A} {B} 10")

df = pd.read_csv(soubor, index_col=0, parse_dates=True)
x = df[A].pct_change().shift(1)   # včerejší výnos A
y = df[B].pct_change()            # dnešní výnos B
ladici = df.index < df.index[len(df) // 2]

zaklad = x[ladici].corr(y[ladici])
print(f"{A} -> {B}: korelace posunu 1 v ladění = {zaklad:+.3f}\n")
print("Když vyndám jeden rok, korelace klesne/stoupne na:")
print(f"{'vyřazený rok':>13} | {'korelace':>9} | {'rozdíl':>8}")
print("-" * 38)

rozpeti = []
for rok in sorted(set(df.index[ladici].year)):
    bez = ladici & (df.index.year != rok)
    k = x[bez].corr(y[bez])
    rozpeti.append((abs(k - zaklad), rok, k))
    print(f"{rok:>13} | {k:>+9.3f} | {k - zaklad:>+8.3f}")

nejvetsi, rok, k = max(rozpeti)
print(f"\nNejvětší vliv má rok {rok}: bez něj je korelace {k:+.3f} (byla {zaklad:+.3f}).")
if nejvetsi > 0.5 * abs(zaklad):
    print("Takže jeden rok mění výsledek o více než polovinu -> NENÍ to stabilní pravidlo.")
else:
    print("Žádný jediný rok výsledek neovládá -> vztah je aspoň rozložený napříč lety.")
