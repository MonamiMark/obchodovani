"""Kontrola výpočtu z lekce 21 na malé tabulce.

Spuštění: python code/test_21_rozhodnuti.py
Očekávané hodnoty jsou spočteny ručně, ne z kódu.
"""
import unittest

import pandas as pd

from rozhodnuti import dopln, shrnuti

# Středa je jednání. Fed oznámí zvýšení cíle o 25 b.b., ale FRED ho zaznamená
# až ve čtvrtek (účinnost od dalšího dne). Dvouletý výnos stoupne o 23 b.b.
V = pd.DataFrame(
    {
        "SPY": [100.0, 101.0, 99.0, 100.0],
        "sazba": [4.00, 4.02, 4.15, 4.14],
        "vysledek": [float("nan"), 0.01, -1 / 101, 1 / 99],
        "zmena_sazby": [float("nan"), 0.02, 0.13, -0.01],
        "den_rozhodnuti": [False, False, True, False],
    },
    index=pd.to_datetime(
        ["2026-01-26", "2026-01-27", "2026-01-28", "2026-01-29"]
    ),
)
CIL = pd.Series([4.00, 4.00, 4.00, 4.25], index=V.index)
D2 = pd.Series([3.50, 3.52, 3.75, 3.76], index=V.index)


class TestRozhodnuti(unittest.TestCase):
    def test_posun_cile_a_priznaky(self):
        v = dopln(V.copy(), CIL, D2)
        self.assertAlmostEqual(v["zmena_cil_bp"].iloc[2], 25.0)
        self.assertTrue(pd.isna(v["zmena_cil_bp"].iloc[3]))
        self.assertAlmostEqual(v["zmena_2y_bp"].iloc[2], 23.0)
        self.assertEqual(v["skupina"].iloc[2], "zvýšení")
        self.assertTrue(v["prekvapeni_2y"].iloc[2])
        self.assertFalse(v["prekvapeni_2y"].iloc[1])

    def test_shrnuti(self):
        v = dopln(V.copy(), CIL, D2)
        s = shrnuti(v, "skupina")
        self.assertEqual(list(s.index), ["zvýšení"])
        self.assertEqual(int(s.loc["zvýšení", "dnu"]), 1)
        self.assertAlmostEqual(s.loc["zvýšení", "prum_vysledek"], -1 / 101)
        self.assertAlmostEqual(s.loc["zvýšení", "prum_abs_2y_bp"], 23.0)


if __name__ == "__main__":
    unittest.main()
