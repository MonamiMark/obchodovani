"""Lekce 26: inflace (CPI) jako měřitelný uzel grafu.

Zdroj: FRED řada CPIAUCSL (BLS), měsíční, index 1982–84 = 100.
Datum v řadě je **první den měsíce**, ne den zveřejnění. BLS zveřejňuje
CPI kolem 10.–14. dne následujícího měsíce, proto používáme opatrné
pravidlo: první den měsíce + 1 měsíc + 15 dní. Přijdeme o pár dní, ale
nikdy nepoužijeme číslo dřív, než mohlo být zveřejněno.

Testujeme hranu inflace -> sazba: zda vyšší meziroční CPI doprovází
zvýšení sazby v bazických bodech (bp = setina procentního bodu).
"""
from io import StringIO
from pathlib import Path

import pandas as pd
import requests

from vztah import korelace, po_rocich, rozdel

DATA = Path(__file__).parent / "data"
FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL"


def datum_zverejneni(den):
    """Bezpečný den, od kterého smíme měsíční CPI použít."""
    return pd.Timestamp(den) + pd.DateOffset(months=1) + pd.Timedelta(days=15)


def nacti_cpi(text):
    """Z textu CSV z FRED udělá měsíční řadu pojmenovanou 'cpi'."""
    tab = pd.read_csv(StringIO(text), index_col=0, parse_dates=True)
    tab = tab.replace(".", pd.NA).dropna()
    return tab.iloc[:, 0].astype(float).rename("cpi")


def inflace(cpi):
    """Meziroční změna CPI v procentech."""
    return (cpi / cpi.shift(12) - 1) * 100


def sazba_k_datumum(datumy, denni):
    """Pro každé datum poslední známá sazba – nikdy ne z budoucnosti."""
    leva = pd.DataFrame(index=pd.DatetimeIndex(datumy)).sort_index()
    prava = denni[["sazba"]].sort_index()
    return pd.merge_asof(
        leva, prava, left_index=True, right_index=True, direction="backward"
    )["sazba"]


def priprav(cpi, denni):
    """Spojuje CPI a sazbu do tabulky indexované datem zveřejnění."""
    pub = pd.DataFrame({"inflace": inflace(cpi)}).dropna().copy()
    pub.index = pub.index.map(datum_zverejneni)
    pub.index.name = "zverejneni"
    pub = pub.sort_index()
    pub["sazba"] = sazba_k_datumum(pub.index, denni).values
    pub["zmena_sazby_bp"] = pub["sazba"].diff() * 100
    pub["rok"] = pub.index.year
    return pub


def main():
    print("1) CPI neni denni udaj a datum v FRED neni datum zverejneni.")
    print("   Mesic 2026-10 -> bezpecne 2026-11-16 (BLS zverejnil 10. 11.).")

    print("\n2) Stazeni CPI z FRED.")
    odpoved = requests.get(FRED_URL, timeout=30)
    odpoved.raise_for_status()
    cpi = nacti_cpi(odpoved.text)
    print("   mesicu:", len(cpi), "|", cpi.index.min().date(), "->", cpi.index.max().date())
    print("   poslednich 4 hodnot CPI:")
    print(cpi.tail(4).round(3).to_string())

    print("\n3) Zarovnani na denni sazbu.")
    denni = pd.read_csv(DATA / "graf_sp500_zisky.csv", index_col=0, parse_dates=True)
    t = priprav(cpi, denni)
    t["zmena_dalsi_bp"] = t["zmena_sazby_bp"].shift(-1)
    print("   radku:", len(t), "|", t.index.min().date(), "->", t.index.max().date())
    print("   poslednich 6 radku:")
    print(t[["inflace", "sazba", "zmena_sazby_bp"]].tail(6).round(3).to_string())

    print("\n4) Korelace inflace se zmenou sazby (bazicke body).")
    train, drz = rozdel(t, "2023-01-01")
    print("   par | vse | ladici | nevidene")
    for nazev, y in [
        ("stejny mesic", "zmena_sazby_bp"),
        ("dalsi mesic", "zmena_dalsi_bp"),
    ]:
        c0, n0 = korelace(t, "inflace", y)
        c1, n1 = korelace(train, "inflace", y)
        c2, n2 = korelace(drz, "inflace", y)
        print(f"   {nazev:14s} | {c0:+.3f} ({n0}) | {c1:+.3f} ({n1}) | {c2:+.3f} ({n2})")

    print("\n5) Stabilita po letech (dalsi mesic).")
    p = po_rocich(t, "inflace", "zmena_dalsi_bp")
    p = p[p["n"] > 0]
    p["corr"] = p["corr"].round(3)
    p["n"] = p["n"].astype(int)
    print(p.to_string())
    print("\n   Sazba se meni jen na zasedani Fedu (~6 tydnu), ne kazdy mesic.")
    print("   Korelace neni kauzalita; maly pocet zmen sazby je maly vzorek.")


if __name__ == "__main__":
    main()
