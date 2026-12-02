# Spuštění kódu (macOS i Windows)

Virtuální prostředí `code/.venv` je připravené a obsahuje `pandas`, `yfinance`, `alpaca-py`, `requests` a `beautifulsoup4`.
Není součástí gitu (`.gitignore`), takže po stažení repozitáře ho vytvoříš znovu podle svého systému.

## První nastavení

| | macOS / Linux | Windows (PowerShell) |
|---|---|---|
| Vytvoření | `python3 -m venv code/.venv` | `py -3.13 -m venv code\.venv` |
| Aktivace | `source code/.venv/bin/activate` | `code\.venv\Scripts\Activate.ps1` |
| Případná instalace | `python -m pip install pandas yfinance alpaca-py requests beautifulsoup4` | `python -m pip install pandas yfinance alpaca-py requests beautifulsoup4` |

Kontrola: `python -c "import pandas, yfinance, alpaca, requests, bs4; print('OK')"`.

## Každodenní použití

Výsledky jsou v [přehledu otestovaných hypotéz](../learning-records/PREHLED-TESTU.md).

Po aktivaci je příkaz na obou systémech stejný (lomítka fungují i ve Windows):

```
python code/01_stahni_data.py SPY 10
python code/02_backtest.py SPY
python code/03_alpaca_paper.py
python code/05_pandas_minimum.py
python code/18_data.py            # stáhne sazbu DGS10 a zarovná ji s cenou SPY
python code/20_zasahy.py          # přidá datumy jednání FOMC a porovná dny
python code/test_20_zasahy.py     # kontrola výpočtu na čtyřdenní tabulce
python code/21_rozhodnuti.py      # přidá cíl Fedu a dvouletý výnos
python code/test_21_rozhodnuti.py # kontrola posunu změny cíle na malé tabulce
python code/22_vztah.py           # otestuje hranu sazba -> SPY na rozdělených datech
python code/test_22_vztah.py      # kontrola korelace a rozdělení na malé tabulce
python code/24_zisky.py           # přidá čtvrtletní zisky firem (CPROFIT) k denním datům
python code/test_zisky.py         # kontrola data zveřejnění a zarovnání na malé tabulce
python code/25_zisk_spy.py        # otestuje hranu zisk firem -> SPY na čtvrtletních datech
python code/test_zisk_vs_spy.py   # kontrola růstu zisku a výnosů na malé tabulce
python code/26_inflace_sazba.py   # otestuje hranu inflace -> sazba (DGS10) na měsíčních datech
python code/test_inflace_sazba.py # kontrola data zveřejnění CPI a zarovnání sazby na malé tabulce
python code/27_pohlceni.py        # otestuje býčí pohlcení jako vztah dvou svíček
python code/test_pohlceni.py      # kontrola pohlcení a klouzavého průměru na malé tabulce
python code/28_okna.py            # otestuje souhlas 5/20/60denních oken
python code/test_okna.py          # kontrola výnosů oken a souhlasu na malé tabulce
python code/29_indikatory.py      # 10 indikátorů, skóre v čase, výběr top 1/2/3
python code/test_indikatory.py    # kontrola RSI, výdělků, skóre bez lookaheadu a výběru
python code/30_odraz.py           # odrazové zóny: medián/průměr dokončených poklesů/růstů, SPY+QQQ
python code/test_odraz.py         # kontrola odrazových zón na malé tabulce
python code/ai_infrastruktura.py --stahni  # stáhne závěry GRID, XLU, SPY a porovná koš se SPY
python code/krizeni_prumeru.py    # SMA 20/50 na AAPL po stažení dat příkazem 01_stahni_data.py AAPL 11
python code/vyhled_maloobchod.py # reakce WMT a TGT po změně ročního výhledu, benchmark XRT
python code/mesicni_vyber_spy.py --stahni # měsíční výběr z pravidel s možností držet SPY
python code/navrat_k_maximu.py --stahni # nákup sektorů v propadu a prodej při novém maximu
python code/vklady.py             # pravidelné vklady s brzdou nad 50letým trendem (^GSPC, SPY, TB3MS)
python code/test_vklady.py        # kontrola prahů, rezervy a uvolnění na malé tabulce
```

Bez aktivace můžeš použít přímo `code/.venv/bin/python` (mac) nebo `code\.venv\Scripts\python` (Windows).

## Proměnné prostředí pro Alpaca paper

| | macOS / Linux | Windows (PowerShell) |
|---|---|---|
| Klíče | `export ALPACA_KEY="tvůj_paper_klíč"` a `export ALPACA_SECRET="tvůj_paper_secret"` | `$env:ALPACA_KEY = "tvůj_paper_klíč"` a `$env:ALPACA_SECRET = "tvůj_paper_secret"` |

Klíče nikdy nevkládej do kódu, souboru ani do chatu. Skript `03_alpaca_paper.py` má natvrdo `paper=True`.

## Data

Skripty ukládají stažená data do `code/data/` (taktéž mimo git). První spuštění každého backtestu proto předchází `01_stahni_data.py`; skripty `08_momentum.py` a `09_naklady_a_ucits.py` si svá data stáhnou samy. Pro graf příčin vznikají `graf_sp500.csv` (SPY + sazba) a `graf_sp500_zasahy.csv` (navíc denní výnos, změna sazby a příznaky jednání) a `graf_sp500_rozhodnuti.csv` (cíl Fedu, změna cíle, dvouletý výnos a zařazení do skupin) a `graf_sp500_zisky.csv` (navíc čtvrtletní zisk firem zarovnaný na dny). Skript `26_inflace_sazba.py` si stahuje měsíční CPI (`CPIAUCSL`) přímo z FREDu a žádný nový soubor neukládá. Skript `29_indikatory.py` ukládá `code/data/indikatory_skore*.csv` a `*.html` (časový průběh skóre) a může pracovat i s jinými tickery, např. `main("QQQ", okno_skore=60)`. Skript `30_odraz.py` testuje odrazové zóny (okno 60d, medián/průměr) na SPY a QQQ; další tickery (např. GLD, XLE) lze stáhnout přes `01_stahni_data.py` a spustit `from odraz import main; main("GLD")`. Skripty `20_zasahy.py`, `21_rozhodnuti.py`, `24_zisky.py` a `26_inflace_sazba.py` potřebují připojení k internetu – čtou oficiální kalendáře Federal Reserve a řady FRED.
