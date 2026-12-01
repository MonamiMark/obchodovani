"""Lekce 20: reakce SPY ve dnech rozhodnutí centrální banky (FOMC).

Datumy prohlášení čteme z oficiálních stránek Federal Reserve:
  - 2021-2027: https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm?view=all
  - 2016-2020: https://www.federalreserve.gov/monetarypolicy/fomchistorical2016.htm ... 2020.htm

Datum je v názvu odkazu na prohlášení, např. monetary20260128a.htm -> 2026-01-28.
Prohlášení vychází v 14:00 (výjimečně dříve), takže denní závěr SPY už reakci vidí.

Pozor: termín jednání je dopředu známý. Nejde o překvapení, ale o *proxy*
přirozeného experimentu. Zásahem rozumíme až spojení s velkou změnou sazby.
"""
import re
from datetime import date
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

KALENDAR_URL = "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm?view=all"
HISTORICKY_URL = "https://www.federalreserve.gov/monetarypolicy/fomchistorical{year}.htm"
DATA = Path(__file__).parent / "data"
VZOR = re.compile(r"/newsevents/pressreleases/monetary(\d{8})a\.htm")
PRVNI_ROK = 2016
POSLEDNI_ROK = 2026
PRAH = 0.10  # procentní body; naše volba, ne hranice centrální banky


def nacti_zasahy(html):
    """Vrátí setříděná, jedinečná data prohlášení nalezená v HTML stránce."""
    soup = BeautifulSoup(html, "html.parser")
    dny = set()
    for odkaz in soup.find_all("a", href=True):
        # Nektere odkazy na te strance nejsou rozhodnuti o sazbe, napr.
        # zavedeni repo facility (31. 3. 2020) nebo aktualizace strategickeho
        # prohlaseni (27. 8. 2020, 22. 8. 2025). Policy statement maji v textu
        # prave "Statement" (historicky) nebo "HTML" (kalendar).
        if odkaz.get_text(" ", strip=True) not in ("Statement", "HTML"):
            continue
        nalezeno = VZOR.search(odkaz["href"])
        if nalezeno:
            text = nalezeno.group(1)
            dny.add(date(int(text[:4]), int(text[4:6]), int(text[6:])))
    return sorted(dny)


def stahni_zasahy():
    """Stáhne datumy prohlášení pro roky 2016-2026 ze dvou typů stránek."""
    stranky = [KALENDAR_URL] + [
        HISTORICKY_URL.format(year=rok)
        for rok in range(PRVNI_ROK, 2021)
    ]
    vsechny = set()
    for url in stranky:
        odpoved = requests.get(url, timeout=30)
        odpoved.raise_for_status()
        vsechny.update(nacti_zasahy(odpoved.text))
        print("   ", url.split("/")[-1], "->", len(vsechny), "datumů celkem")
    return sorted(
        d for d in vsechny if PRVNI_ROK <= d.year <= POSLEDNI_ROK
    )


def priprav(df, zasahy):
    """Přidá denní výnos, změnu sazby a příznaky rozhodnutí / velkého zásahu."""
    v = df.copy()
    v["vysledek"] = v["SPY"].pct_change()
    v["zmena_sazby"] = v["sazba"].diff()
    dny = pd.to_datetime(list(zasahy))
    v["den_rozhodnuti"] = v.index.isin(dny)
    v["velka_zmena"] = v["den_rozhodnuti"] & (
        v["zmena_sazby"].abs() >= PRAH
    )
    return v


def porovnej(v):
    """Shrnuje výnosy SPY pro dny jednání a pro ostatní dny."""

    def statistiky(x):
        return pd.Series({
            "dnu": len(x),
            "prum_vysledek": x["vysledek"].mean(),
            "median_vysledek": x["vysledek"].median(),
            "prum_abs_vysledek": x["vysledek"].abs().mean(),
            "podil_zaporno": (x["vysledek"] < 0).mean(),
            "prum_abs_zmena_sazby": x["zmena_sazby"].abs().mean(),
        })

    v = v.dropna(subset=["vysledek", "zmena_sazby"])
    return pd.DataFrame({
        "rozhodnuti": statistiky(v[v["den_rozhodnuti"]]),
        "ostatni": statistiky(v[~v["den_rozhodnuti"]]),
    }).T


def main():
    print("1) Tabulka SPY + sazba, kterou už máme.")
    # prvni sloupec je datum, ale soubor z lekce 19 ho nema pojmenovany
    df = pd.read_csv(DATA / "graf_sp500.csv", index_col=0, parse_dates=True)
    print("   radku:", len(df), "|", df.index.min().date(), "->", df.index.max().date())

    print("\n2) Oficiální datumy prohlášení FOMC.")
    zasahy = stahni_zasahy()
    print("   celkem:", len(zasahy), "| první:", zasahy[0], "| poslední:", zasahy[-1])

    print("\n3) Označení dnů a výpočet reakce.")
    v = priprav(df, zasahy)
    print("   dny jednání v našich datech:", int(v["den_rozhodnuti"].sum()))
    print("   z toho velká změna sazby (>= 0,10 p.b.):", int(v["velka_zmena"].sum()))
    print(v.loc[v["den_rozhodnuti"], ["SPY", "vysledek", "zmena_sazby"]].tail(3))

    print("\n4) Dny jednání s velkou změnou sazby (nejbližší zásahu).")
    velke = v.loc[v["velka_zmena"], ["vysledek", "zmena_sazby"]]
    print((velke * 100).round(2).to_string())

    print("\n5) Porovnání dvou skupin dnů (% a procentní body -> bazické body).")
    p = porovnej(v)
    vypis = p.copy()
    for sloupec in vypis.columns:
        if sloupec != "dnu":
            vypis[sloupec] = (vypis[sloupec] * 100).round(2)
    print(vypis.to_string())

    print("\n6) Uložení.")
    vystup = DATA / "graf_sp500_zasahy.csv"
    v.to_csv(vystup)
    print("   ->", vystup)


if __name__ == "__main__":
    main()
