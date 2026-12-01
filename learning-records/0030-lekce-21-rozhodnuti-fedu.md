# Lekce 21: skutečné rozhodnutí Fedu a proxy překvapení

Status: active (navazuje na LR-0029 a na uzavřené porozumění z 30. 11. 2026)

Uživatel odpověděl „ano" na pokračování směrem „odlišit očekávané a nečekané rozhodnutí". Před implementací jsem si ujasnil, že data o očekávání trhu před jednáním (např. futures) nejsou zdarma dostupná; použil jsem tedy dvě vrstvy: skutečné rozhodnutí Fedu a tržní odezvu na dvouleté sazbě.

## Oprava dat z lekce 20
Parser v `code/zasahy.py` dříve bral každý odkaz `monetaryYYYYMMDDa.htm`. Tři z nich nebyly rozhodnutí o sazbě: 31. 3. 2020 (temporary FIMA Repo Facility – „Press Release"), 27. 8. 2020 a 22. 8. 2025 (Statement on Longer-Run Goals). Nyní vybírá jen odkazy s textem přesně „Statement" (historické stránky) nebo „HTML" (kalendář). Počty se změnily 93 → 90 datumů a 85 → 82 jednání v našich datech; aktualizována `lessons/0020-prirozeny-experiment.html` a LR-0029. Sedm dnů s velkou změnou desetileté sazby zůstalo stejných.

## Co vzniklo
- `code/rozhodnuti.py` – stažení DFEDTARU a DGS2 z FRED přes `requests` + `StringIO`, zarovnání `ffill`, `zmena_cil_bp` s `shift(-1)`, `zmena_2y_bp`, `skupina` (zvýšení / snížení / beze změny, práh 25 b.b.), `prekvapeni_2y` (práh 10 b.b.), `shrnuti(v, sloupec)`.
- `code/21_rozhodnuti.py` – číslovaný spouštěč.
- `code/test_21_rozhodnuti.py` – dva testy na čtyřdenní tabulce (posun změny cíle, skupiny a průměry). Red → green ověřeno; opraven název sloupce na `prum_abs_2y_bp`.
- `lessons/0021-rozhodnuti-fedu.html`, `code/data/graf_sp500_rozhodnuti.csv`.
- Doplněny `code/README.md` a `RESOURCES.md` (DFEDTARU, DGS2).

## Klíčová zjištění z dat (30. 11. 2026)
Z 82 jednání: beze změny 53 (prům. +0,06 %, abs. 0,72 %), zvýšení 19 (+0,06 %, abs. 1,13 %), snížení 10 (−0,55 %, abs. 0,92 %). Zvýšení a ponechání mají stejný průměrný výnos, ale zvýšení mají větší absolutní pohyb – naznačuje to, že většina zvýšení byla očekávaná. Snížení spadají do krizí, takže záporný průměr nelze připsat samotnému rozhodnutí. Podle |Δ2Y| ≥ 10 b.b.: 15 dní s prům. abs. výnosem 1,43 % proti 0,71 % u 67 zbylých dní; směr se opět neukázal.

## Důležité výhrady
- FRED zaznamenává změnu cíle dnem účinnosti (den po oznámení) → `shift(-1)` je oprava data, ne predikce; v backtestu před 14:00 by šlo o leak.
- Δ dvouletého výnosu je sama tržní reakce, ne nezávislý údaj o očekávání; práh 10 b.b. je naše volba.
- 15 „překvapených" dnů, žádný test významnosti, žádné pravidlo.

## Důsledek pro ZPD
Úkol: spustit skript i test a vysvětlit na čtyřdenní tabulce, proč středa má `zmena_cil_bp = 25`, když cíl Fedu je ve středu stále 4,00. Příští krok: zhodnotit, zda grafu pomůže další uzel, když umíme měřit jen velikost reakce, ne směr.

Evidence: výpis skriptu, výsledky testů a ověřené primární zdroje 30. 11. 2026.

## Doplnění – dotaz k průměrům (30. 11. 2026)
Uživatel se ptal, co je ``průměrný výnos`` versus ``průměrný absolutní výnos``, s vlastní hypotézou: „průměrný nepočítá v absolutních hodnotách, ale s reálnými procenty". Hypotéza je správná. První počítá se znaménkem (+/−), takže se kladné a záporné dny vzájemně ruší; druhý pomocí ``abs()`` zahodí znaménko a měří jen velikost pohybu. Uživatele vlastní slovo „reálná procenta" je třeba mírně korigovat: nejde o reálná versus nominální procenta, ale o procenta **se znaménkem** oproti **bez znaménka**. Vysvětleno na čtyřdenní tabulce (+1, −1, +3, −3 → průměr 0 %, průměr absolutní 2 %). Navazuje na dřívější pochopení ``abs()`` u `velka_zmena` v LR-0029. Na kontrolní otázku (tři dny po −2 %) uživatel odpověděl „průměrný výnos −2, průměrný absolutní 2" – obě správně, porozumění uzavřeno.
