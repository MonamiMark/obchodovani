"""Kontrola lekce 26: CPI, datum zveřejnění a změna sazby.

Spuštění: python code/test_inflace_sazba.py

Hodnoty jsou ručně spočtené z malých tabulek a z harmonogramu BLS.
Žádný test nevolá internet.
"""
import unittest

import pandas as pd

from inflace_sazba import datum_zverejneni, inflace, nacti_cpi, priprav

# CPI: 12 měsíců za 100, dalších 12 za 110, poslední za 121.
# Díky tomu je meziroční inflace vždy přesně 10 %, ručně spočítatelné.
CPI = pd.Series(
    [100.0] * 12 + [110.0] * 12 + [121.0],
    index=pd.date_range("2024-10-01", periods=25, freq="MS"),
)

# Sazba se změní 13. 11. 2026. Dení data jsou záměrně dvěma dny dřív
# než datum zveřejnění CPI, aby se ukázalo forward fill.
DNI = pd.DataFrame(
    {"sazba": [4.00, 4.25]},
    index=pd.to_datetime(["2026-10-13", "2026-11-13"]),
)


class TestInflaceSazba(unittest.TestCase):
    def test_inflace_za_12_mesicu(self):
        i = inflace(CPI)
        self.assertTrue(pd.isna(i.iloc[0]))
        self.assertTrue(pd.isna(i.iloc[11]))
        self.assertAlmostEqual(i.iloc[12], 10.0)
        self.assertAlmostEqual(i.iloc[24], 10.0)

    def test_datum_zverejneni_je_po_bls(self):
        # BLS: rijen 2026 -> 10. 11. 2026, prosinec 2026 -> 13. 1. 2027.
        self.assertEqual(datum_zverejneni("2026-10-01"), pd.Timestamp("2026-11-16"))
        self.assertGreaterEqual(datum_zverejneni("2026-10-01"), pd.Timestamp("2026-11-10"))
        self.assertGreaterEqual(datum_zverejneni("2026-12-01"), pd.Timestamp("2027-01-13"))

    def test_zmena_sazby_z_obou_datu(self):
        t = priprav(CPI, DNI)
        self.assertTrue(pd.isna(t.loc["2026-10-16", "zmena_sazby_bp"]))
        self.assertEqual(t.loc["2026-11-16", "zmena_sazby_bp"], 25.0)

    def test_zarovneni_nepredbiha_denni_sazbu(self):
        t = priprav(CPI, DNI)
        self.assertEqual(t.index.name, "zverejneni")
        self.assertEqual(t.loc["2026-10-16", "sazba"], 4.00)
        self.assertEqual(t.loc["2026-11-16", "sazba"], 4.25)

    def test_priprav_obsahuje_inflaci(self):
        t = priprav(CPI, DNI)
        self.assertAlmostEqual(t.loc["2026-10-16", "inflace"], 10.0)
        self.assertAlmostEqual(t.loc["2026-11-16", "inflace"], 10.0)

    def test_nacti_cpi_z_fred_csv(self):
        text = (
            "observation_date,CPIAUCSL\n"
            "2026-09-01,336.298\n"
            "2026-10-01,337.476\n"
        )
        cpi = nacti_cpi(text)
        self.assertEqual(cpi.name, "cpi")
        self.assertAlmostEqual(cpi.loc["2026-10-01"], 337.476)


if __name__ == "__main__":
    unittest.main()
