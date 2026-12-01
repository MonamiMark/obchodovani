# Lekce 20: první přirozený experiment (proxy přes datum jednání FOMC)

Status: active (navazuje na LR-0028)

Uživatel odpověděl „ano" na návrh sehnat a přidat kalendář rozhodnutí centrální banky a porovnat reakci SPY v ty dny. Pokračuje tak cesta z LR-0028: zásah místo víc stejných pozorování.

## Co vzniklo
- `code/zasahy.py` – načtení oficiálních datumů prohlášení FOMC (kalendář `?view=all` pro 2021–2027, historické roční stránky pro 2016–2020), výpočet denního výnosu `pct_change()`, změny sazby `diff()`, označení `isin()` a `velka_zmena` (prah 0,10 p.b. – naše volba), porovnání dvou skupin.
- `code/20_zasahy.py` – číslovaný spouštěč (výpočet je v `zasahy.py`, aby šel testovat).
- `code/test_20_zasahy.py` – tři testy na čtyřdenní tabulce s ručně spočtenými hodnotami. Seam = veřejný výsledek (datumy z HTML, sloupce tabulky, průměry skupin), ne vnitřní kroky. Red → green ověřeno.
- `lessons/0020-prirozeny-experiment.html` – lekce s výkladem nových pandas řádků, skutečnými výsledky a výhradami.
- `code/data/graf_sp500_zasahy.csv` – výstup se sloupci SPY, sazba, sazba_vcera, vysledek, zmena_sazby, den_rozhodnuti, velka_zmena.

## Ověřená čísla (29. 11. 2026)
90 jedinečných datumů 2016–2026, z toho 82 v našich datech (po opravě parseru 30. 11. 2026: tři odkazy nebyly rozhodnutí o sazbě – 31. 3. 2020 repo facilita, 27. 8. 2020 a 22. 8. 2025 strategické prohlášení). Celkem 2493 použitelných dnů (82 jednání + 2411 ostatních). Průměrný výnos −0,02 % vs +0,06 %; medián −0,02 % vs +0,08 %; prům. absolutní výnos 0,84 % vs 0,74 %; podíl záporných 53,7 % vs 44,3 %; prům. absolutní změna sazby 4,70 vs 4,02 bazického bodu. Sedm dnů s velkou změnou sazby zůstalo stejných. Sedm jednání mělo |Δ sazby| ≥ 0,10 p.b.; všech sedm mělo zápornou změnu, pět kladný výnos SPY; průměr +0,207 %. Výjimka 23. 3. 2020 (−2,56 %) je pandemický pokles, ne čistý zásah.

## Důležité výhrady (do výuky i do dalších kroků)
- Datum jednání je dopředu známé → jen proxy překvapení, ne překvapení.
- Používáme závěr burzy po prohlášení v 14:00 → reakce, ne predikce; nelze z toho obchodovat.
- Desetiletý výnos je tržní odezva, nikoliv přímé rozhodnutí Fedu (ten řídí krátkodobou sazbu).
- Sedm případů je málo; žádný test významnosti, žádné pravidlo, žádné investiční doporučení.

## Opravy průběhem
- První tisk v `main()` násobil i počet dnů 100 → opraveno, násobení jen u procentních sloupců.
- `graf_sp500.csv` má nepojmenovaný první sloupec → čtení přes `index_col=0`, ne `index_col="Date"`.
- Test původně importoval `20_zasahy` (název začíná číslicí) → výpočet přesunut do `zasahy.py`.

## Důsledek pro ZPD
Úkol: spustit skript i test a vysvětlit na čtyřdenní tabulce, proč středa má výnos −0,98 % a proč čtvrtek nemá `velka_zmena`. Příští krok: rozlišit očekávané a nečekané rozhodnutí; sazba a SPY nestačí, bude třeba jiný druh dat.

Evidence: výpis skriptu, výsledky testů a ověřené primární zdroje 29. 11. 2026.

## Doplnění 30. 11. 2026 – nedorozumění s názvy dnů
Uživatel reagoval na úkol: „z dat nepoznám, co je středa a co je čtvrtek. A proč ne? Možná protože ve čtvrtek už zase velká změna nebyla." Jde o dvě věci: (1) názvy Pondělí/Úterý/Středa/Čtvrtek byly jen vymyšlené nálepky učební tabulky; reálný soubor má datumy a sloupec `den_rozhodnuti` z kalendáře FOMC, ne den v týdnu. (2) Uživatelův odhad sedí pro čtvrtek (Δ = 0,00), ale opomíjí, že `velka_zmena` je **součin dvou podmínek** – den jednání AND |Δ| ≥ 0,10. Čtvrtek by byl `Ne` i při změně 0,50. Středa je `Ne` proto, že jejích −0,05 (= 5 b.b.) je pod prahem. Příští krok: nechat uživatele změnit středeční Δ na −0,20 a předpovědět výsledek; ověřit, že rozumí oběma podmínkám zároveň.

## Porozumění uzavřeno 30. 11. 2026
Uživatel potvrdil, že `velka_zmena` znamená velkou změnu sazby **v ten den** (včera → dnes), a na doplňující otázku odpověděl: „směr by byl opačný (záporný)" pro kombinaci sazba ↓ a SPY ↑. Rozumí tedy: (a) příznak vyžaduje obě podmínky, (b) `abs()` skrývá znaménko a směr je v `zmena_sazby`, (c) pokles sazby + růst SPY odpovídá hypotéze záporné hrany v grafu. Další krok nechat stranou a vrátit se k rozlišení očekávaného a nečekaného rozhodnutí.
