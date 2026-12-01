"""Lekce 3: jednoduchá strategie "trend filtr" a poctivý backtest.

Pravidlo: když je včerejší zavírací cena nad klouzavým průměrem (SMA) z N dní, jsem v trhu, jinak v hotovosti.
Poctivost: signál se posouvá o 1 den (žádné vidění do budoucnosti), každá změna pozice stojí NAKLAD,
data se dělí na ladicí (první polovina) a nevidenou (druhá polovina).

Spuštění (po aktivaci prostředí, viz code/README.md): python code/02_backtest.py [TICKER]   (data musí být stažená skriptem 01)
"""
import sys
from pathlib import Path

import pandas as pd

NAKLAD = 0.001  # 0,1 % z hodnoty obchodu na každou změnu pozice (předpoklad: spread + provize)
ticker = sys.argv[1] if len(sys.argv) > 1 else "SPY"
df = pd.read_csv(Path(__file__).parent / "data" / f"{ticker}.csv", index_col=0, parse_dates=True)
close = df["Close"]
ret = close.pct_change().fillna(0)


def backtest(n: int) -> pd.Series:
    """Denní výnosy strategie po nákladech."""
    signal = (close > close.rolling(n).mean()).astype(int).shift(1).fillna(0)
    zmeny = signal.diff().abs().fillna(0)
    return signal * ret - zmeny * NAKLAD


def cagr(r: pd.Series) -> float:
    roky = len(r) / 252
    return (1 + r).prod() ** (1 / roky) - 1


def maxdd(r: pd.Series) -> float:
    eq = (1 + r).cumprod()
    return (eq / eq.cummax() - 1).min()


pul = len(close) // 2
ladeni, nevidene = slice(None, pul), slice(pul, None)
okna = [10, 20, 50, 100, 150, 200]

print(f"{ticker}: {close.index[0].date()} až {close.index[-1].date()}, náklad {NAKLAD:.1%} na změnu pozice")
print(f"Ladicí část končí {close.index[pul].date()}\n")
print(f"{'SMA':>5} | {'ladění CAGR':>11} | {'nevidená CAGR':>13} | {'nevidená maxDD':>14} | obchodů")
vysl = {}
for n in okna:
    r = backtest(n)
    vysl[n] = r
    pocet = int(((close > close.rolling(n).mean()).astype(int).diff().abs().fillna(0)).sum())
    print(f"{n:>5} | {cagr(r.iloc[ladeni]):>11.1%} | {cagr(r.iloc[nevidene]):>13.1%} | {maxdd(r.iloc[nevidene]):>14.1%} | {pocet}")

nej = max(okna, key=lambda n: cagr(vysl[n].iloc[ladeni]))
bh = ret
print(f"\nNejlepší okno na ladicích datech: SMA {nej}")
print(f"  ladění:   strategie {cagr(vysl[nej].iloc[ladeni]):+.1%}  vs  kup a drž {cagr(bh.iloc[ladeni]):+.1%}")
print(f"  nevidená: strategie {cagr(vysl[nej].iloc[nevidene]):+.1%}  vs  kup a drž {cagr(bh.iloc[nevidene]):+.1%}")
print(f"  nevidená maxDD: strategie {maxdd(vysl[nej].iloc[nevidene]):.1%}  vs  kup a drž {maxdd(bh.iloc[nevidene]):.1%}")
