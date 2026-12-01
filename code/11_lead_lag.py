"""Lekce 12: měří, zda výnos jedné řady PŘEDBÍHÁ výnos druhé (lead-lag).

Spuštění (po aktivaci prostředí, viz code/README.md):
  python code/11_lead_lag.py [TICKER_A] [TICKER_B] [ROKY]
Příklad:
  python code/11_lead_lag.py SPY QQQ 10

Data z Yahoo Finance (jen na učení). Ticker jsou jen dvě cenové řady, ne doporučení.
Korelace s posunem: x = výnos A posunutý o L dní, y = výnos B téhož dne.
L = 1 znamená „včerejší A versus dnešní B". Ladící polovina slouží k výběru L,
druhá polovina je nevidená – tam se teprve ukáže, zda vztah obstál.
"""
import sys
from pathlib import Path

import pandas as pd
import yfinance as yf

A = sys.argv[1] if len(sys.argv) > 1 else "SPY"
B = sys.argv[2] if len(sys.argv) > 2 else "QQQ"
ROKY = int(sys.argv[3]) if len(sys.argv) > 3 else 10

soubor = Path(__file__).parent / "data" / f"lead_lag_{A}_{B}.csv"
if not soubor.exists():
    stazeno = yf.download([A, B], period=f"{ROKY}y", interval="1d", auto_adjust=True, progress=False)
    if stazeno.empty:
        sys.exit("Data se nepodařilo stáhnout.")
    soubor.parent.mkdir(exist_ok=True)
    stazeno["Close"][[A, B]].dropna().to_csv(soubor)

close = pd.read_csv(soubor, index_col=0, parse_dates=True)[[A, B]]
ret = close.pct_change().fillna(0)
pul = len(ret) // 2

print(f"{A} -> {B}: {len(ret)} dní, ladění do {ret.index[pul].date()}\n")
print(f"{'posun L':>7} | {'ladění':>8} | {'nevidená':>9} | {'celkem':>8}")
vysledky = {}
for L in range(0, 6):
    x = ret[A].shift(L)
    y = ret[B]
    lad = x.iloc[:pul].corr(y.iloc[:pul])
    nev = x.iloc[pul:].corr(y.iloc[pul:])
    cel = x.corr(y)
    vysledky[L] = (lad, nev)
    print(f"{L:>7} | {lad:>8.3f} | {nev:>9.3f} | {cel:>8.3f}")

nej = max(range(1, 6), key=lambda L: abs(vysledky[L][0]))
lad, nev = vysledky[nej]
print(f"\nNejvětší vztah na ladicí části: L={nej} (včerejší {A} -> dnešní {B})")
print(f"  ladění {lad:+.3f}, nevidená {nev:+.3f}")
if abs(nev) < max(0.10, 0.3 * abs(lad)) or lad * nev < 0:
    print("  Pozor: v nevidené části vztah zmizel, zeslábl nebo obrátil znaménko -> hypóza neobstála.")
else:
    print("  Vztah v nevidené části přetrval; teprve teď má smysl zkoušet obchodní pravidlo.")
print("\nKorelace sama o sobě neříká, zda po nákladech zbude zisk. Další krok je pravidlo a backtest.")
