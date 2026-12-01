"""Lekce 7: tvůj příklad se 4 cenami. Změň ceny a sleduj, co se stane.

Spuštění (po aktivaci prostředí, viz code/README.md): python code/06_priklad_4_dny.py
"""
import pandas as pd

NAKLAD = 0.001  # 0,1 % z hodnoty obchodu při každé změně pozice (předpoklad)


def priklad(ceny):
    close = pd.Series(ceny, dtype=float)
    ret = close.pct_change()
    sma3 = close.rolling(3).mean()
    signal = (close > sma3).astype(int)          # 1 = "chci být v trhu" (rozhodnuto na zavíračce toho dne)
    pozice = signal.shift(1).fillna(0)           # pozice, kterou jsem DOOPRAVDY držel ten den
    zmena = pozice.diff().abs().fillna(0)        # 1 = nákup nebo prodej
    vynos = (pozice * ret).fillna(0) - zmena * NAKLAD
    print(f"ceny      {list(close)}")
    print(f"sma3      {[None if pd.isna(x) else round(x, 2) for x in sma3]}")
    print(f"signal    {signal.tolist()}")
    print(f"pozice    {pozice.astype(int).tolist()}   <- signal posunutý o den")
    print(f"změna     {zmena.astype(int).tolist()}   <- tady se platí náklad")
    print(f"ret       {[None if pd.isna(x) else round(x, 4) for x in ret]}")
    print(f"výnos     {[round(x, 4) for x in vynos]}   <- po nákladu")
    print(f"celkem    {(1 + vynos).prod() - 1:+.2%}\n")


print("A) ceny 10, 10, 11, 12 (držím)")
priklad([10, 10, 11, 12])
print("B) ceny 10, 10, 11, 10 (poslední den signál zmizí)")
priklad([10, 10, 11, 10])
