"""Lekce 7: krátkodobá strategie "kup po poklesu" + náklady + zjednodušená česká daň.

Pravidlo: když dnešní pokles ceny je větší než PRAH, koupím na zavíračce a zítra prodám (držím 1 den).
Poctivost: signál se posouvá o den, náklad při každé změně pozice, ladění prahu jen na 1. polovině dat.
Daň (ZJEDNODUŠENĚ, viz lekce 1): pokud roční příjmy z prodejů přesáhnou LIMIT, zdaní se roční zisk sazbou DAN.
Předpoklady: počáteční kapitál 10 000 Kč, měnu (USD/CZK) ignoruji, ročně 15 % (sazba 23 % se neřeší).

Spuštění: code\\.venv\\Scripts\\python code\\07_kratkodoba.py [TICKER] [NAKLAD]
Příklad:  code\\.venv\\Scripts\\python code\\07_kratkodoba.py SPY 0.001
"""
import sys
from pathlib import Path

import pandas as pd

ticker = sys.argv[1] if len(sys.argv) > 1 else "SPY"
NAKLAD = float(sys.argv[2]) if len(sys.argv) > 2 else 0.001
KAPITAL, LIMIT, DAN = 10_000, 100_000, 0.15

df = pd.read_csv(Path(__file__).parent / "data" / f"{ticker}.csv", index_col=0, parse_dates=True)
close = df["Close"]
ret = close.pct_change().fillna(0)


def pozice_pro(prah):
    signal = (ret < -prah).astype(int)       # dnes klesla cena o víc než prah -> chci být v trhu
    return signal.shift(1).fillna(0)         # pozice platí až od zítřka


def vynosy(prah):
    pozice = pozice_pro(prah)
    zmeny = pozice.diff().abs().fillna(0)
    return pozice * ret - zmeny * NAKLAD


def cagr(r):
    return (1 + r).prod() ** (252 / len(r)) - 1


def maxdd(r):
    eq = (1 + r).cumprod()
    return (eq / eq.cummax() - 1).min()


pul = len(close) // 2
prahy = [0.0, 0.005, 0.01, 0.015, 0.02, 0.03]
print(f"{ticker}, náklad {NAKLAD:.2%} na změnu pozice, ladění do {close.index[pul].date()}\n")
print(f"{'práh':>6} | {'ladění':>8} | {'nevidená':>9} | {'obchodů/rok':>11}")
for p in prahy:
    r = vynosy(p)
    obchodu_rok = pozice_pro(p).diff().abs().fillna(0).sum() / (len(close) / 252)
    print(f"{p:>6.1%} | {cagr(r.iloc[:pul]):>8.1%} | {cagr(r.iloc[pul:]):>9.1%} | {obchodu_rok:>11.0f}")

nej = max(prahy, key=lambda p: cagr(vynosy(p).iloc[:pul]))
r = vynosy(nej)
print(f"\nNejlepší práh na ladicích datech: {nej:.1%}")
print(f"  ladění:   strategie {cagr(r.iloc[:pul]):+.1%}  vs kup a drž {cagr(ret.iloc[:pul]):+.1%}")
print(f"  nevidená: strategie {cagr(r.iloc[pul:]):+.1%}  vs kup a drž {cagr(ret.iloc[pul:]):+.1%}")
print(f"  nevidená max drawdown: strategie {maxdd(r.iloc[pul:]):.1%}  vs kup a drž {maxdd(ret.iloc[pul:]):.1%}")

# --- zjednodušená daň na nevidené části (celé roky) ---
poz = pozice_pro(nej)
equity = KAPITAL * (1 + r).cumprod()
prodeje = (poz.diff() == -1)                 # den, kdy se pozice vrací 1 -> 0 = prodej
print(f"\nZjednodušená daň (nevidená část, kapitál {KAPITAL:,} Kč, limit {LIMIT:,} Kč):".replace(",", " "))
print(f"{'rok':>5} | {'zisk Kč':>8} | {'příjmy z prodejů Kč':>20} | {'daň Kč':>7} | {'zisk po dani':>12}")
celkem_hrube = celkem_cisté = 0.0
for rok, cast in r.iloc[pul:].groupby(r.iloc[pul:].index.year):
    if len(cast) < 200:                      # neúplné roky vynecháme
        continue
    zisk = equity.loc[cast.index[-1]] - equity.loc[cast.index[0]]
    prijmy = equity.loc[cast.index][prodeje.loc[cast.index]].sum()
    dan = DAN * zisk if (prijmy > LIMIT and zisk > 0) else 0.0
    celkem_hrube += zisk
    celkem_cisté += zisk - dan
    print(f"{rok:>5} | {zisk:>8.0f} | {prijmy:>20.0f} | {dan:>7.0f} | {zisk - dan:>12.0f}")
print(f"Součet: zisk {celkem_hrube:.0f} Kč, po dani {celkem_cisté:.0f} Kč")
