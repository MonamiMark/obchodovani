"""Kontrola výpočtu z lekce 20 na malé tabulce.

Spuštění (po aktivaci prostředí): python code/test_20_zasahy.py

Testuje veřejný výsledek: datumy z HTML stránky a sloupce výstupní tabulky.
Očekávané hodnoty jsou spočteny ručně ze čtyřdenní tabulky níže, ne z kódu.
"""
import unittest
from datetime import date

import pandas as pd

from zasahy import nacti_zasahy, priprav, porovnej


HTML = """
<a href="/newsevents/pressreleases/monetary20260128a.htm">HTML</a>
<a href="/newsevents/pressreleases/monetary20260318a.htm">HTML</a>
<a href="/newsevents/pressreleases/monetary20260128a1.htm">Implementation Note</a>
<a href="/monetarypolicy/files/fomcminutes20260128.htm">Minutes</a>
<a href="/newsevents/pressreleases/monetary20250101a.htm">Press Release</a>
"""

# 4 dny, 1 zasedání. Výnos = 0,02; -1/102; 2/101. Změna sazby = +0,15; -0,05; 0,00.
DNY = pd.DataFrame(
    {
        "SPY": [100.0, 102.0, 101.0, 103.0],
        "sazba": [4.00, 4.15, 4.10, 4.10],
    },
    index=pd.to_datetime(
        ["2026-01-27", "2026-01-28", "2026-01-29", "2026-01-30"]
    ),
)
DNY.index.name = "Date"


class TestZasahy(unittest.TestCase):
    def test_html_datumy(self):
        self.assertEqual(
            nacti_zasahy(HTML), [date(2026, 1, 28), date(2026, 3, 18)]
        )

    def test_sloupce_a_hodnoty(self):
        v = priprav(DNY.copy(), [date(2026, 1, 28)])
        self.assertEqual(list(v.columns), [
            "SPY", "sazba", "vysledek", "zmena_sazby",
            "den_rozhodnuti", "velka_zmena",
        ])
        self.assertEqual(int(v["den_rozhodnuti"].sum()), 1)
        self.assertAlmostEqual(v["vysledek"].iloc[1], 0.02)
        self.assertAlmostEqual(v["vysledek"].iloc[2], -1 / 102)
        self.assertAlmostEqual(v["zmena_sazby"].iloc[1], 0.15)
        self.assertAlmostEqual(v["zmena_sazby"].iloc[2], -0.05)
        self.assertTrue(v["velka_zmena"].iloc[1])
        self.assertFalse(v["velka_zmena"].iloc[2])
        self.assertTrue(pd.isna(v["vysledek"].iloc[0]))

    def test_porovnani_skupin(self):
        v = priprav(DNY.copy(), [date(2026, 1, 28)])
        p = porovnej(v)
        self.assertEqual(list(p.index), ["rozhodnuti", "ostatni"])
        self.assertEqual(int(p.loc["rozhodnuti", "dnu"]), 1)
        self.assertEqual(int(p.loc["ostatni", "dnu"]), 2)
        self.assertAlmostEqual(p.loc["rozhodnuti", "prum_vysledek"], 0.02)
        # (-1/102 + 2/101) / 2 = 103/20604
        self.assertAlmostEqual(p.loc["ostatni", "prum_vysledek"], 103 / 20604)


if __name__ == "__main__":
    unittest.main()
