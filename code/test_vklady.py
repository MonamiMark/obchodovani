"""Kontrola LR-0048: pravidelné vklady s brzdou.

Spuštění: python code/test_vklady.py
"""
import unittest

import numpy as np
import pandas as pd

from vklady import nakup_podle_odchylky, odchylka_od_trendu, simuluj

MESICE = pd.period_range("2020-01", periods=10, freq="M")
CENA = pd.Series([10.0] * 10, index=MESICE)
NULA = pd.Series(0.0, index=MESICE)


class TestVklady(unittest.TestCase):
    def test_prahy(self):
        self.assertEqual(nakup_podle_odchylky(0.25), 500)
        self.assertEqual(nakup_podle_odchylky(0.15), 750)
        self.assertEqual(nakup_podle_odchylky(0.05), 1000)
        self.assertEqual(nakup_podle_odchylky(-0.2), 1000)

    def test_trend_na_presne_exponenciale(self):
        # cena roste přesně o 1 % měsíčně -> leží na trendu, odchylka 0
        c = pd.Series(100 * 1.01 ** np.arange(8))
        o = odchylka_od_trendu(c, okno=4)
        self.assertTrue(o.iloc[:3].isna().all())
        self.assertTrue(np.allclose(o.iloc[3:], 0))

    def test_trend_bez_budoucnosti(self):
        c = pd.Series([1.0, 2, 4, 8, 16, 32])
        zmenena = c.copy()
        zmenena.iloc[5] = 1000
        a, b = odchylka_od_trendu(c, okno=3), odchylka_od_trendu(zmenena, okno=3)
        self.assertTrue(np.allclose(a.iloc[2:5], b.iloc[2:5]))

    def test_signal_z_predchoziho_mesice_a_uvolneni(self):
        # měsíc 0: odchylka +25 % -> v měsíci 1 nákup 500, rezerva 500
        # měsíc 1: odchylka -20 % -> v měsíci 2 se rezerva dělí na 6 dílů
        odch = pd.Series([0.25, -0.2] + [0.0] * 8, index=MESICE)
        t = simuluj(CENA, odch, NULA)
        self.assertEqual(t["nakup"].iloc[0], 1000)  # bez signálu
        self.assertEqual(t["nakup"].iloc[1], 500)
        self.assertAlmostEqual(t["rezerva"].iloc[1], 500)
        for i in range(2, 8):
            self.assertAlmostEqual(t["nakup"].iloc[i], 1000 + 500 / 6)
        self.assertAlmostEqual(t["rezerva"].iloc[7], 0)
        self.assertEqual(t["nakup"].iloc[8], 1000)

    def test_penize_se_neztrati(self):
        odch = pd.Series([0.25, 0.15, -0.2, 0.0, 0.3, -0.15, 0, 0, 0, 0], index=MESICE)
        t = simuluj(CENA, odch, NULA)
        self.assertAlmostEqual(t["nakup"].sum() + t["rezerva"].iloc[-1], 10 * 1000)
        self.assertAlmostEqual(t["majetek"].iloc[-1], 10 * 1000)  # cena se nemění

    def test_bez_brzdy_je_pravidelny(self):
        odch = pd.Series([0.3] * 10, index=MESICE)
        t = simuluj(CENA, odch, NULA, brzda=False)
        self.assertTrue((t["nakup"] == 1000).all())

    def test_urok_rezervy(self):
        odch = pd.Series([0.25] + [0.0] * 9, index=MESICE)
        urok = pd.Series(0.01, index=MESICE)
        t = simuluj(CENA, odch, urok)
        self.assertAlmostEqual(t["rezerva"].iloc[2], 500 * 1.01)


if __name__ == "__main__":
    unittest.main()
