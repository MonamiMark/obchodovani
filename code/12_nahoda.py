"""Lekce 13: validator - co udela "nejlepsi posun", kdyz data jsou cista nahoda.

Spuštění (po aktivaci prostředí, viz code/README.md): python code/12_nahoda.py

Vygeneruje DVE NEZAVISLE nahodne cenove rady. Zkazi nema zadny vztah.
Pak na nich spusti presne ten samy postup jako 11_lead_lag.py:
vybrat nejlepsi posun z 1-5 na prvni polovine a podivat se na druhou.
"""
import random

import pandas as pd

DNI = 2514  # stejne jako v nasich datech
POCET_POKUSU = 8


def nahodne_ceny(seed):
    """Dve nezavisle rady - zadnejsi vztah neexistuje."""
    rng = random.Random(seed)
    a, b = [100.0], [100.0]
    for _ in range(DNI):
        a.append(a[-1] * (1 + rng.gauss(0, 0.01)))
        b.append(b[-1] * (1 + rng.gauss(0, 0.01)))
    return pd.Series(a), pd.Series(b)


def zkus(seed):
    a, b = nahodne_ceny(seed)
    ra, rb = a.pct_change().fillna(0), b.pct_change().fillna(0)
    pul = len(ra) // 2
    vysledky = {}
    for L in range(1, 6):
        x, y = ra.shift(L), rb
        vysledky[L] = (x.iloc[:pul].corr(y.iloc[:pul]), x.iloc[pul:].corr(y.iloc[pul:]))
    nej = max(vysledky, key=lambda L: abs(vysledky[L][0]))
    lad, nev = vysledky[nej]
    return nej, lad, nev


print(f"{'pokus':>6} | {'nejposun':>9} | {'ladění':>8} | {'nevidená':>9}")
print("-" * 42)
for seed in range(1, POCET_POKUSU + 1):
    nej, lad, nev = zkus(seed)
    print(f"{seed:>6} | {nej:>9} | {lad:>+8.3f} | {nev:>+9.3f}")

print("\nVsechny rady byly nezavisle. Zadny skutecny vztah v nich NENI.")
print("Predstav si to jako kontrolu: umi nas postup najít 'objev' i v sumu?")
