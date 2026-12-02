"""Kontrola lekce 28: souhlas více časových oken.

Spuštění: python code/test_okna.py

Všechny hodnoty jsou ručně spočtené z malé tabulky. Žádný test nevolá internet.
"""
import unittest

import pandas as pd

from okna import priprav, souhlas, vynos_okna

# Zavírací ceny: 100 -> 110 -> 121 -> 133 -> 120
DF = pd.DataFrame(
    {"Close": [100.0, 110.0, 121.0, 133.0, 120.0]},
    index=pd.to_datetime(["2025-01-01", "2025-01-02", "2025-01-03", "2025-01-06", "2025-01-07"]),
)


class TestOkna(unittest.TestCase):
    def test_vynos_okna_pocita_procenta(self):
        v = vynos_okna(DF, okna=(1, 2))
        self.assertTrue(pd.isna(v["okno_1"].iloc[0]))
        self.assertAlmostEqual(v["okno_1"].iloc[1], 10.0)
        self.assertAlmostEqual(v["okno_1"].iloc[4], -9.774436090225564, places=6)
        self.assertTrue(pd.isna(v["okno_2"].iloc[1]))
        self.assertAlmostEqual(v["okno_2"].iloc[2], 21.0)

    def test_souhlas_pozna_nahoru_dolu_a_nesouhlas(self):
        v = vynos_okna(DF, okna=(1, 2))
        s = souhlas(v, okna=(1, 2))
        self.assertEqual(s.iloc[0], "nesouhlas")
        self.assertEqual(s.iloc[1], "nesouhlas")
        self.assertEqual(s.iloc[2], "nahoru")
        self.assertEqual(s.iloc[3], "nahoru")
        self.assertEqual(s.iloc[4], "dolu")

    def test_priprav_prida_vysledek_pot(self):
        t = priprav(DF, okna=(1, 2))
        self.assertTrue(pd.isna(t["vysledek_pot"].iloc[-1]))
        self.assertAlmostEqual(t["vysledek_pot"].iloc[3], -9.774436090225564, places=6)
        self.assertEqual(t.loc["2025-01-03", "souhlas"], "nahoru")

    def test_priprav_nepouziva_budoucnost(self):
        t = priprav(DF, okna=(1, 2))
        # Souhlas se počítá z minulých zavření; výsledek_pot je až další den.
        self.assertEqual(t.loc["2025-01-07", "souhlas"], "dolu")
        self.assertTrue(pd.isna(t.loc["2025-01-07", "vysledek_pot"]))


if __name__ == "__main__":
    unittest.main()
