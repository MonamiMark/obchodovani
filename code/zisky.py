"""Lekce 24: čtvrtletní zisky firem jako měřitelný uzel grafu.

Zdroj: FRED řada CPROFIT (BEA), čtvrtletní, mld USD přepočteno na rok
(sezónně očištěné). Datum v řadě je **začátek čtvrtletí**, ne den zveřejnění.
BEA zveřejňuje zisky zhruba 2–3 měsíce po konci čtvrtletí, výjimečně
později (Q4 2025 až 9. 4. 2026).
Proto používáme opatrné pravidlo: začátek čtvrtletí + 7 měsíců, tedy
konec čtvrtletí + 4 měsíce. Přijdeme o měsíc, ale nikdy nepoužijeme
číslo dřív, než bylo zveřejněno.

Pozor na dvě omezení:
  - CPROFIT pokrývá zisky amerických firem celkem, ne jen firem v S&P 500.
  - Hodnoty ve FRED jsou revidované; stažená historie dnes obsahuje
    i opravy provedené až po prvním zveřejnění.
"""
from io import StringIO
from pathlib import Path

import pandas as pd
import requests

DATA = Path(__file__).parent / "data"
FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPROFIT"
MESICE_ZPOZDENI = 7


def datum_zverejneni(den):
    """Bezpečný den, od kterého smíme čtvrtletní zisk použít."""
    return pd.Timestamp(den) + pd.DateOffset(months=MESICE_ZPOZDENI)


def nacti(text):
    """Z textu CSV z FRED udělá tabulku se sloupcem 'zisk'."""
    tab = pd.read_csv(StringIO(text), index_col=0, parse_dates=True)
    tab = tab.replace(".", pd.NA).dropna()
    return pd.DataFrame({"zisk": tab.iloc[:, 0].astype(float)})


def zarovnej(zisky, denni):
    """Ke každému dni přiřadí naposledy zveřejněný čtvrtletní zisk."""
    pub = zisky.copy()
    pub.index = pub.index.map(datum_zverejneni)
    pub = pub.sort_index()
    v = denni.sort_index().copy()
    return pd.merge_asof(
        v, pub[["zisk"]], left_index=True, right_index=True, direction="backward"
    )


def main():
    print("1) Datum ve FRED neni datum zverejneni (BEA).")
    priklad = pd.DataFrame(
        {
            "ctvrtleti": ["Q4 2025", "Q1 2026", "Q2 2026", "Q3 2026"],
            "ve FRED": ["2025-10-01", "2026-01-01", "2026-04-01", "2026-07-01"],
            "BEA poprve": ["2026-04-09", "2026-05-28", "2026-08-26", "2026-11-25"],
        }
    )
    den = pd.to_datetime(priklad["ve FRED"])
    priklad["+2 mesice"] = (den + pd.DateOffset(months=2)).dt.date
    priklad["+5 mesicu"] = (den + pd.DateOffset(months=5)).dt.date
    priklad["+7 mesicu"] = den.map(datum_zverejneni).dt.date
    priklad["BEA poprve"] = pd.to_datetime(priklad["BEA poprve"]).dt.date
    print(priklad.to_string(index=False))
    print("   +2 mesice je drive nez zverejneni; +5 mesicu take u Q4 2025.")
    print("   Volime +7 mesicu: vzdy az po zverejneni, ale zbytecne pozde.")

    print("\n2) Stazeni CPROFIT z FRED.")
    odpoved = requests.get(FRED_URL, timeout=30)
    odpoved.raise_for_status()
    zisky = nacti(odpoved.text)
    print("   ctvrtleti:", len(zisky), "|", zisky.index.min().date(), "->", zisky.index.max().date())
    print("   posledni 4 ctvrtleti (mld USD, prepocteno na rok):")
    print(zisky.tail(4).round(3).to_string())

    print("\n3) Zarovnani na denni data z lekr 18-21.")
    v = pd.read_csv(DATA / "graf_sp500_rozhodnuti.csv", index_col=0, parse_dates=True)
    v = zarovnej(zisky, v)
    print("   dnu:", len(v), "| dnu se ziskem:", int(v["zisk"].notna().sum()))
    print("   prvni den se ziskem:", v["zisk"].first_valid_index().date())
    print("   ukazka kolem posledni zmeny zisku:")
    print(v.loc["2026-10-29":"2026-11-03", ["vysledek", "zisk"]].round(3).to_string())
    print("   (26. 8. 2026 byl den zverejneni Q2; 1. 11. 2026 je nas bezpecny den.)")

    print("\n4) Ulozeni.")
    vystup = DATA / "graf_sp500_zisky.csv"
    v.to_csv(vystup)
    print("   ->", vystup)
