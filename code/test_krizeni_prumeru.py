import unittest

import pandas as pd

from krizeni_prumeru import prubeh_backtestu


class TestKrizeniPrumeru(unittest.TestCase):
    def test_oteviraci_cena_dalsi_seance_a_naklady(self):
        datumy = pd.date_range("2026-01-05", periods=6, freq="B")
        ceny = pd.DataFrame(
            {"Open": [10, 10, 10, 30, 50, 80], "Close": [10, 9, 20, 40, 15, 70]},
            index=datumy,
        )
        vysledek = prubeh_backtestu(ceny, datumy[2], datumy[-1], 0.01, rychly=1, pomaly=2)

        self.assertEqual(list(vysledek["Pozice"]), [False, True, True, False])
        self.assertAlmostEqual(vysledek["Strategie"].iloc[0], 1)
        self.assertAlmostEqual(vysledek["Strategie"].iloc[1], 1.32)
        self.assertAlmostEqual(vysledek["Strategie"].iloc[2], 0.495)
        self.assertAlmostEqual(vysledek["Strategie"].iloc[-1], 2.6136)
        self.assertAlmostEqual(vysledek["Držet AAPL"].iloc[-1], 6.8607)


if __name__ == "__main__":
    unittest.main()
