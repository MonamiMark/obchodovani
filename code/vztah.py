"""Lekce 22: kontrola hrany sazba -> SPY na rozdělených datech.

Testujeme dvě varianty téže hypotézy:
  - zmena_sazby  vs  vysledek  -> současný den (sazba a SPY reagují na stejné zprávy)
  - zmena_vcera  vs  vysledek  -> předchozí den (vůbec by to předpovědělo cenu?)

Korelace je symetrická: neumí říct, kdo je příčina. Slouží jen ke kontrole,
zda hypotéza o směru vůbec odpovídá číslům a zda vydrží v nevidené části.
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "data"


def maly_priklad():
    """Čtyři řádky z lekce; obě korelace jsou ručně spočtené 0,8."""
    priklad = pd.DataFrame({"x": [1.0, 2.0, 3.0, 4.0], "y": [1.0, 3.0, 2.0, 4.0]})
    return priklad, priklad["x"].corr(priklad["y"]), priklad["y"].corr(priklad["x"])


def priprav(v):
    """Přidá včerejší změnu sazby a číslo roku."""
    v = v.copy()
    v["zmena_vcera"] = v["zmena_sazby"].shift(1)
    v["rok"] = v.index.year
    return v


def korelace(v, sloupec_x, sloupec_y, od=None, do=None):
    """Vrátí (Pearsonova korelace, počet použitých dnů) pro případný výřez."""
    par = v[[sloupec_x, sloupec_y]].copy()
    if od is not None:
        par = par[par.index >= pd.Timestamp(od)]
    if do is not None:
        par = par[par.index <= pd.Timestamp(do)]
    par = par.dropna()
    return par[sloupec_x].corr(par[sloupec_y]), len(par)


def rozdel(v, od):
    """Rozdělí data na ladicí část a nevidenou část od daného data."""
    den = pd.Timestamp(od)
    return v[v.index < den], v[v.index >= den]


def po_rocich(v, sloupec_x, sloupec_y):
    """Korelace zvlášť pro každý rok – kontrola stability směru."""
    vysledky = {}
    for rok, cast in v.groupby("rok"):
        k, n = korelace(cast, sloupec_x, sloupec_y)
        vysledky[rok] = {"corr": k, "n": n}
    return pd.DataFrame(vysledky).T


def main():
    print("0) Malá tabulka z lekce – korelace je symetrická.")
    priklad, xy, yx = maly_priklad()
    print(priklad.to_string(index=False))
    print(f"   x.corr(y) = {xy:+.3f} | y.corr(x) = {yx:+.3f}")

    print("\n1) Data z lekcí 19-21.")
    v = pd.read_csv(DATA / "graf_sp500_rozhodnuti.csv", index_col=0, parse_dates=True)
    v = priprav(v)
    print("   dnu:", len(v), "|", v.index.min().date(), "->", v.index.max().date())

    train, drz = rozdel(v, "2023-01-01")
    print("   ladicí cast:", len(train), "| nevidená cast:", len(drz))

    print("\n2) Hypotéza: vyšší sazba -> nižší výnos SPY (má být záporná korelace).")
    print("   par | vse | ladici | nevidene")
    for nazev, x in [("stejny den", "zmena_sazby"), ("vcerejsi den", "zmena_vcera")]:
        c0, n0 = korelace(v, x, "vysledek")
        c1, n1 = korelace(train, x, "vysledek")
        c2, n2 = korelace(drz, x, "vysledek")
        print(f"   {nazev:12s} | {c0:+.3f} ({n0}) | {c1:+.3f} ({n1}) | {c2:+.3f} ({n2})")

    print("\n3) Stejný den po letech (kontrola z lekce 13).")
    p = po_rocich(v, "zmena_sazby", "vysledek")
    p["corr"] = p["corr"].round(3)
    p["n"] = p["n"].astype(int)
    print(p.to_string())

    print("\n4) Včerejší den po letech.")
    q = po_rocich(v, "zmena_vcera", "vysledek")
    q["corr"] = q["corr"].round(3)
    q["n"] = q["n"].astype(int)
    print(q.to_string())


if __name__ == "__main__":
    main()
