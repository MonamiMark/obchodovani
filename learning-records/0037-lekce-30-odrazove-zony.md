# Lekce 30: Odrazové zóny z dokončených poklesů a růstů

Status: active (navazuje na lekci 29; uživatel chtěl testovat „odrazové zóny" podle souvislých poklesů/růstů)

## Zadání od uživatele
- Okno posledních `x` dnů (zvoleno `x=60` obchodních dní).
- Pokles = souvislé klesání den za dnem od lokálního vrcholu do lokálního dna. Růst symetricky.
- Velikost = procentní změna vrchol→dno / dno→vrchol.
- Dokončený pohyb se počítá až po potvrzení obratu.
- Práh = medián nebo průměr dokončených pohybů v okně (testovat obojí).
- Nákup: aktuální pokles > práh poklesů. Prodej: aktuální růst > práh růstů. Prodej = hotovost; držet do opačného signálu.
- Aktuální nedokončený pokles/růst může signál vyvolat. Bez lookaheadu.
- Otestovat na SPY, pak QQQ; uživatel pak doplnil specializované fondy (GLD, XLE).

## Implementace
- `code/odraz.py`: `dokoncene_poklesy`, `dokoncene_rusty`, `_prah` (median/mean), `priprav`, `report`, `main`.
- `code/test_odraz.py`: 6 testů (dokončené poklesy/růsty, signál, NaN na konci, median vs mean, držení do prodeje).
- `code/30_odraz.py`: spouštěč pro SPY/QQQ; GLD/XLE spočteny samostatně.

## Výsledky (x=60, signál D → výnos D+1, suma = prostý součet denních %)

| Fond | Období | vždy | median | mimo | mean | mimo |
|---|---:|---:|---:|---:|---:|---:|
| SPY | celé | +0.0604% / +151.79% | +0.0311% / +78.24% | 1438 | +0.0305% / +76.59% | 1564 |
| SPY | ≥2023 | +0.0758% / +74.17% | +0.0277% / +27.13% | 563 | +0.0318% / +31.13% | 584 |
| QQQ | celé | +0.0831% / +208.74% | +0.0595% / +149.38% | 1506 | +0.0603% / +151.39% | 1480 |
| QQQ | ≥2023 | +0.1054% / +103.43% | +0.0502% / +49.27% | 598 | +0.0465% / +45.65% | 581 |
| GLD | celé | +0.0488% / +122.60% | +0.0238% / +59.71% | 1254 | +0.0209% / +52.42% | 1256 |
| GLD | ≥2023 | +0.0756% / +74.14% | +0.0561% / +55.07% | 473 | +0.0455% / +44.67% | 444 |
| XLE | celé | +0.0547% / +137.44% | +0.0129% / +32.45% | 1290 | +0.0035% / +8.77% | 1405 |
| XLE | ≥2023 | +0.0634% / +62.19% | +0.0096% / +9.45% | 496 | +0.0363% / +35.57% | 552 |

## Závěr
Žádná varianta této jednoduché definice neporazila „vždy v fondu" na testovaných fondech v neviděné části ≥2023. GLD median ≥2023 byl relativně nejblíž, ale stále pod benchmarkem. Strategie tráví velkou část času mimo trh; vynechané dny zde nepřidaly hodnotu. Není to obecný důkaz, že držení je vždy nejlepší, ani důkaz, že timing nikdy nefunguje — je to výsledek konkrétní definice, bez poplatků/skluzu/daní, na vybraných fondech a období.

## Soubory
- `code/odraz.py`, `code/test_odraz.py`, `code/30_odraz.py`
- `code/data/GLD.csv`, `code/data/XLE.csv` (stažená data; data/ mimo git)
- `lessons/0030-odrazove-zony.html`

Evidence: `test_odraz.py` 6/6, `discover` 48/48, běh 30_odraz + GLD/XLE, 1. 12. 2026.