"""Kontrolalekce 24: datum zveřejnění, načtení FRED CSV a zarovnání na dny.

Spuštění: python code/test_zisky.py

Očekávané hodnoty jsou spočteny ručně z malé tabulky a z oficiálního
harmonogramu BEA (viz RESOURCES.md). Žádný test nevolá internet.
"""
import unittest

import pandas as pd

from zisky import datum_zverejneni, nacti, zarovnej

CSV = """observation_date,CPROFIT
2025-01-01,100.5
2025-04-01,110
2025-07-01,.
2025-10-01,120
"""

ZISKY = pd.DataFrame(
    {"zisk": [100.0, 200.0]},
    index=pd.to_datetime(["2025-01-01", "2025-04-01"]),
)

DNI = pd.DataFrame(
    {"vysledek": [1.0, 2.0, 3.0, 4.0]},
    index=pd.to_datetime(["2025-07-31", "2025-08-01", "2025-08-04", "2025-11-03"]),
)


class TestZisky(unittest.TestCase):
    def test_posun_neni_pred_prvni_zverejneni(self):
        # BEA: Q4 2025 profity vyšly 9. 4. 2026, Q2 2026 vyšly 26. 8. 2026.
        self.assertGreaterEqual(datum_zverejneni("2025-10-01"), pd.Timestamp("2026-04-09"))
        self.assertGreaterEqual(datum_zverejneni("2026-04-01"), pd.Timestamp("2026-08-26"))

    def test_posun_je_ctvrtletne(self):
        self.assertEqual(datum_zverejneni("2025-01-01"), pd.Timestamp("2025-08-01"))
        self.assertEqual(datum_zverejneni("2025-04-01"), pd.Timestamp("2025-11-01"))

    def test_nacti_csv_bez_chybejicich_dnu(self):
        z = nacti(CSV)
        self.assertEqual(z.index[0], pd.Timestamp("2025-01-01"))
        self.assertEqual(list(z.index), list(pd.to_datetime(["2025-01-01", "2025-04-01", "2025-10-01"])))
        self.assertEqual(list(z.columns), ["zisk"])
        self.assertEqual(list(z["zisk"]), [100.5, 110.0, 120.0])

    def test_zarovneni_nepredbiha_zverejneni(self):
        v = zarovnej(ZISKY, DNI)
        self.assertEqual(list(v["vysledek"]), [1.0, 2.0, 3.0, 4.0])
        self.assertTrue(pd.isna(v["zisk"].iloc[0]))
        self.assertEqual(v["zisk"].iloc[1], 100.0)
        self.assertEqual(v["zisk"].iloc[2], 100.0)

    def test_zarovneni_dalsi_ctvrtleti_az_po_zverejneni(self):
        v = zarovnej(ZISKY, DNI)
        self.assertEqual(v.loc["2025-11-03", "zisk"], 200.0)


if __name__ == "__main__":
    unittest.main()
