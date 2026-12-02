import unittest

import pandas as pd

from vyhled_maloobchod import vyhodnot


class TestVyhledMaloobchod(unittest.TestCase):
    def test_vstup_az_po_zprave_a_stejny_fiskalni_rok(self):
        seance = pd.to_datetime(["2025-05-16", "2025-05-19", "2025-05-20"])
        ceny = {
            "WMT": pd.DataFrame({"Open": [1, 100, 120], "Close": [2, 110, 150]}, index=seance),
            "XRT": pd.DataFrame({"Open": [1, 100, 100], "Close": [2, 100, 105]}, index=seance),
        }
        zpravy = pd.DataFrame([
            ("WMT", 2025, 0, "2024-05-01T10:00:00Z", 5, 6, ""),
            ("WMT", 2026, 0, "2025-02-01T10:00:00Z", 2, 3, ""),
            ("WMT", 2026, 1, "2025-05-16T14:00:00Z", 3, 4, ""),
        ], columns=["ticker", "fiskalni_rok", "ctvrtleti", "zverejneno_utc",
                    "eps_od", "eps_do", "slovni_posun"])

        radek, = vyhodnot(zpravy, ceny, dnu=2, naklad=0.01).itertuples(index=False)
        self.assertEqual(radek.zmena, "zvýšení")
        self.assertEqual(radek.vstup, seance[1])
        self.assertEqual(radek.vystup, seance[2])
        self.assertAlmostEqual(radek.rozdil, 0.441045)


if __name__ == "__main__":
    unittest.main()
