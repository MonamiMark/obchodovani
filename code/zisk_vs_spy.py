"""Lekce 25: test hrany zisk firem -> SPY na čtvrtletních datech.

Zisk je denně konstantní, proto ho neporovnáváme s denním výnosem. Místo
toho používáme čtvrtletní tabulku:
  rust            - růst zisku oproti předchozímu čtvrtletí (%)
  vysledek_pred   - výnos SPY od předchozího data zveřejnění do tohoto
  vysledek_pot    - výnos SPY od tohoto data zveřejnění do dalšího

Druhý řádek je skutečná předpověď: v době zveřejnění ještě neznáme cenu
za další čtvrtletí. První řádek je jen současný pohyb, ne důkaz směru.
"""
from pathlib import Path

import pandas as pd
import requests

from vztah import korelace, po_rocich, rozdel
from zisky import DATA, FRED_URL, datum_zverejneni, nacti


def priprav_ctvrtleti(zisky):
    """Převede čtvrtletní zisky na tabulku indexovanou datem zveřejnění."""
    q = zisky.copy().sort_index()
    q.index = q.index.map(datum_zverejneni)
    q.index.name = "zverejneni"
    q["rust"] = q["zisk"].pct_change() * 100
    return q


def cena_k_datumum(datumy, denni):
    """Pro každé datum vezme poslední zavřenou cenu SPY, která už je známá."""
    leva = pd.DataFrame(index=pd.DatetimeIndex(datumy)).sort_index()
    prava = denni[["SPY"]].sort_index()
    return pd.merge_asof(
        leva, prava, left_index=True, right_index=True, direction="backward"
    )["SPY"]


def vysledky(ceny):
    """Výnos SPY před zveřejněním a po něm, v procentech."""
    v = pd.DataFrame({"cena": ceny}).sort_index()
    v["vysledek_pred"] = (v["cena"] / v["cena"].shift(1) - 1) * 100
    v["vysledek_pot"] = (v["cena"].shift(-1) / v["cena"] - 1) * 100
    return v[["vysledek_pred", "vysledek_pot"]]


def spoj(zisky, denni):
    """Spojí zisk, jeho růst a dva výnosy SPY do jedné čtvrtletní tabulky."""
    q = priprav_ctvrtleti(zisky)
    t = q.join(vysledky(cena_k_datumum(q.index, denni)))
    t["rok"] = t.index.year
    return t


def main():
    print("1) Zisk neni denni udaj.")
    print("   Jedno ctvrtletni cislo plati ~63 dnu; denni korelace by merila")
    print("   jen to, ze se cislo nemeni. Testujeme proto ctvrtleti.")

    print("\n2) Ctvtletni tabulka z CPROFIT a SPY.")
    odpoved = requests.get(FRED_URL, timeout=30)
    odpoved.raise_for_status()
    zisky = nacti(odpoved.text)
    denni = pd.read_csv(DATA / "graf_sp500_zisky.csv", index_col=0, parse_dates=True)
    t = spoj(zisky, denni)
    print("   ctvrtleti:", len(t), "| od", t.index.min().date(), "do", t.index.max().date())
    print("   poslednich 6 radku (%):")
    print(t[["zisk", "rust", "vysledek_pred", "vysledek_pot"]].tail(6).round(3).to_string())

    print("\n3) Korelace rustu zisku s vyvojem SPY.")
    train, drz = rozdel(t, "2023-01-01")
    print("   par | vse | ladici | nevidene")
    for nazev, y in [
        ("soucasne ctvrtleti", "vysledek_pred"),
        ("nasledujici ctvrtleti", "vysledek_pot"),
    ]:
        c0, n0 = korelace(t, "rust", y)
        c1, n1 = korelace(train, "rust", y)
        c2, n2 = korelace(drz, "rust", y)
        print(f"   {nazev:22s} | {c0:+.3f} ({n0}) | {c1:+.3f} ({n1}) | {c2:+.3f} ({n2})")

    print("\n4) Stabilita po letech (nasledujici ctvrtleti).")
    p = po_rocich(t, "rust", "vysledek_pot")
    p = p[p["n"] > 0]
    p["corr"] = p["corr"].round(3)
    p["n"] = p["n"].astype(int)
    print(p.to_string())
    print("\n   Korelace neni kauzalita; nizky pocet ctvrtleti je maly vzorek.")


if __name__ == "__main__":
    main()
