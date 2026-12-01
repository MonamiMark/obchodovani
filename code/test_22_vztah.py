"""Kontrola výpočtu korelace z lekce 22 na malé tabulce.

Spuštění: python code/test_22_vztah.py
Hodnoty jsou spočteny ručně: x=[1,2,3,4], y=[1,3,2,4] dává Pearsonovu korelaci 4/5.
"""
import unittest

import pandas as pd

from vztah import priprav, korelace, rozdel, po_rocich, maly_priklad

V = pd.DataFrame(
    {
        "zmena_sazby": [1.0, 2.0, 3.0, 4.0],
        "vysledek": [1.0, 3.0, 2.0, 4.0],
    },
    index=pd.to_datetime(
        ["2025-01-02", "2025-01-03", "2025-01-06", "2025-01-07"]
    ),
)


class TestVztah(unittest.TestCase):
    def test_posun_a_rok(self):
        v = priprav(V.copy())
        self.assertTrue(pd.isna(v["zmena_vcera"].iloc[0]))
        self.assertEqual(v["zmena_vcera"].iloc[1], 1.0)
        self.assertTrue((v["rok"] == 2025).all())

    def test_korelace(self):
        v = priprav(V.copy())
        c, n = korelace(v, "zmena_sazby", "vysledek")
        self.assertAlmostEqual(c, 0.8)
        self.assertEqual(n, 4)

    def test_vcera_a_rozdeleni(self):
        v = priprav(V.copy())
        _, n = korelace(v, "zmena_vcera", "vysledek")
        self.assertEqual(n, 3)
        train, drz = rozdel(v, "2025-01-07")
        self.assertEqual(len(train), 3)
        self.assertEqual(len(drz), 1)

    def test_po_rocich(self):
        v = priprav(V.copy())
        p = po_rocich(v, "zmena_sazby", "vysledek")
        self.assertEqual(list(p.index), [2025])
        self.assertAlmostEqual(p.loc[2025, "corr"], 0.8)
        self.assertEqual(int(p.loc[2025, "n"]), 4)

    def test_maly_priklad_je_symetricky(self):
        priklad, xy, yx = maly_priklad()
        self.assertEqual(list(priklad.columns), ["x", "y"])
        self.assertEqual(len(priklad), 4)
        self.assertAlmostEqual(xy, 0.8)
        self.assertAlmostEqual(yx, 0.8)


if __name__ == "__main__":
    unittest.main()
