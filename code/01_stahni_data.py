"""Lekce 2: stáhni denní data a spočítej benchmark "kup a drž".

Spuštění (po aktivaci prostředí, viz code/README.md):  python code/01_stahni_data.py [TICKER] [ROKY]
Příklad:   ... 01_stahni_data.py SPY 10
Data jdou z Yahoo Finance přes neoficiální knihovnu yfinance -> jen na učení, ne na reálné obchodování.
"""
import sys
from pathlib import Path

import yfinance as yf

ticker = sys.argv[1] if len(sys.argv) > 1 else "SPY"
roky = int(sys.argv[2]) if len(sys.argv) > 2 else 10

df = yf.download(ticker, period=f"{roky}y", interval="1d", auto_adjust=True, progress=False)
if df.empty:
    sys.exit(f"Žádná data pro {ticker}")
df.columns = df.columns.get_level_values(0)  # yfinance vrací MultiIndex sloupců

Path(__file__).parent.joinpath("data").mkdir(exist_ok=True)
out = Path(__file__).parent / "data" / f"{ticker}.csv"
df.to_csv(out)

close = df["Close"]
n_roku = (close.index[-1] - close.index[0]).days / 365.25
celkem = close.iloc[-1] / close.iloc[0] - 1
cagr = (1 + celkem) ** (1 / n_roku) - 1
drawdown = (close / close.cummax() - 1).min()

print(f"{ticker}: {len(df)} dní, {close.index[0].date()} až {close.index[-1].date()}")
print(f"Kup a drž: celkem {celkem:+.1%}, ročně {cagr:+.1%}")
print(f"Nejhorší propad od vrcholu (max drawdown): {drawdown:.1%}")
print(f"Uloženo: {out}")
