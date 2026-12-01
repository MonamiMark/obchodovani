"""Lekce 10: kolik CELÝCH kusů UCITS fondu koupím za částku určenou na jednu pozici.

Spuštění (po aktivaci prostředí, viz code/README.md):
  python code/10_kolik_kusu.py [KČ_NA_POZICI] [KURZ_EURCZK]
Příklad:
  python code/10_kolik_kusu.py 5000 24.40

Druhý argument je nepovinný – bez něj se kurz EUR/CZK stáhne z Yahoo Finance.
Ceny jsou orientační; skutečnou cenu, spread a zlomky kusů ověř u svého brokera.
"""
import math
import sys

import yfinance as yf

KAPITÁL = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
KURZ = float(sys.argv[2]) if len(sys.argv) > 2 else None

# Obdoby z lekce 9. PPFB je ETC, nikoli UCITS fond – v tabulce to uvidíš.
FONDY = {
    "SXR8.DE": "S&P 500 (UCITS)",
    "SXRV.DE": "Nasdaq 100 (UCITS)",
    "EUNK.DE": "Evropa (UCITS)",
    "IS3N.DE": "Rozvíjející se trhy (UCITS)",
    "IS04.DE": "US Treasury 7–10y (UCITS)",
    "PPFB.DE": "Zlato (ETC, ne fond)",
}

if KURZ is None:
    kurzy = yf.download("EURCZK=X", period="5d", progress=False)["Close"].dropna()
    if kurzy.empty:
        sys.exit("Kurz se nepodařilo stáhnout – zadej ho ručně: python code/10_kolik_kusu.py 5000 24.40")
    KURZ = float(kurzy.iloc[-1])

data = yf.download(list(FONDY), period="5d", auto_adjust=True, progress=False)
if data.empty:
    sys.exit("Data se nepodařilo stáhnout; zkontroluj připojení.")

ceny = data["Close"].iloc[-1]
na_nakup = KAPITÁL / KURZ  # kolik EUR mám na jednu pozici

print(f"{KAPITÁL:.0f} Kč = {na_nakup:.0f} EUR při kurzu {KURZ:.2f} Kč/EUR")
print(f"{'ticker':<10} {'co sleduje':<28} {'cena EUR':>9} {'kusů':>6} {'zbude EUR':>10}")
for ticker, popis in FONDY.items():
    cena = ceny.get(ticker)
    if cena is None or math.isnan(float(cena)):
        print(f"{ticker:<10} {popis:<28} {'není data':>9}")
        continue
    cena = float(cena)
    kusu = math.floor(na_nakup / cena)          # celé kusy, žádné zlomky
    zbude = na_nakup - kusu * cena
    print(f"{ticker:<10} {popis:<28} {cena:>9.2f} {kusu:>6} {zbude:>10.2f}")

print("\nBez zlomků kusů je cena jednoho kusu tvrdý filtr. Zlomky a spread ověř v aplikaci brokera.")
