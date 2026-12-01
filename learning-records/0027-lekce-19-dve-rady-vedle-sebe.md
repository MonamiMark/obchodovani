# Lekce 19: stažení a zarovnání dvou řad (SPY + sazba)

Status: active (navazuje na LR-0026)

Uživatel odpověděl na retrieval otázku správně (inflace = měsíčně, index spotřebitelských cen) a výslovně požádal o stažení dat: „ano stáhni".

Vytvořen `code/18_data.py` a `lessons/0019-dve-rady-vedle-sebe.html`. Skript stahuje DGS10 z FRED přes `requests` (bez API klíče), čte SPY z existujícího CSV, zarovnává na společné dny, posouvá sazbu o jeden den a ukládá `code/data/graf_sp500.csv` se sloupci `SPY, sazba, sazba_vcera`.

Problém a řešení: `pandas.read_csv(url)` v tomto prostředí selhal na SSL certifikátech (`CERTIFICATE_VERIFY_FAILED`). Ověřeno, že `requests` + certifi funguje; použito `requests.get` + `StringIO`. Ověřování certifikátů jsem nevypínal.

Ověřený výstup: SPY 2514 řádků (2016-11-28 až 2026-11-27), DGS10 16210 řádků (od 1962, poslední 2026-11-25 = 4,85 %), po zarovnání 2495 společných dnů (2016-11-28 až 2026-11-25). První řádky: 2016-11-29 SPY 188.656 / sazba 2.30 / sazba_vcera 2.32.

Lekce vysvětluje každý řádek kódu na třídenní tabulce: `index_col` + `parse_dates`, `replace(".", pd.NA).dropna()`, `pd.DataFrame({...}).dropna()`, `shift(1)`, `to_csv`. Posun sazby je zdůvodněn tím, že sazba vychází z uzávěrových kotací a je zveřejněna po uzávěrce. Zdroj FRED DGS10 přidán do RESOURCES.md.

Důsledek pro ZPD: uživatel má spustit skript a na třídenní tabulce vysvětlit, proč úterý má v `sazba_vcera` hodnotu 2,0. Pak se podíváme, zda se vztah vůbec ukazuje, s důrazem na riziko náhody. Kvíz (3 otázky) a odkazy ověřeny.

Evidence: výpis skriptu a ověřený webový zdroj 29. 11. 2026.
