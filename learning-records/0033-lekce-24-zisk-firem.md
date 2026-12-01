# Lekce 24: dá se změřit uzel „zisk firem"

Status: active (navazuje na LR-0032 a na dohodu „pokračujeme" z 30. 11. 2026)

Uživatel řekl „pokračujeme". Podle dřívější dohody („nechám to na tobě") jsem sám rozhodl, že nejdřív ověřím měřitelnost uzlu `zisk firem`, ne hranu `zisk firem → SPY`. Nový design ani nové dotazy jsem neotevíral – šlo o pokračování schváleného směru.

## Průzkum zdrojů
- FRED `CPROFIT` je zdarma dostupný bez API klíče přes `graph/fredgraph.csv?id=CPROFIT`; 319 čtvrtletí, 1947-01-01 → 2026-07-01, poslední hodnota 4 915,491. Stránka řady uvádí jednotku „Billions of Dollars, Seasonally Adjusted Annual Rate", kvartální frekvenci, aktualizaci 25. 11. 2026 a další vydání 23. 12. 2026. FRED výslovně upozorňuje, že data podléhají revizím.
- Shillerův soubor `ie_data.xls` má Last-Modified 17. 10. 2023 a `xlrd` v prostředí není – pro aktuální S&P 500 EPS nepoužitelný. Proto zvolen agregátní CPROFIT.
- BEA harmonogram (full 2026 a full-2025) dává konkrétní data prvního zveřejnění zisků: 9. 4. 2026 (Q4 2025), 28. 5. 2026 (Q1), 26. 8. 2026 (Q2), 25. 11. 2026 (Q3); dříve 27. 3. 2025, 29. 5. 2025, 28. 8. 2025, 23. 12. 2025. Strojově čitelný JSON vede na API s registrací, bez klíče neověřeno.

## Rozhodnutí (moje volba, ne výslovná volba uživatele)
- Naivní posun `datum ve FRED + 2 měsíce` selhává (Q2 2026 → 1. 6. místo 26. 8.). Posun `+ 5 měsíců` selhává u Q4 2025 (1. 3. místo 9. 4.). Zvolil jsem `+ 7 měsíců` od začátku čtvrtletí, tedy `konec čtvrtletí + 4 měsíce`. Je to opatrné pravidlo: zpožďuje data asi o měsíc navíc, ale nekupuje si předbíhání.
- CPROFIT považuji za přijatelný proxy pro uzel, **ne** za zisk S&P 500. V lekci i ve zdrojích je výslovně uvedeno, že BEA sčítá celou americkou ekonomiku včetně soukromých firem a že hodnoty jsou revidované.
- Jednotku (mld USD, sezónně očištěné, anualizované) jsem interpretoval jako tempo, ne jako peníze za čtvrtletí; pro směr růst/pokles je to použitelné.

## Co vzniklo
- `code/zisky.py` – `datum_zverejneni`, `nacti`, `zarovnej` (pomocí `merge_asof(..., direction="backward")`), `main`.
- `code/24_zisky.py` – spouštěč; `code/test_zisky.py` – 5 testů bez internetu.
- `code/data/graf_sp500_zisky.csv` – 2 494 denních řádků s novým sloupcem `zisk` (gitignore).
- `lessons/0024-zisk-firem.html` – 8 sekcí, 3 otázky v kvízu, úkol.
- `GLOSSARY.md` – sekce „Zisky firem (lekce 24)"; `RESOURCES.md` – CPROFIT a BEA harmonogram; `code/README.md` – nové příkazy a výstupní soubor.

## Klíčová čísla z běhu
- 319 čtvrtletí; poslední čtyři: Q4 2025 4 261,970; Q1 2026 4 325,407; Q2 2026 4 709,453; Q3 2026 4 915,491.
- 2 494 denních řádků, všech se ziskem; první 29. 11. 2016.
- Q2 2026 se v denních datech objeví 2. 11. 2026 (hodnota 4 709,453); Q3 2026 (4 915,491) se v nich neobjeví vůbec, protože bezpečný den je 1. 2. 2027.
- Testy: 5 nových, 15 celkem, vše zelené.

## Důsledek pro ZPD
Uživatel má jednou větou vysvětlit rozdíl mezi datem ve FRED a datem zveřejnění na Q4 2025. Příští krok: otestovat hranu `zisk firem → SPY` na ladicí a nevidené části, se stejnou opatrností jako v lekci 22.

## Kontrola porozumění (30. 11. 2026)
Uživatel vyjádřil rozdíl vlastními slovy přesně: datum ve FRED je „konec předchozího čtvrtletí plus jeden den" (tedy první den čtvrtletí), datum zveřejnění je „doba, kdy zisky byly zveřejněny". Rozumí tedy rozdílu mezi popiskem období a okamžikem, kdy číslo poprvé existovalo. Konkrétně pro Q4 2025: ve FRED 2025-10-01, zveřejnění 2026-04-09, naše bezpečné datum 2026-05-01.

Poučení: u ekonomických řad nestačí znát zdroj a jednotku – je třeba ověřit konkrétní datum zveřejnění a revize; a vlastní první odhad posunu (+5 měsíců) jsem musel opravit na základě harmonogramu, ne ponechat proto, že se hodil.

Evidence: stažení FRED/BEA a výpis `code/24_zisky.py` 30. 11. 2026; testovací běh 15/15.
