"""Měsíční výběr z pravidel lekce 29 s prostým držením SPY jako možností."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from indikatory import signaly

DATA = Path(__file__).parent / "data"
CENY = DATA / "SPY_mesicni_vyber.csv"
LADENI_OD = "2017-01-01"
TEST_OD = "2023-01-01"
TEST_DO = "2026-11-30"
NAKLAD = 0.001
SPY = "SPY"
VYBER = "Měsíční výběr"
PEVNE = "Pevná volba"
UCTY = [VYBER, PEVNE, SPY]


def faktory_zhodnoceni(ceny, pozice, naklad):
    """Denní faktory od závěru k závěru při změnách pozice na otevření."""
    vcerejsi_pozice = pozice.shift(1, fill_value=False)
    nocni_vynos = ceny["Open"].div(ceny["Close"].shift(1)).fillna(1) - 1
    denni_vynos = ceny["Close"].div(ceny["Open"]) - 1
    pres_noc = 1 + vcerejsi_pozice.mul(nocni_vynos, axis=0)
    pres_den = 1 + pozice.mul(denni_vynos, axis=0)
    return pres_noc * (1 - naklad * pozice.ne(vcerejsi_pozice)) * pres_den


def simuluj(ceny, signaly_na_zaveru, zacatek_testu, okno=60, naklad=NAKLAD):
    """Vrátí denní hodnoty účtů, provedené měsíční revize a ladicí výnosy."""
    kandidati = list(signaly_na_zaveru.columns)
    cile = signaly_na_zaveru.eq(1).assign(SPY=True)
    stinove_pozice = cile.shift(1, fill_value=False).reindex(ceny.index)
    stinove_pozice.iloc[0, stinove_pozice.columns.get_loc(SPY)] = True
    faktory = faktory_zhodnoceni(ceny, stinove_pozice, naklad)
    zacatek_testu = pd.Timestamp(zacatek_testu)
    ladici = faktory.loc[faktory.index < zacatek_testu].prod() - 1
    nejlepsi_v_ladeni = ladici[kandidati].idxmax()
    pocatecni = nejlepsi_v_ladeni if ladici[nejlepsi_v_ladeni] > ladici[SPY] else SPY

    rust = faktory.rolling(okno).apply(np.prod, raw=True)
    naskok = rust[kandidati].div(rust[SPY], axis=0) - 1
    datumy = ceny.index[ceny.index >= zacatek_testu]
    mesice = datumy.to_period("M")
    revizni_dny = set(datumy[:-1][mesice[:-1] != mesice[1:]])

    aktivni = pocatecni
    pouzite = []
    revize = []
    for den in datumy:
        pouzite.append(aktivni)
        if den not in revizni_dny:
            continue

        aktualni = aktivni
        skore = naskok.loc[den]
        duvod = "pravidlo má náskok"
        nejlepsi = None
        skore_nejlepsiho = np.nan
        if aktualni == SPY:
            pozice_po_otevreni = cile.loc[den, kandidati]
            je_treba_obchod = pozice_po_otevreni.ne(stinove_pozice.at[den, SPY])
            skore_po_prechodu = (1 + skore) * (1 - naklad * je_treba_obchod) - 1
            if skore_po_prechodu.notna().any():
                nejlepsi = skore_po_prechodu.idxmax()
                skore_nejlepsiho = skore_po_prechodu[nejlepsi]
            if skore_nejlepsiho > 0:
                aktivni = nejlepsi
                duvod = "kandidát překonal SPY"
            else:
                duvod = "žádný kandidát nepřekonal SPY"
        elif not skore[aktualni] > 0:
            aktivni = SPY
            duvod = "pravidlo ztratilo náskok"

        revize.append((den, aktualni, aktivni, duvod, skore.get(aktualni, 0.0),
                       nejlepsi, skore_nejlepsiho))

    pozice = pd.DataFrame({
        VYBER: [stinove_pozice.at[den, pravidlo] for den, pravidlo in zip(datumy, pouzite)],
        PEVNE: stinove_pozice.loc[datumy, pocatecni],
        SPY: True,
    }, index=datumy)
    denni = faktory_zhodnoceni(ceny.loc[datumy], pozice, naklad).cumprod()
    denni["pravidlo"] = pouzite
    for ucet in UCTY:
        denni[f"pozice {ucet}"] = pozice[ucet]
    mesicni = pd.DataFrame(revize, columns=[
        "datum", "před", "po", "důvod", "náskok aktivního pravidla",
        "nejlepší kandidát", "náskok kandidáta po nákladu na přechod",
    ])
    return denni, mesicni, ladici


def stahni_ceny():
    import yfinance as yf

    ceny = yf.download(
        SPY, start="2016-09-01", end="2026-12-01",
        interval="1d", auto_adjust=True, progress=False,
    )
    if ceny.empty:
        raise ValueError("Yahoo Finance nedodal denní ceny SPY.")
    ceny.columns = ceny.columns.get_level_values(0)
    DATA.mkdir(exist_ok=True)
    ceny[["Open", "Close"]].to_csv(CENY)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stahni", action="store_true", help="Stáhne samostatnou sadu cen SPY.")
    parser.add_argument("--naklad", type=float, default=NAKLAD,
                        help="Podíl z hodnoty nákupu nebo prodeje, výchozí 0.001.")
    args = parser.parse_args()
    if not 0 <= args.naklad < 1:
        parser.error("Náklad musí být nezáporný a menší než 1.")
    if args.stahni:
        stahni_ceny()
    if not CENY.exists():
        parser.error("Chybí ceny. Spusť příkaz s volbou --stahni.")
    ceny = pd.read_csv(CENY, index_col="Date", parse_dates=True).sort_index().loc[:TEST_DO]
    if ceny.index.has_duplicates or ceny.isna().any().any() or ceny.le(0).any().any():
        raise ValueError("Data obsahují duplicitní dny nebo chybějící či neplatné ceny.")
    if ceny.empty or ceny.index[-1] != pd.Timestamp(TEST_DO):
        raise ValueError(f"Chybí závěrečná cena SPY k {TEST_DO}.")
    signaly_na_zaveru = signaly(ceny)
    if signaly_na_zaveru.shift(1).loc[LADENI_OD:].isna().any().any():
        raise ValueError("Před začátkem ladění chybí historie pro některé pravidlo.")
    dny = ceny.loc[LADENI_OD:]
    denni, revize, ladici = simuluj(dny, signaly_na_zaveru, TEST_OD, naklad=args.naklad)
    koncove = denni[UCTY].groupby(denni.index.year).last()
    po_letech = koncove.div(koncove.shift(1).fillna(1)) - 1
    zhodnoceni = denni[UCTY].iloc[-1]
    roky = (denni.index[-1] - denni.index[0]).days / 365.25
    propady = (denni[UCTY].div(denni[UCTY].cummax().clip(lower=1)) - 1).min()

    print("Složené výnosy kandidátů v ladění")
    print(ladici.sort_values(ascending=False).to_string(float_format="{:+.2%}".format))
    print(f"\nPočáteční volba: {denni['pravidlo'].iloc[0]}")
    print(f"{denni.index[0]:%Y-%m-%d} až {denni.index[-1]:%Y-%m-%d}")
    for ucet in UCTY:
        pozice = denni[f"pozice {ucet}"]
        obchody = pozice.ne(pozice.shift(1, fill_value=False)).sum()
        print(f"{ucet:<15} {zhodnoceni[ucet] - 1:+.2%} celkem"
              f" | {zhodnoceni[ucet] ** (1 / roky) - 1:+.2%} ročně"
              f" | propad {propady[ucet]:.2%} | {obchody} obchodů")
    print("\nVýnosy po letech")
    print(po_letech.to_string(float_format="{:+.2%}".format))
    print(f"\nZměny pravidla: {revize['před'].ne(revize['po']).sum()} z {len(revize)} revizí")
    print(denni["pravidlo"].value_counts().to_string())
    if args.naklad == NAKLAD:
        revize.to_csv(DATA / "SPY_mesicni_revize.csv", index=False)


if __name__ == "__main__":
    main()
