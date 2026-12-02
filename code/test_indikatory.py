"""Kontrola lekce 29: technické indikátory, výdělky a výběr podle skóre.

Spuštění: python code/test_indikatory.py

Malé tabulky, ručně spočtené hodnoty. Žádný internet.
"""
import unittest

import pandas as pd

from indikatory import aplikuj_vyber, rsi, signaly, skore, vydelky

CLOSE = pd.DataFrame(
    {"Close": [10.0, 11.0, 10.0, 12.0, 11.0, 13.0]},
    index=pd.date_range("2025-01-01", periods=6, freq="B"),
)


class TestIndikatory(unittest.TestCase):
    def test_rsi_na_male_tabulce(self):
        r = rsi(CLOSE["Close"], n=2)
        self.assertTrue(pd.isna(r.iloc[0]))
        self.assertTrue(pd.isna(r.iloc[1]))
        self.assertAlmostEqual(r.iloc[2], 50.0)
        self.assertAlmostEqual(r.iloc[3], 66.66666666666667, places=6)

    def test_signaly_jsou_0_nebo_1(self):
        s = signaly(CLOSE)
        for sl in s.columns:
            self.assertTrue(s[sl].dropna().isin([0, 1]).all(), sl)

    def test_vydelek_je_signal_krat_dalsi_vynos(self):
        v = vydelky(CLOSE)
        # den 1: Close 11->10 = -9.0909%, SMA20 signál závisí na historii,
        # ale výpočet výdělku musí být signál * vysledek_pot.
        self.assertIn("vysledek_pot", v.columns)
        for sl in [c for c in v.columns if c.startswith("v_")]:
            ind = sl.removeprefix("v_")
            ocekavane = v[ind] * v["vysledek_pot"]
            pd.testing.assert_series_equal(v[sl], ocekavane, check_names=False)

    def test_vydelek_nepouziva_budoucnost(self):
        v = vydelky(CLOSE)
        self.assertTrue(pd.isna(v["vysledek_pot"].iloc[-1]))
        for sl in [c for c in v.columns if c.startswith("v_")]:
            self.assertTrue(pd.isna(v[sl].iloc[-1]))

    def test_skore_je_rolling_soucet(self):
        # malé skóre na 2 dnech
        v = vydelky(CLOSE)
        s = skore(v, okno=2)
        sl = [c for c in s.columns if c.startswith("s_")][0]
        # rolling(2).sum() - první hodnota NaN
        self.assertTrue(pd.isna(s[sl].iloc[0]))

    def test_skore_nepouziva_budouci_vydelek(self):
        idx = pd.date_range("2025-01-01", periods=3, freq="B")
        v = pd.DataFrame({"v_a": [1.0, 10.0, 100.0]}, index=idx)
        s = skore(v, okno=2)
        # Na konci dne 1 známe jen výdělek dne 0; výdělek dne 1 je teprve budoucí.
        self.assertTrue(pd.isna(s["s_a"].iloc[1]))
        self.assertAlmostEqual(s["s_a"].iloc[2], 11.0)

    def test_vyber_bere_indikator_s_nejvyssim_skore(self):
        idx = pd.date_range("2025-01-01", periods=3, freq="B")
        v = pd.DataFrame(
            {"v_a": [1.0, 2.0, 3.0], "v_b": [5.0, -1.0, 1.0], "vysledek_pot": [1.0, 2.0, 3.0]},
            index=idx,
        )
        s = pd.DataFrame({"s_a": [1.0, 3.0, 1.0], "s_b": [2.0, 1.0, 2.0]}, index=idx)
        vyber = aplikuj_vyber(v, s, top=1)
        # den 0: b má vyšší skóre -> v_b=5; den 1: a -> 2; den 2: b -> 1
        self.assertEqual(list(vyber.values), [5.0, 2.0, 1.0])

    def test_vyber_pouze_kladne_jde_mimo_trh(self):
        idx = pd.date_range("2025-01-01", periods=3, freq="B")
        v = pd.DataFrame(
            {"v_a": [1.0, 2.0, 3.0], "v_b": [5.0, -1.0, 1.0], "vysledek_pot": [1.0, 2.0, 3.0]},
            index=idx,
        )
        s = pd.DataFrame({"s_a": [-1.0, 3.0, -1.0], "s_b": [-2.0, 1.0, -0.5]}, index=idx)
        vyber = aplikuj_vyber(v, s, top=1, pouze_kladne=True)
        # den 0: nic kladného -> 0; den 1: a -> 2; den 2: nic kladného -> 0
        self.assertEqual(list(vyber.values), [0.0, 2.0, 0.0])


if __name__ == "__main__":
    unittest.main()
