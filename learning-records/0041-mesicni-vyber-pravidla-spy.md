# Měsíční výběr obchodního pravidla s možností držet SPY

## Protokol před výpočtem

- Kandidáti tvoří uzavřený seznam deseti denních pravidel ze [záznamu lekce 29](0036-lekce-29-indikatory-a-vyber.md). Každé určuje, jestli při příštím otevření držet SPY, nebo hotovost bez úroku. Současně po celou dobu simulujeme i prosté držení SPY a každého kandidáta zvlášť.
- Denní ceny SPY v USD jsou upravené o dividendy a splity. Cenová historie před rokem 2017 slouží k výpočtu indikátorů. Od první seance roku 2017 do konce roku 2022 vybereme pravidlo s nejvyšším složeným výnosem po nákladech, jen pokud překonalo prosté držení SPY. Jinak počáteční volba je SPY.
- Od ledna 2023 do 30. 11. 2026 přehodnotíme výběr na závěru poslední seance každého měsíce. Skóre je relativní složený výnos pravidla vůči SPY za posledních 60 seancí. Aktivní pravidlo s kladným náskokem zůstává. Když náskok klesne na nulu nebo níž, vrátíme se do SPY do příští revize. Pokud držíme prosté SPY, vybereme nejlepšího kandidáta s kladným náskokem i po započtení případného nákladu na změnu pozice. Jinak držíme SPY dál.
- Rozhodnutí platí od následujícího otevření. Přes noc se počítá předchozí pozice a od otevření do závěru nová. Náklad 0,10 % při každém skutečném nákupu nebo prodeji představuje modelovanou provizi a skluz. Změna názvu pravidla se stejnou pozicí neobchoduje. Na konci se otevřená pozice oceňuje závěrečnou cenou. Všechny účty v hodnoceném období začínají se stejným kapitálem v hotovosti před prvním otevřením, případný nákup SPY má stejný náklad pro všechny.
- Výstup porovná celkový a anualizovaný výnos, největší propad, počet obchodů a měsíční rozhodnutí. Kontroly tvoří SPY a počáteční volba držená jako pevné pravidlo. Výsledky po jednotlivých letech slouží ke kontrole, zda celkový rozdíl táhne jedno období. Ceny od roku 2023 už byly v projektu použité, takže jde o průzkumný historický test.

Skript nejprve spočítá samostatné průběhy a z nich skóre, pak simuluje měsíční přepínání. Testy na umělých cenách ověřují první výběr, návrat do SPY, načasování exekuce a případ, kdy náklady na prodej převýší náskok kandidáta.

## Výsledky

V ladění od 3. 1. 2017 do 30. 12. 2022 vydělal SPY po nákladech **+88,50 %**. Nejlepší technické pravidlo bylo křížení průměrů 20/50 s **+57,55 %**. Žádné z deseti pravidel SPY nepřekonalo, takže počáteční volbou byl SPY a obě nepřepínající kontroly v tomto běhu splynuly.

| 3. 1. 2023 až 30. 11. 2026 | Celkový výnos | Roční výnos | Největší propad | Nákupy a prodeje |
| --- | ---: | ---: | ---: | ---: |
| Měsíční výběr | +39,70 % | +8,93 % | −16,66 % | 50 |
| Držet SPY / pevná počáteční volba | +99,71 % | +19,37 % | −18,76 % | 1 |

Měsíční výběr zaostal o 60,01 procentního bodu. Pravidlo se změnilo 25krát při 46 revizích s následnou seancí v hodnoceném období. Podle skutečné pozice bylo portfolio po otevření v SPY 74,1 % seancí. Náklad při změně pravidla vznikl pouze při změně pozice.

| Rok | Měsíční výběr | Držet SPY |
| --- | ---: | ---: |
| 2023 | +17,33 % | +25,41 % |
| 2024 | +18,54 % | +24,89 % |
| 2025 | +2,76 % | +17,72 % |
| 2026 do 30. 11. | −2,25 % | +8,32 % |

Při stejných nákupech a prodejích bez provize a skluzu by měsíční výběr získal +46,87 %. Když se s nulovým nákladem přepočte i samotné hodnocení pravidel, změní se výběr a výsledkem je +33,90 % proti +99,91 % u SPY. Pro orientaci nejlepší technické pravidlo z ladění by při pevném použití v hodnoceném období dosáhlo +42,89 %.

**Závěr.** V této verzi nedokázalo měsíční vyhodnocení náskoku vybrat pravidla, která by v dalším období umožnila porazit SPY. Přepínání zaostalo ve všech čtyřech zobrazených letech. Nulové náklady závěr nemění.

## Reprodukce

Z kořene repozitáře po aktivaci prostředí podle [návodu](../code/README.md):

```sh
python code/mesicni_vyber_spy.py --stahni
python code/mesicni_vyber_spy.py --naklad 0
python -m unittest discover -s code -p 'test_*.py'
```

[Spustitelný výpočet](../code/mesicni_vyber_spy.py) ukládá datovou sadu Yahoo Finance do `code/data/SPY_mesicni_vyber.csv` a při výchozím nákladu průběh měsíčních rozhodnutí do `code/data/SPY_mesicni_revize.csv`. Otisk SHA-256 použité cenové sady byl `c5f6a0a7817968726237f0e2d4a696b8ba21c2b678c95f8217b1f4c8e7ea4f57`. Kontrolní výpočet přes hotovost a počet kusů reprodukoval denní hodnoty portfolia a 50 obchodů. Ořezání dat na konec roku 2024 zachovalo průběh hodnot do tohoto data. Dne 1. 12. 2026 prošlo všech 53 testů.
