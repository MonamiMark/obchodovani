# Lekce 26: test hrany inflace (CPI) → sazba

Status: active (navazuje na LR-0034; poslední neotestovaná hrana původního grafu)

Pokračování schváleného směru bez nového zadání od uživatele: po zisku (lekce 24–25) následuje stejná zkouška hrany pro CPI. Uživatel opakovaně řekl „Nechám to na tobě", takže zdroj, posun data a rozsah testu jsem zvolil sám pro výuku.

## Metodické rozhodnutí
- Zdroj `CPIAUCSL` z FREDu (BLS), měsíční, 957 hodnot 1947-01-01 → 2026-10-01. Datum v řadě je první den měsíce, ne den zveřejnění.
- Bezpečné datum zveřejnění = první den měsíce + 1 měsíc + 15 dní. Ověřeno proti harmonogramu BLS: říjen 2026 → 10. 11. 2026, prosinec 2026 → 13. 1. 2027. Posun je opatrný, ne přesný.
- Inflace = `(cpi / cpi.shift(12) - 1) * 100` (meziroční, v procentech).
- Testovaná proměnná `sazba` je **DGS10**, desetiletý výnos státní půjčky, ne cíl Fedu (ten je v datech ve sloupci `cil`). V lekci je to výslovně řečeno, aby nedošlo k záměně.
- `zmena_sazby_bp` = rozdíl sazby mezi dvěma po sobě jdoucími daty zveřejnění × 100. „Stejný měsíc" je současný pohyb (sazba se změnila dřív, než CPI vyšlo); ``dalsi mesic`` = `shift(-1)` je jediný skutečně dopředu-testovatelný pár.
- Sazba ke dni zveřejnění přes `merge_asof(..., direction="backward")`; víkendové datum vezme poslední obchodní den.
- Zachováno rozdělení ladicí ≤2022 / nevidená ≥2023 a kontrola po letech.

## Co vzniklo
- `code/inflace_sazba.py` – `datum_zverejneni`, `nacti_cpi`, `inflace`, `sazba_k_datumum`, `priprav`, `main`.
- `code/26_inflace_sazba.py` – spouštěč; `code/test_inflace_sazba.py` – 6 testů na malých tabulkách, bez internetu.
- `lessons/0026-inflace-a-sazba.html` – 7 sekcí, 4 otázky, úkol.
- `code/README.md`, `GLOSSARY.md`, `RESOURCES.md` – příkazy, pojmy a zdroje.

## TDD průběh
- RED: `ModuleNotFoundError: No module named 'inflace_sazba'` – dvakrát potvrzen (před i po úpravě fixture).
- Při přípravě testu jsem opravil nekonzistentní fixture: původní lineárně rostoucí CPI by dávalo meziroční inflaci 10,71 %, ne očekávaných 24 %. Nová tabulka (100 / 110 / 121) dává přesně 10 % v obou kontrolovaných měsících.
- GREEN: 6/6 nových testů; celá sada 25/25 (původních 19 + 6).

## Naměřené výsledky
- 945 řádků od 1948-02-16 do 2026-11-16, ale jen 118 použitelných párů (denní sazba začíná 29. 11. 2016).
- Stejný měsíc: +0,186 (118) celkem, +0,229 (72) ladicí, +0,054 (46) nevidené.
- Příští měsíc: +0,160 (118) celkem, +0,208 (73) ladicí, −0,002 (45) nevidené.
- Po letech (příští měsíc): 2017 −0,271, 2018 −0,037, 2019 −0,080, 2020 −0,616, 2021 −0,188, 2022 −0,094, 2023 −0,021, 2024 −0,481, 2025 −0,159, 2026 −0,059. Rok 2016 má n = 1, korelace NaN.

## Závěr
Hypotéza `inflace → sazba (+)` není podložená. V nevidené části korelace mizí a **každý jednotlivý rok je záporný, přestože celkem je korelace kladná** – celkové číslo je taženo rozdíly mezi roky, ne stabilním vztahem uvnitř roku. Žádné obchodní pravidlo. Meze: DGS10 není politická sazba Fedu, jen 118 měsíčních párů a málo změn sazby, sazba reaguje i na jiné zprávy.

Tím jsou otestovány všechny tři hrany původního grafu (`inflace → sazba`, `sazba → SPY`, `zisk firem → SPY`) a žádná neobstála jako pravidlo. Graf zůstává mapou hypotéz.

## Opravy v průběhu
- Překlep v kvízové odpovědi (zbytečné anglické slovo) a dvě drobné chyby v textu lekce opraveny před finální kontrolou.
- Ověřeno, že `sazba` v denních datech pochází z DGS10 (`code/18_data.py`) a že `GLOSSARY.md` už tento pojem tak definuje – lekce proto dostala výslovné upozornění, ne novou definici, která by si odporovala.

## Důsledek pro ZPD
Příští krok je rozhodnutí o dalším směru, nikoliv další hledání signálu ve stejných datech. Kandidáti: přidat nový měřitelný uzel do grafu, nebo změnit způsob kontroly (např. jiný časový krok). Uživatel rozhodne; do té doby žádný nový zdroj nestahovat.

Evidence: výpis `code/26_inflace_sazba.py`, testovací běh 25/25, kontrola kvízového JSON a odkazů, 30. 11. 2026.
