"""Lekce 19: stazeni a zarovnani dvou rad pro prvni graf (SPY + 10lety vynos).

Spuštění (po aktivaci prostředí, viz code/README.md):
  python code/18_data.py

Zdroje:
  SPY  -> code/data/SPY.csv (drive stazene z yfinance)
  sazba -> FRED, serie DGS10 (10-Year Treasury Constant Maturity Rate), denni, bez API klice
          FRED je pobocka Federal Reserve Bank of St. Louis; puvodni data vydava
          americké ministerstvo financi (viz RESOURCES.md).

Vystup: code/data/graf_sp500.csv se sloupci SPY, sazba, sazba_vcera.
"""
from pathlib import Path
from io import StringIO

import pandas as pd
import requests

DATA = Path(__file__).parent / "data"
FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10"

print("1) Cena SPY - zadne stahovani, soubor uz mame.")
spy = pd.read_csv(DATA / "SPY.csv", index_col="Date", parse_dates=True)
print(spy[["Close"]].tail(3))
print("   radku:", len(spy))

print("\n2) Desetileta sazba - stahujeme z FRED.")
odpoved = requests.get(FRED_URL, timeout=30)
odpoved.raise_for_status()  # kdyz server odpovi chybou, radsi skoncit
sazba = pd.read_csv(StringIO(odpoved.text), index_col="observation_date", parse_dates=True)
sazba = sazba.replace(".", pd.NA).dropna()  # FRED oznacuje chybejici dny teckou
sazba["DGS10"] = sazba["DGS10"].astype(float)
print(sazba.tail(3))
print("   radku:", len(sazba))

print("\n3) Zarovnani na spolecne dny (inner join).")
df = pd.DataFrame({"SPY": spy["Close"], "sazba": sazba["DGS10"]}).dropna()
print(df.head(4))
print("   spolecnych dnu:", len(df))
print("   od", df.index.min().date(), "do", df.index.max().date())

print("\n4) Sazba se zverejnuje az po uzaverce -> pouzijeme vcerejsi.")
df["sazba_vcera"] = df["sazba"].shift(1)
df = df.dropna()
print(df.head(4))

print("\n5) Ulozeni pro dalsi lekce.")
vystup = DATA / "graf_sp500.csv"
df.to_csv(vystup)
print("   ->", vystup)
