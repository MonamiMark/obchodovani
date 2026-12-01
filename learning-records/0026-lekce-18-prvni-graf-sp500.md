# Lekce 18: první graf příčin na S&P 500

Status: active (navazuje na LR-0025)

Uživatel delegoval výběr indexu: „Nějaký index vyber, já žádné neznám." Vybral jsem **S&P 500** výhradně z pedagogického důvodu: dlouhá denní historie a často vydávané vstupy (úroková sazba denně, inflace měsíčně), na rozdíl od tří ročních bodů adopce AI (LR-0023). Výslovně uvedeno, že nejde o doporučení k nákupu.

Vytvořena `lessons/0018-prvni-graf-sp500.html` a znovupoužitelný komponent `assets/graf.css` (uzly, šipky, zvýraznění výstupu; funguje v light/dark i tisku). Graf má tři vstupy a jeden výstup:

- inflace (CPI) → sazba (+, hypotéza)
- sazba (10letý výnos státní půjčky) → S&P 500 (−, hypotéza)
- zisky firem (zisk na akcii) → S&P 500 (+, hypotéza)

Každý uzel má měřítko, zdroj, datum zveřejnění a směr. Ověřené zdroje přidány do RESOURCES.md: S&P Dow Jones Indices metodika, BLS harmonogram CPI (říjen 2026 zveřejněn 10. 11. 2026), americké ministerstvo financí (denní výnosy, sloupec 10 Yr). Místo hodnoty indexu se v datech použije cena SPY z `code/data/SPY.csv`.

Prvním konkrétním výsledkem grafu není výnos, ale přehled o frekvenci dat (denně / měsíčně / čtvrtletně). Hrany zůstávají hypotézy a podléhají kontrole z lekcí 13 a 14.

Důsledek pro ZPD: úkol je vybavení si z paměti (měřítko a datum u inflace bez koukání) a rozhodnutí, zda v dalším kroku stáhnout první dvě řady vedle sebe. Kvíz (3 otázky) a odkazy ověřeny.

Evidence: ověřené primární zdroje a uživatelova zpráva 29. 11. 2026.
