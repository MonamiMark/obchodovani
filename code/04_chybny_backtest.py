"""Lekce 5: SCHVÁLNĚ CHYBNÝ backtest. Najdi chyby dřív, než je ukážu - nebo nech AI, ať je najde.

Spuštění (po aktivaci prostředí, viz code/README.md): python code/04_chybny_backtest.py SPY
"""
import sys
from pathlib import Path

import pandas as pd

ticker = sys.argv[1] if len(sys.argv) > 1 else "SPY"
df = pd.read_csv(Path(__file__).parent / "data" / f"{ticker}.csv", index_col=0, parse_dates=True)
close = df["Close"]
ret = close.pct_change().fillna(0)


def backtest(n):
    signal = (close > close.rolling(n).mean()).astype(int)
    pozice = signal.shift(1).fillna(0)
    return pozice * ret - pozice.diff().abs().fillna(0) * 0.001


def cagr(r):
    return (1 + r).prod() ** (252 / len(r)) - 1


pul=len(close) // 2
v = {n: cagr(backtest(n).iloc[:pul]) for n in range(5, 205, 5)}
nej = max(v, key=v.get)

print(f"SMA {nej}: ladění {v[nej]:.1%}, nevidená {cagr(backtest(nej).iloc[pul:]):.1%}")
print(f"Kup a drž: ladění {cagr(ret.iloc[:pul]):.1%}, nevidená {cagr(ret.iloc[pul:]):.1%}")

