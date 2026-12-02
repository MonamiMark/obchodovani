# ThinkTrade a průraz otevíracího rozpětí SPY

## Zdroj a protokol před výpočtem

Část od 3:49 představuje průraz otevíracího rozpětí a od 4:20 srovnává filtry. Autorův zveřejněný příklad má otevírací rozpětí 15 minut, pětiminutové potvrzení, předchozí závěr uvnitř rozpětí, nejvýš jeden obchod na den a titul, stop na druhém okraji a cíl ve vzdálenosti dvojnásobku rizika. V projektu jsou denní průraz 20/10 i intradenní průraz s podmínkou kladného gapu. Samostatný průraz prvních 15 minut bez podmínky gapu jsme dosud neevidovali. [Video od 3:49](https://www.youtube.com/watch?v=87q_P6iq9mk&t=229s) · [Pravidla autora](https://github.com/aabrole/claude-trading-desk/blob/main/plugins/trading-desk/template/orb/strategy.py) · [Výchozí parametry](https://github.com/aabrole/claude-trading-desk/blob/main/plugins/trading-desk/template/orb/run_backtest.py)

- Zvolená varianta sleduje skutečný ETF `TWELVEDATA:ARCX:SPY` v TradingKitu na pětiminutových svíčkách od 6. 7. do 30. 10. 2026. Okno má stálý posun vůči UTC a obsahuje celé řádné obchodní seance. Vyžadujeme všechny tři otevírací svíčky mezi 9:30 a 9:45 newyorského času.
- Vstupuje pouze při průrazu nahoru. Průraz dolů se ignoruje a den může být později způsobilý pro nákup. Předchozí závěr je uvnitř rozpětí včetně hranic a potvrzující závěr striktně nad ním. Poslední způsobilá potvrzující svíčka začíná v 11:45. Nákup se provede až na závěru další pětiminutové svíčky. Stop je na spodní hranici rozpětí a cíl ve vzdálenosti dvou rizik vypočtený z potvrzujícího závěru. Při posunutém nákupu se skutečný poměr zisku a rizika může lišit. Otevřený obchod se uzavře nejpozději při konci seance.
- Pro základní pokus jsem vynechal Jev, filtr šířky rozpětí podle průměrného cenového rozpětí (ATR) a krátké pozice. Velikost je podle možností celých kusů 100 % dostupného kapitálu. Autorův kód stanoví velikost podle 0,5 % kapitálu v riziku a výchozí vstup počítá už v ceně závěru potvrzující svíčky. Jde o předem určenou adaptaci deterministické větve.
- Obě varianty mají stejná data, 10 000 USD a provizi 0,10 % za uskutečněný nákup či prodej. Kontrola nakoupí SPY na prvním hodnoceném závěru a drží jej do konce. Hlavní měřítko je celkový výnos z konečného stavu účtu včetně otevřených pozic. Doplníme počet obchodů, největší propad, model exekuce a omezení dat.

[Pine strategie](../desk/pine/spy-orb-15m.pine) · [Pine benchmarku](../desk/pine/spy-orb-kup-a-drz.pine)

## Výsledky z TradingKitu

Výpočet dokončen 2. 12. 2026. Obě varianty použily verzi dat `td-101981-1c4d6e3d3673006e`, 6 552 pětiminutových svíček v 84 seancích a 300 svíček před začátkem okna. TradingKit nehlásil mezery ani upozornění na kvalitu dat. Model plnil v celých kusech a s nulovým skluzem. Nezapočítal dividendy.

| Varianta | Konečný stav z 10 000 USD | Výnos po provizi | Největší propad |
| --- | ---: | ---: | ---: |
| Průraz otevíracího rozpětí | 8 994,14 USD | −10,06 % | −10,25 % |
| Kup a drž SPY | 10 075,41 USD | +0,75 % | −3,84 % |

Průraz zaostal o 10,81 procentního bodu. Měl 49 uzavřených obchodů, 10 ziskových, a skončil v hotovosti. Provize činily 888,13 USD. Zisk a ztráta ze stejných provedených obchodů činily před provizemi dohromady −117,73 USD. Tento údaj ponechává historické počty kusů a obchody z původního běhu. Benchmark koupil při prvním hodnoceném závěru 13 kusů za 749,16 USD a držel je do konce.

## Audit a reprodukce

Nezávislý oponent ověřil shodu dat a podmínek obou běhů i účinný zdroj načtený z reportů. První den mělo otevírací rozpětí horní hranici 749,48 USD. Závěr v 10:20 newyorského času byl uvnitř na 749,18 USD. Další závěr v 10:25 potvrdil průraz na 749,65 USD a plnění přišlo v 10:30 za 749,94 USD. Výstup ve stejný den v 16:00 potvrdila evidence plnění. Ve všech 49 obchodech byl nejvýš jeden obchod za seanci, žádný se nedržel přes noc a žádný nezačal a neskončil ve stejné svíčce.

Pracující role byly koordinátor, rešeršér, analytik a nezávislý oponent. Historické výpočty provedl TradingKit. Odkazy výše vedou na účinné zdroje z reportů. Identifikátory úloh a reportů jsou v místním souboru `code/data/tradingkit-spy-orb-jobs.json`.

Testovaná varianta na tomto krátkém úseku zaostala za držením SPY. Pro ověření deklarovaného přínosu Jev by bylo třeba porovnat stejný soubor signálů s filtrem a bez něj.
