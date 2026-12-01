"""Kontrola lekce 25: čtvrtletní zisk versus výnos SPY.

Spuštění: python code/test_zisk_vs_spy.py

Všechny hodnoty jsou spočteny ručně z malých tabulek. Žádný test nevolá
internet a žádný nečte velký soubor.
"""
import unittest

import pandas as pd

from zisk_vs_spy import cena_k_datumum, priprav_ctvrtleti, vysledky

ZISKY = pd.DataFrame(
    {"zisk": [100.0, 110.0, 99.0]},
    index=pd.to_datetime(["2025-01-01", "2025-04-01", "2025-07-01"]),
)

DNI = pd.DataFrame(
    {"SPY": [100.0, 110.0]},
    index=pd.to_datetime(["2025-08-01", "2025-08-04"]),
)

CENY = pd.Series(
    [100.0, 110.0, 99.0],
    index=pd.to_datetime(["2025-08-01", "2025-11-01", "2026-02-01"]),
)


class TestZiskVsSpy(unittest.TestCase):
    def test_rust_zisku_z_male_tabulky(self):
        q = priprav_ctvrtleti(ZISKY)
        self.assertEqual(list(q.index), list(pd.to_datetime(["2025-08-01", "2025-11-01", "2026-02-01"])))
        self.assertEqual(q.index.name, "zverejneni")
        self.assertTrue(pd.isna(q["rust"].iloc[0]))
        self.assertAlmostEqual(q["rust"].iloc[1], 10.0)
        self.assertAlmostEqual(q["rust"].iloc[2], -10.0)

    def test_cena_cte_posledni_zavrenou_cenu_pred_datuem(self):
        pub = pd.to_datetime(["2025-08-03", "2025-08-04"])
        c = cena_k_datumum(pub, DNI)
        self.assertAlmostEqual(c.iloc[0], 100.0)
        self.assertAlmostEqual(c.iloc[1], 110.0)

    def test_vysledek_pred_a_pot_z_tri_cen(self):
        v = vysledky(CENY)
        self.assertTrue(pd.isna(v["vysledek_pred"].iloc[0]))
        self.assertAlmostEqual(v["vysledek_pred"].iloc[1], 10.0)
        self.assertAlmostEqual(v["vysledek_pred"].iloc[2], -10.0)
        self.assertAlmostEqual(v["vysledek_pot"].iloc[0], 10.0)
        self.assertAlmostEqual(v["vysledek_pot"].iloc[1], -10.0)
        self.assertTrue(pd.isna(v["vysledek_pot"].iloc[2]))

    def test_predbihani_neni_v_prvnim_radku(self):
        q = priprav_ctvrtleti(ZISKY)
        c = cena_k_datumum(q.index, DNI)
        v = vysledky(c)
        self.assertTrue(pd.isna(v["vysledek_pred"].iloc[0]))
        self.assertTrue(pd.isna(v["vysledek_pot"].iloc[-1]))
        self.assertEqual(list(v.columns), ["vysledek_pred", "vysledek_pot"])


if __name__ == "__main__":
    unittest.main()
