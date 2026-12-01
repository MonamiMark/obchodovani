# Prostředí funguje na macOS i Windows

Status: active (doplňuje LR-0003)

Původní lekce používaly výhradně Windows příkazy (`py -3.13`, `code\.venv\Scripts\python`, `$env:`). Vytvořeno `code/.venv` s `pandas`, `yfinance` a `alpaca-py` (Python 3.13 na macOS) a sdílený návod `code/README.md` s postupem pro oba systémy. Lekce i docstringy skriptů teď používají po aktivaci stejný příkaz `python code/...`; rozdílné jsou jen kroky vytvoření/aktivace a nastavení proměnných prostředí.

Smoke test: `05_pandas_minimum.py` a `01_stahni_data.py SPY 10` proběhly bez chyb (2514 dní, 2016–2026). Virtuální prostředí a `code/data/` jsou v `.gitignore`.

Evidence: výpis z shellu 29. 11. 2026.
