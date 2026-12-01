"""Lekce 8: nové řádky pandas na malém příkladu (3 měsíce, 2 ETF A a B).

Spuštění (po aktivaci prostředí, viz code/README.md): python code/08_momentum_priklad.py
"""
import pandas as pd

mesicni = pd.DataFrame(
    {"A": [100, 110, 99, 99], "B": [100, 105, 115.5, 127.05]},
    index=pd.date_range("2026-01-31", periods=4, freq="ME"),
)
ret = mesicni.pct_change()
skore = mesicni.pct_change(1)
poradi = skore.rank(axis=1, ascending=False)
vyber = poradi <= 1
w = (vyber.astype(int) / 1).shift(1).fillna(0)
obrat = w.diff().abs().sum(axis=1)
r = (w * ret).sum(axis=1) - obrat * 0.001

for jmeno, x in [("ceny", mesicni), ("skore", skore), ("poradi", poradi), ("vyber", vyber),
                 ("vahy w", w), ("obrat", obrat), ("vynos po nakladu", r.round(4))]:
    print(f"--- {jmeno} ---\n{x}\n")
