"""Lekce 21: skutečné rozhodnutí Fedu místo pouhého kalendáře jednání.

Nová data z FRED (bez API klíče):
  DFEDTARU - horní hranice cílového pásma federálních fondů, denně
  DGS2     - výnos dvouleté státní půjčky, denně

Důležité: FRED zaznamená změnu cíle až dnem účinnosti (t.j. den po oznámení).
Proto změnu posouváme o den zpět, abychom ji přiřadili k dni prohlášení.
Nejde o vědění dopředu – rozhodnutí bylo oznámeno ve 14:00 téhož dne.

Překvapení odhadujeme nepřímo: pokud se dvouletý výnos v den oznámení hýbe
hodně, trh zřejmě musel přehodnotit očekávání. Je to ale pořád tržní reakce,
ne nezávislý údaj o tom, co trh čekal předem.
"""
from io import StringIO
from pathlib import Path

import pandas as pd
import requests

DATA = Path(__file__).parent / "data"
PRAH_CIL = 25  # bazických bodů; Fed se zpravidla pohybuje po 25 b.b.
PRAH_2Y = 10  # bazických bodů; naše volba pro "velké přehodnocení"


def stahni_fred(serie):
    """Stáhne jednu denní řadu z FRED přes requests (certifikáty přes certifi)."""
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={serie}"
    odpoved = requests.get(url, timeout=30)
    odpoved.raise_for_status()
    tab = pd.read_csv(
        StringIO(odpoved.text), index_col=0, parse_dates=True
    ).replace(".", pd.NA).dropna()
    return tab.iloc[:, 0].astype(float)


def zarovnej(serie, index):
    """Doplní chybějící dny hodnotou z posledního známého dne."""
    return serie.reindex(serie.index.union(index)).ffill().reindex(index)


def dopln(v, cil, d2):
    """Přidá změnu cíle, změnu dvouletého výnosu a dvě zařazení do skupin."""
    v = v.copy()
    v["cil"] = cil
    # FRED má nový cíl až následující den -> posun změny zpět na den oznámení
    v["zmena_cil_bp"] = (cil.diff().shift(-1) * 100).round(0)
    v["zmena_2y_bp"] = (d2.diff() * 100).round(1)
    v["skupina"] = "beze změny"
    v.loc[v["zmena_cil_bp"] >= PRAH_CIL, "skupina"] = "zvýšení"
    v.loc[v["zmena_cil_bp"] <= -PRAH_CIL, "skupina"] = "snížení"
    v["prekvapeni_2y"] = v["zmena_2y_bp"].abs() >= PRAH_2Y
    return v


def shrnuti(v, sloupec):
    """Shrnuje reakci SPY pro skupiny v rámci dnů jednání."""
    z = v[v["den_rozhodnuti"]].dropna(
        subset=["vysledek", "zmena_sazby", sloupec]
    )

    def stat(x):
        return pd.Series({
            "dnu": len(x),
            "prum_vysledek": x["vysledek"].mean(),
            "prum_abs_vysledek": x["vysledek"].abs().mean(),
            "prum_abs_10y_bp": x["zmena_sazby"].abs().mean() * 100,
            "prum_abs_2y_bp": x["zmena_2y_bp"].abs().mean(),
        })

    radky = {
        hodnota: stat(z[z[sloupec] == hodnota])
        for hodnota in sorted(z[sloupec].unique())
    }
    return pd.DataFrame(radky).T


def main():
    print("1) Tabulka z lekce 20 (SPY + sazba + jednání FOMC).")
    v = pd.read_csv(DATA / "graf_sp500_zasahy.csv", index_col=0, parse_dates=True)
    print("   radku:", len(v), "| jednani:", int(v["den_rozhodnuti"].sum()))

    print("\n2) Skutečné rozhodnutí Fedu z FRED (DFEDTARU a DGS2).")
    cil = zarovnej(stahni_fred("DFEDTARU"), v.index)
    d2 = zarovnej(stahni_fred("DGS2"), v.index)
    v = dopln(v, cil, d2)

    print("\n3) Rozdělení jednání podle toho, co Fed udělal.")
    a = shrnuti(v, "skupina")
    print((a.assign(dnu=a["dnu"].astype(int))).round(4).to_string())

    print("\n4) Rozdělení jednání podle přehodnocení na dvouleté sazbě.")
    b = shrnuti(v, "prekvapeni_2y")
    print(b.round(4).to_string())

    print("\n5) Uložení.")
    vystup = DATA / "graf_sp500_rozhodnuti.csv"
    v.to_csv(vystup)
    print("   ->", vystup)


if __name__ == "__main__":
    main()
