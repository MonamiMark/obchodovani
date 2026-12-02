"""Ověří výnos Walmartu a Targetu proti XRT po změně ročního výhledu."""
from pathlib import Path

import pandas as pd

KOD = Path(__file__).parent
VYHLEDY = KOD / "vstupy" / "vyhled_maloobchod.csv"
BENCHMARK = "XRT"
CASOVE_PASMO = "America/New_York"


def vyhodnot(zpravy, ceny, dnu=20, naklad=0.001):
    zpravy = zpravy.sort_values("zverejneno_utc").copy()
    zpravy["stred"] = (zpravy["eps_od"] + zpravy["eps_do"]) / 2
    zmeny = zpravy.groupby(["ticker", "fiskalni_rok"])["stred"].diff().round(4)
    zpravy["zmena"] = "beze změny"
    zpravy.loc[zmeny.gt(0), "zmena"] = "zvýšení"
    zpravy.loc[zmeny.lt(0), "zmena"] = "snížení"
    zpravy.loc[zpravy["slovni_posun"].eq("zvýšení"), "zmena"] = "slovní zvýšení"

    vysledky = []
    benchmark = ceny[BENCHMARK]
    for zprava in zpravy.loc[zmeny.notna()].itertuples(index=False):
        akcie = ceny[zprava.ticker]
        if not akcie.index.equals(benchmark.index):
            raise ValueError(f"{zprava.ticker} a {BENCHMARK} nemají shodné seance.")
        seance = benchmark.index
        otevreni = (seance + pd.Timedelta(hours=9, minutes=30)).tz_localize(CASOVE_PASMO)
        zverejneni = pd.Timestamp(zprava.zverejneno_utc)
        zacatek = otevreni.searchsorted(zverejneni, side="right")
        konec = zacatek + dnu - 1
        if konec >= len(seance):
            raise ValueError(f"Chybí {dnu} seancí po zprávě {zprava.ticker} {zverejneni}.")
        vstup, vystup = seance[zacatek], seance[konec]

        hruby_vynos = akcie.at[vystup, "Close"] / akcie.at[vstup, "Open"]
        hruby_benchmark = benchmark.at[vystup, "Close"] / benchmark.at[vstup, "Open"]
        faktor_nakladu = (1 - naklad) ** 2
        vynos = hruby_vynos * faktor_nakladu - 1
        vynos_benchmarku = hruby_benchmark * faktor_nakladu - 1
        vysledky.append((zprava.ticker, zprava.fiskalni_rok, zprava.ctvrtleti,
                         zprava.zmena, vstup, vystup, vynos, vynos_benchmarku,
                         vynos - vynos_benchmarku))
    return pd.DataFrame(vysledky, columns=[
        "ticker", "fiskalni_rok", "ctvrtleti", "zmena", "vstup", "vystup",
        "vynos", "vynos_xrt", "rozdil",
    ])


def main():
    zpravy = pd.read_csv(VYHLEDY)
    ceny = {}
    for ticker in [*zpravy["ticker"].unique(), BENCHMARK]:
        soubor = KOD / "data" / f"{ticker}.csv"
        if not soubor.exists():
            raise SystemExit(f"Spusť nejdřív: python code/01_stahni_data.py {ticker} 4")
        cena = pd.read_csv(soubor, index_col="Date", parse_dates=True).sort_index()
        ceny[ticker] = cena.loc["2024-01-01":"2025-12-31", ["Open", "Close"]]
    detail = vyhodnot(zpravy, ceny)
    print(detail.to_string(index=False, formatters={
        sloupec: "{:+.2%}".format for sloupec in ["vynos", "vynos_xrt", "rozdil"]
    }))
    souhrn = detail.groupby("zmena")["rozdil"].agg(
        pripady="size", prumer="mean", median="median", nad_xrt=lambda x: x.gt(0).sum(),
    )
    print()
    print(souhrn.to_string(formatters={sloupec: "{:+.2%}".format
                                     for sloupec in ["prumer", "median"]}))


if __name__ == "__main__":
    main()
