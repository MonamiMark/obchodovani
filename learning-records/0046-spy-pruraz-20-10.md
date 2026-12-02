# Průraz 20denního maxima a 10denního minima na SPY

## Protokol před výpočtem

**Hypotéza.** Držení SPY po cenovém průrazu a vystoupení po oslabení může v hodnoceném období překonat nepřetržité držení SPY po stejných nákladech. V přehledu už jsou intradenní průraz po gapu, průraz trendové čáry i návrat k 52týdennímu maximu. Tento pokus nastavuje jiný vstup i výstup a obě délky předem fixuje. Vychází z projektu, bez připsání konkrétnímu videu.

- Skutečný ETF SPY (`TWELVEDATA:ARCX:SPY`), denní data od 3. 1. 2023 do 30. 11. 2026, s historií před začátkem pro výpočet prahů. Pozice je plně dlouhá podle možností celých kusů, nebo v hotovosti bez úroku. Počáteční kapitál 10 000 USD a provize za každou stranu 0,10 %. Použijeme stejný nástroj TradingKit, přesný instrument a verzi dat pro strategii i benchmark.
- Nákupní signál nastane při závěru nad nejvyšší denní cenou z předchozích 20 obchodních dní. Prodejní signál nastane při závěru pod nejnižší denní cenou z předchozích 10 obchodních dní. Den signálu je z výpočtu prahů vynechaný. Délky neoptimalizujeme.
- Pokyn se provede až na závěru seance následující po potvrzení. TradingKit u tohoto typu instrumentu standardně provádí příkazy na závěru. Pine proto pracuje s včerejším závěrem a s prahy sestavenými ze seancí před ním.
- Kontrola nakoupí SPY na závěru první hodnocené seance a drží jej do konce. Obě varianty porovnáme podle změny celkového stavu účtu, který zahrnuje běžící pozici. Závěrečný prodej není součástí tohoto protokolu. Zaznamenáme i největší propad, počet obchodů a případné odchylky nebo mezery v datech.
- Hodnocené historické období už bylo použito v jiných testech projektu. Tento běh je průzkumný, bez inkubace na nově příchozích datech.

[Pine strategie](../desk/pine/spy-pruraz-20-10.pine) · [Pine benchmarku](../desk/pine/spy-kup-a-drz.pine)

## Výsledky z TradingKitu

Výpočet dokončen 2. 12. 2026. Obě varianty použily verzi dat `td-101979-eafd8bb52eeb533e`, 981 hodnocených denních svíček a 300 před začátkem období. TradingKit označil 39 z 1 281 načtených svíček jako sestavených z částečných dat. Ceny nedoplňoval. Model u tohoto instrumentu nezahrnoval dividendy ani skluz.

| Varianta | Konečný stav z 10 000 USD | Celkový výnos | Max. propad |
| --- | ---: | ---: | ---: |
| Průraz 20/10 | 13 057,27 USD | +30,57 % | −8,46 % |
| Kup a drž SPY | 19 122,86 USD | +91,23 % | −18,85 % |

Průraz zaostal o 60,66 procentního bodu. Uzavřel 19 obchodů, z toho 9 ziskových, a skončil v hotovosti. Zaplacená modelová provize byla 447,39 USD. Benchmark koupil při prvním závěru 26 kusů po 380,82 USD a měl je otevřené i na konci. Celkový výnos obou variant vychází z konečného stavu účtu.

## Audit a reprodukce

Nezávislý oponent ověřil shodu obou reportů v datové verzi, období, provizi, celých kusech a exekuci na závěru. V účinném Pine potvrdil použití signálu z předešlého závěru a starších prahů. První obchod byl nákup 24. 1. 2023 za 400,16 USD a prodej 22. 2. 2023 za 398,58 USD, což odpovídalo kontrolním datům vstupu a výstupu spočteným před během. Odkazy výše vedou na účinný zdroj načtený z reportů. ID obou dokončených úloh a reportů jsou v místním souboru `code/data/tradingkit-spy-20-10-jobs.json`.

Pracující role byly koordinátor, analytik a nezávislý oponent. Výpočty provedl TradingKit. V tomto průzkumném období mělo průrazové pravidlo menší propad, ale stanovené kritérium vyššího čistého výnosu nesplnilo.
