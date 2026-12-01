# Lekce 25: test hrany zisk firem → SPY

Status: active (navazuje na LR-0033; uživatel řekl „ano, jdeme testovat")

Pokračování schváleného směru: po měřitelnosti uzlu (lekce 24) následuje stejná zkouška hrany, jakou v lekci 22 dostala sazba. Uživatel nepožadoval nový design ani nová data nad rámec CPROFIT a SPY.

## Metodické rozhodnutí
- Zisk je denně konstantní, takže denní korelace se ziskem by měřila jen opakování téhož čísla. Přešel jsem na čtvrtletní krok: jeden řádek = jedno datum zveřejnění.
- Z každého zveřejnění počítám `rust` (mezikvartální procentní změna zisku) a dva výnosy SPY: `vysledek_pred` (od předchozího zveřejnění k tomuto, současné čtvrtletí) a `vysledek_pot` (od tohoto zveřejnění k dalšímu, skutečná předpověď).
- Cenu ke dni zveřejnění bere `merge_asof(..., direction="backward")` jako poslední zavřenou cenu. Den zveřejnění může být neděle.
- Zachováváme rozdělení ladicí ≤2022 / nevidená ≥2023 a kontrolu po letech z lekce 22.

## Co vzniklo
- `code/zisk_vs_spy.py` – `priprav_ctvrtleti`, `cena_k_datumum`, `vysledky`, `spoj`, `main`.
- `code/25_zisk_spy.py` – spouštěč; `code/test_zisk_vs_spy.py` – 4 testy na malých tabulkách, bez internetu.
- `lessons/0025-zisk-a-spy.html` – 7 sekcí, 3 otázky, úkol.
- `code/README.md` a `GLOSSARY.md` – nové příkazy a pojmy (mezikvartální růst, výnos před/po zveřejnění).

## Naměřené výsledky
- 319 čtvrtletí v řadě, ale jen 40 použitelných párů (denní data SPY od 29. 11. 2016).
- Současné čtvrtletí: +0,072 (40) celkem, +0,155 (23) ladicí, −0,252 (17) nevidené.
- Následující čtvrtletí: +0,041 (40) celkem, +0,113 (24) ladicí, −0,262 (16) nevidené.
- Po letech (n = 4 v každém): 2017 −0,900, 2018 +0,167, 2019 −0,632, 2020 −0,218, 2021 +0,508, 2022 +0,851, 2023 −0,717, 2024 −0,177, 2025 +0,693, 2026 −0,697. Znaménko se obrací šestkrát.
- Korelace s výnosem před a po zveřejnění jsou téměř stejné; samotné zveřejnění tedy vztah nezmění. Důvod (anticipace trhem versus společný hospodářský cyklus) z těchto čísel neplyne.

## Závěr
Hypotéza kladného vztahu `zisk firem → SPY` není podložená: v nevidené části má korelace opačné znaménko a po letech je nestabilní. Žádné obchodní pravidlo. Hrana zůstává hypotézou s mechanismem, ne prokázaným vztahem. Meze: malý počet párů, CPROFIT pokrývá celou ekonomiku, data jsou revidovaná.

## Oprava v průběhu
První výpis `po_rocich` obsahoval desítky prázdných let 1947–2016 a 2027 s n = 0. Přidán filtr `p[p["n"] > 0]` a index přejmenován na `zverejneni`. Přejmenování jsem nejdřív otestoval (červený test), pak implementoval.

## Upřesnění významu od uživatele (30. 11. 2026)
Uživatel řekl: „výsledek před je vliv zisků na trh, ne reakce trhu na oznámení, na rozdíl od výsledek po". Souhlasím a upravil jsem lekci, slovník a kvíz (čtvrtá otázka). `vysledek_pred` nemůže být reakcí, protože hodnota v době výnosu ještě nebyla zveřejněná; `vysledek_pot` reakci obsahuje, ale jako celé čtvrtletí, ne jako čisté jednodenní okno. Podobnost obou korelací proto nelze vykládat jako důkaz, že trh číslo dopředu znal – obě okna mohou sdílet stejný hospodářský faktor.

## Důsledek pro ZPD
Příští krok: otestovat poslední neprověřenou hranu původního grafu `inflace (CPI) → sazba`. CPI v kódu zatím není, takže půjde o nový měsíční zdroj (FRED/BLS) se zpožděním zveřejnění a opatrným posunem, jako v lekci 24.

Poučení: u pomalejší proměnné je třeba změnit krok analýzy, ne jen prodloužit okno; a „výsledek po zveřejnění" je jediný, který má nárok být předpovědí.

Evidence: výpis `code/25_zisk_spy.py` a testovací běh 19/19, 30. 11. 2026.
