import unittest

import pandas as pd

from ai_infrastruktura import prubeh_backtestu


class TestAiInfrastruktura(unittest.TestCase):
    def test_pul_na_pul_pri_nakupu_pak_drift_a_shodne_naklady(self):
        datumy = pd.date_range("2026-01-05", periods=5, freq="B")
        ceny = pd.DataFrame(
            {"GRID": [90, 100, 200, 200, 1000],
             "XLU": [90, 100, 100, 200, 1000],
             "SPY": [90, 100, 125, 150, 1000]},
            index=datumy,
        )
        prubeh = prubeh_backtestu(ceny, "2026-01-06", "2026-01-08", naklad=0.01)

        self.assertEqual(list(prubeh.index), list(datumy[1:4]))
        self.assertAlmostEqual(prubeh["Koš"].iloc[0], 0.99)
        self.assertAlmostEqual(prubeh["Koš"].iloc[1], 1.485)
        self.assertAlmostEqual(prubeh["Koš"].iloc[2], 1.9602)
        self.assertAlmostEqual(prubeh["SPY"].iloc[2], 1.47015)


if __name__ == "__main__":
    unittest.main()
