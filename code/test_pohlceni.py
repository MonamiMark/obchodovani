"""Kontrola lekce 27: býčí pohlcení na malé tabulce.

Spuštění: python code/test_pohlceni.py

Všechny hodnoty jsou ručně spočtené. Žádný test nevolá internet.
"""
import unittest

import pandas as pd

from pohlceni import je_pohlceni, nad_ma, priprav

# Čtyři dny: den 1 je červená svíčka, den 2 ji pohlcuje zelenou.
SVICKY = pd.DataFrame(
    {
        "Open": [10.0, 10.0, 8.9, 10.3],
        "High": [10.5, 10.2, 10.4, 11.0],
        "Low": [9.5, 8.8, 8.7, 10.0],
        "Close": [10.0, 9.0, 10.3, 10.815],
    },
    index=pd.to_datetime(["2025-01-01", "2025-01-02", "2025-01-03", "2025-01-06"]),
)


class TestPohlceni(unittest.TestCase):
    def test_je_pohlceni_pozna_vzor(self):
        p = je_pohlceni(SVICKY)
        self.assertEqual(list(p.values), [False, False, True, False])

    def test_priprav_prida_vysledek_a_pot(self):
        t = priprav(SVICKY)
        self.assertTrue(pd.isna(t["vysledek"].iloc[0]))
        self.assertAlmostEqual(t["vysledek"].iloc[1], -10.0)
        self.assertAlmostEqual(t["vysledek_pot"].iloc[2], 5.0)
        self.assertTrue(pd.isna(t["vysledek_pot"].iloc[-1]))

    def test_pohlceni_potrebuje_predchozi_den(self):
        # První řádek nemá předchozí svíčku, proto nemůže být pohlcení.
        p = je_pohlceni(SVICKY)
        self.assertFalse(p.iloc[0])

    def test_priprav_nepouziva_budoucnost(self):
        t = priprav(SVICKY)
        # Výsledek_pot je až další den; samotný signál pohlcení o něm neví.
        self.assertTrue(t.loc["2025-01-03", "pohlceni"])
        self.assertAlmostEqual(t.loc["2025-01-03", "vysledek_pot"], 5.0)

    def test_nad_ma_porovnava_s_klouzavym_prumerem(self):
        # okno=2: průměr z dneška a včerejška. První řádek nemá dost dat.
        s = pd.DataFrame({"Close": [10.0, 12.0, 11.0]})
        m = nad_ma(s, okno=2)
        self.assertTrue(pd.isna(m.iloc[0]))
        self.assertTrue(m.iloc[1])   # 12 > (10+12)/2 = 11
        self.assertFalse(m.iloc[2])  # 11 > (12+11)/2 = 11.5? ne


if __name__ == "__main__":
    unittest.main()
