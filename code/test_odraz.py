"""Kontrola lekce 30: odrazové zóny z dokončených poklesů/růstů.

Spuštění: python code/test_odraz.py
"""
import unittest

import pandas as pd

from odraz import dokoncene_poklesy, dokoncene_rusty, priprav

# Close: 10,9,8,9,10,9,7,8
# Poklesy: 10->8 = 20% (potvrzen dnem s 9), 10->7 = 30% (potvrzen dnem s 8)
DF = pd.DataFrame(
    {"Close": [10.0, 9.0, 8.0, 9.0, 10.0, 9.0, 7.0, 8.0]},
    index=pd.date_range("2025-01-01", periods=8, freq="B"),
)


class TestOdraz(unittest.TestCase):
    def test_dokoncene_poklesy(self):
        p = dokoncene_poklesy(DF["Close"])
        # na dni potvrzení odrazu má velikost poklesu v %
        self.assertTrue(pd.isna(p.iloc[0]))
        self.assertTrue(pd.isna(p.iloc[2]))
        self.assertAlmostEqual(p.iloc[3], 20.0)
        self.assertAlmostEqual(p.iloc[7], 30.0)

    def test_dokoncene_rusty(self):
        # Close: 10,11,12,11 -> růst 20% potvrzen dnem s 11
        r = dokoncene_rusty(pd.Series([10.0, 11.0, 12.0, 11.0]))
        self.assertAlmostEqual(r.iloc[3], 20.0)

    def test_priprav_vytvori_signaly(self):
        t = priprav(DF, okno=5, metoda="median")
        self.assertIn("signal", t.columns)
        self.assertTrue(t["signal"].dropna().isin([0, 1]).all())

    def test_priprav_nema_lookahead(self):
        t = priprav(DF, okno=5, metoda="median")
        # poslední výnos_pot je NaN
        self.assertTrue(pd.isna(t["vysledek_pot"].iloc[-1]))

    def test_median_a_prumer_daji_ruzny_prah(self):
        # dokončené poklesy: 10%, 10%, 40% -> median 10, mean 20
        close = pd.Series([100, 90, 91, 100, 90, 91, 100, 60, 61, 100, 95])
        t_med = priprav(pd.DataFrame({"Close": close}), okno=20, metoda="median")
        t_avg = priprav(pd.DataFrame({"Close": close}), okno=20, metoda="mean")
        # po třetím potvrzeném poklesu (index 8, hodnota 40%) se prahy liší
        self.assertAlmostEqual(t_med["prah_pokles"].iloc[8], 10.0)
        self.assertAlmostEqual(t_avg["prah_pokles"].iloc[8], 20.0)

    def test_drzi_pozici_do_prodejniho_signalu(self):
        # malý dokončený pokles stanoví nízký práh; velký aktuální pokles koupí;
        # pak malé pohyby bez prodejního signálu -> drží.
        close = pd.Series([100.0, 98.0, 99.0, 100.0, 90.0, 85.0, 86.0, 85.0, 86.0])
        t = priprav(pd.DataFrame({"Close": close}), okno=20, metoda="median")
        # od indexu 5 (aktuální pokles 15% > práh 2%) by měl držet
        self.assertEqual(t["signal"].iloc[5], 1.0)
        self.assertTrue((t["signal"].iloc[5:] == 1.0).all())


if __name__ == "__main__":
    unittest.main()
