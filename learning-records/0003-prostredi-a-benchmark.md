# Lokální prostředí funguje a benchmark je spočítán

Na stroji je Python 3.13 přes `py` (příkaz `python` je jen stub z Microsoft Store); venv `code\.venv` má yfinance a pandas. Skript `code/01_stahni_data.py` stáhl SPY za 10 let: ~14,3 % ročně, max drawdown −33,7 %. Znalost, že každá strategie se měří proti benchmarku po nákladech, je zatím jen vyložena – ověřit v lekci 3, až ji uživatel použije.
