import unittest

import pandas as pd

from mesicni_vyber_spy import simuluj


class TestMesicniVyberSpy(unittest.TestCase):
    def test_prepina_az_po_revizi_a_po_ztrate_naskoku_vraci_spy(self):
        datumy = pd.to_datetime([
            "2022-12-29", "2022-12-30", "2023-01-03", "2023-01-31",
            "2023-02-01", "2023-02-28", "2023-03-01",
        ])
        ceny = pd.DataFrame(
            {"Open": [100, 100, 100, 100, 80, 120, 130],
             "Close": [100, 110, 100, 80, 100, 130, 143]},
            index=datumy,
        )
        signaly = pd.DataFrame({"hotovost": [False] * len(datumy)}, index=datumy)

        vysledek, revize, _ = simuluj(
            ceny, signaly, "2023-01-01", okno=2, naklad=0.01,
        )

        self.assertEqual(list(revize["po"]), ["hotovost", "SPY"])
        self.assertEqual(list(vysledek["pravidlo"]), ["SPY", "SPY", "hotovost", "hotovost", "SPY"])
        self.assertAlmostEqual(vysledek.at[datumy[3], "Měsíční výběr"], 0.792)
        self.assertAlmostEqual(vysledek.at[datumy[4], "Měsíční výběr"], 0.78408)
        self.assertAlmostEqual(vysledek.at[datumy[-1], "Měsíční výběr"], 0.85386312)


    def test_pri_malem_naskoku_ponecha_spy_kvuli_nakladu_na_prodej(self):
        datumy = pd.to_datetime([
            "2022-12-29", "2022-12-30", "2023-01-03", "2023-01-31", "2023-02-01",
        ])
        ceny = pd.DataFrame(
            {"Open": [100, 100, 110, 110, 1], "Close": [100, 110, 110, 109.50, 1]},
            index=datumy,
        )
        signaly = pd.DataFrame({"hotovost": [False] * len(datumy)}, index=datumy)

        vysledek, revize, _ = simuluj(
            ceny, signaly, "2023-01-01", okno=2, naklad=0.01,
        )

        self.assertEqual(list(revize["po"]), ["SPY"])
        self.assertAlmostEqual(revize["náskok kandidáta po nákladu na přechod"].iloc[0],
                               -0.0054794520547945)
        self.assertEqual(list(vysledek["pravidlo"]), ["SPY"] * 3)


if __name__ == "__main__":
    unittest.main()
