"""Lekce 5: SCHVÁLNĚ CHYBNÝ backtest – tři chyby k nalezení.

Tohle je původní cvičná verze. Tvoje opravená verze je v 04_chybny_backtest.py.

Chyby:
  1) signál se použije hned ten den (chybí shift(1)) -> vidění do budoucnosti
  2) neodečítají se náklady při změně pozice
  3) nejlepší okno se vybírá na stejných datech, na kterých se hlásí výnos

Spuštění (po aktivaci prostředí, viz code/README.md): python code/04_chybny_backtest_puvodni.py SPY
"""
import sys
from pathlib import Path

import pandas as pd

ticker = sys.argv[1] if len(sys.argv) > 1 else "SPY"
df = pd.read_csv(Path(__file__).parent / "data" / f"{ticker}.csv", index_col=0, parse_dates=True)
close = df["Close"]
ret = close.pct_change().fillna(0)


def backtest(n):
    signal = (close > close.rolling(n).mean()).astype(int)  # CHYBA 1: chybí .shift(1)
    return signal * ret                                     # CHYBA 2: chybí náklady


def cagr(r):
    return (1 + r).prod() ** (252 / len(r)) - 1


v = {n: cagr(backtest(n)) for n in range(5, 205, 5)}        # CHYBA 3: ladění = hodnocení
nej = max(v, key=v.get)

print(f"SMA {nej}: ročně {v[nej]:.1%}")
print(f"Kup a drž: ročně {cagr(ret):.1%}")
