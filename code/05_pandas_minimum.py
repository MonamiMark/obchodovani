"""Lekce 6: pandas minimum na malém příkladu (7 cen). Spusť a porovnej s vlastním odhadem.

Spuštění (po aktivaci prostředí, viz code/README.md): python code/05_pandas_minimum.py
"""
import pandas as pd

close = pd.Series([100, 102, 99, 101, 105, 104, 108], name="close")
print("1) ceny\n", close.to_list(), "\n")

ret = close.pct_change()
print("2) pct_change(): změna proti včerejšku (zlomek)\n", ret.round(4).to_list(), "\n")

sma3 = close.rolling(3).mean()
print("3) rolling(3).mean(): průměr z posledních 3 cen\n", sma3.round(2).to_list(), "\n")

nad = close > sma3
print("4) close > sma3: je cena nad průměrem? (True/False)\n", nad.to_list(), "\n")

signal = nad.astype(int)
print("5) astype(int): True -> 1, False -> 0\n", signal.to_list(), "\n")

vcera = signal.shift(1)
print("6) shift(1): posun o den dolů, signál z VČEREJŠKA\n", vcera.to_list(), "\n")

vynos = (vcera * ret).fillna(0)
print("7) vcera * ret: výnos jen ve dnech, kdy jsme byli v trhu\n", vynos.round(4).to_list(), "\n")

zmeny = signal.diff().abs()
print("8) diff().abs(): 1 = změna pozice (tady se platí náklad)\n", zmeny.to_list())
