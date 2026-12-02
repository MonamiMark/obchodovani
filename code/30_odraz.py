"""Spouštěč lekce 30: odrazové zóny.

python code/30_odraz.py
"""
from odraz import main

if __name__ == "__main__":
    for ticker in ["SPY", "QQQ"]:
        main(ticker=ticker, okno=60)
        print("\n" + "=" * 60)
