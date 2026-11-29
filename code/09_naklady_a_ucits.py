"""Lekce 9: (1) kolik stojí měsíční strategie u různých brokerů, (2) nakolik se UCITS obdoby hýbou jako americká ETF.

Spuštění: code\\.venv\\Scripts\\python code\\09_naklady_a_ucits.py [KAPITAL_KC] [PRIKAZU_ZA_ROK]
Příklad:  code\\.venv\\Scripts\\python code\\09_naklady_a_ucits.py 10000 16.4

Sazby jsou opsané z ceníků ke dni 29. 11. 2026 (viz reference/brokeri-poplatky.html) - před použitím ověř.
Model NEzahrnuje spread, skluz, daně z transakcí ani poplatek TER uvnitř fondu.
"""
import sys
from pathlib import Path

import pandas as pd
import yfinance as yf

KAPITAL = float(sys.argv[1]) if len(sys.argv) > 1 else 10_000
PRIKAZU = float(sys.argv[2]) if len(sys.argv) > 2 else 16.4   # z lekce 8
PRIKAZ_KC = KAPITAL / 2                                       # strategie drží 2 ETF
data = Path(__file__).parent / "data"
data.mkdir(exist_ok=True)

soubor = data / "ucits.csv"
UCITS = {  # americké ETF z lekce 8 -> obdoba obchodovaná v EUR na Xetře
    "SPY": "SXR8.DE", "QQQ": "SXRV.DE", "EFA": "EUNK.DE",
    "EEM": "IS3N.DE", "TLT": "IS04.DE", "GLD": "PPFB.DE",
}
if not soubor.exists():
    vse = list(UCITS.values()) + ["EURUSD=X", "EURCZK=X"]
    stazeno = yf.download(vse, period="10y", interval="1d", auto_adjust=True, progress=False)
    stazeno["Close"].to_csv(soubor)
    nazvy = {t: yf.Ticker(t).info.get("longName", "?") for t in UCITS.values()}
    pd.Series(nazvy, name="nazev").to_csv(data / "ucits_nazvy.csv")

eu = pd.read_csv(soubor, index_col=0, parse_dates=True)
nazvy = pd.read_csv(data / "ucits_nazvy.csv", index_col=0)["nazev"]
eurczk = eu["EURCZK=X"].dropna().iloc[-1]


def fio_eur(prikaz_eur):
    """Poplatek Fio za obchod na Xetře mimo účet DIP."""
    if prikaz_eur <= 1400:
        return 3.95
    if prikaz_eur <= 3000:
        return 4.95
    return max(6.95, 0.0015 * prikaz_eur)


# --- 1) náklady -------------------------------------------------------------
# (popis, pevné minimum v EUR za příkaz, procento z příkazu)
BROKERI = [
    ("XTB, účet v CZK (konverze 0,5 %)", 0.00, 0.005),
    ("XTB, účet v EUR (bez konverze u obchodu)", 0.00, 0.000),
    ("Trading 212, se směnou 0,15 %", 0.00, 0.0015),
    ("IBKR tiered, jen minimum 1,25 EUR", 1.25, 0.000),
    ("IBKR fixed 3 EUR", 3.00, 0.000),
    ("Fio Xetra (podle velikosti, bez DIP)", None, 0.000),  # stupně viz fio_eur()
]
print(f"Kapitál {KAPITAL:.0f} Kč, {PRIKAZU} příkazů ročně po {PRIKAZ_KC:.0f} Kč, kurz {eurczk:.2f} Kč/EUR\n")
print(f"{'varianta':<42} | {'Kč/příkaz':>9} | {'Kč/rok':>7} | {'% kapitálu':>10}")
for popis, minimum_eur, procento in BROKERI:
    if minimum_eur is None:
        minimum_eur = fio_eur(PRIKAZ_KC / eurczk)
    za_prikaz = minimum_eur * eurczk + PRIKAZ_KC * procento
    rocne = za_prikaz * PRIKAZU
    print(f"{popis:<42} | {za_prikaz:>9.1f} | {rocne:>7.0f} | {rocne / KAPITAL:>10.1%}")

print(f"XTB účet v EUR: navíc jednorázově směna 0,5 % při převodu z Kč a znovu zpět "
      f"= 2 x {KAPITAL * 0.005:.0f} Kč.")

# --- 2) UCITS obdoby ----------------------------------------------------------
us = pd.read_csv(data / "momentum.csv", index_col=0, parse_dates=True)
us_v_eur = us.div(eu["EURUSD=X"].reindex(us.index).ffill(), axis=0)   # cena v USD / (USD za 1 EUR)
us_m = us_v_eur.resample("ME").last().pct_change(fill_method=None)
eu_m = eu[list(UCITS.values())].resample("ME").last().pct_change(fill_method=None)

print(f"\n{'USA':<4} {'UCITS':<8} | {'měsíců':>6} | {'korelace':>8} | {'USA ročně':>9} | {'UCITS ročně':>11} | cena EUR | název")
for a, b in UCITS.items():
    par = pd.concat([us_m[a], eu_m[b]], axis=1).dropna().iloc[:-1]   # bez neúplného měsíce
    rocne = (1 + par).prod() ** (12 / len(par)) - 1
    print(f"{a:<4} {b:<8} | {len(par):>6} | {par[a].corr(par[b]):>8.2f} | {rocne[a]:>9.1%} | {rocne[b]:>11.1%} "
          f"| {eu[b].dropna().iloc[-1]:>8.2f} | {nazvy[b]}")
print("\nNejvětší měsíční pohyb UCITS (kontrola chyb v datech):")
print(eu_m.abs().max().map("{:.1%}".format).to_string())
