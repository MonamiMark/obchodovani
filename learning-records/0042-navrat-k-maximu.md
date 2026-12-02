# Nákup v propadu a prodej při novém 52týdenním maximu

[Video Anjany](https://www.youtube.com/watch?v=GVHxa11wUxY) z 31. 10. 2026 popisuje přibližně dvouměsíční pokus s 500 USD. Autorka zveřejnila stav 533,60 USD k 16. 10. (+6,7 %). Agent vybíral nejvíc propadlé akcie ze seznamu 33 titulů, držel až pět pozic a prodával při novém maximu. Pravidla a výsledky na obrazovce popisuje také [souhrn videa](https://homus.dev/talks/i-built-an-ai-agent-that-trades-stocks-and-made-me-money). Autorka upozornila, že její starší backtest vybíral z technologií, kterým se už předtím dařilo.

## Co přesně jsme testovali

- Pevný koš devíti amerických sektorových ETF s dlouhou společnou historií (XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY). Použili jsme denní ceny Yahoo Finance upravené o dividendy a splity. Srovnání tvoří stejně vážený nákup a držení stejného koše bez rebalancování a nákup a držení SPY.
- Nakupujeme od nejhlubšího poklesu mezi 7,5 % a 70 % od nejvyšší denní ceny za posledních 252 seancí. Každá nová pozice dostane až pětinu aktuální hodnoty účtu a využije jen dostupnou hotovost. Prodáváme, když zavírací cena překoná nejvyšší denní cenu za předchozích 252 seancí. Prodeje i nové nákupy provádíme při následujícím otevření, případně na stejném otevření v pořadí prodej–nákup.
- Každé období začíná s hotovostí. Model zahrnuje 0,1 % za každý nákup i prodej včetně výstupního nákladu na konci období. Hotovost nenese úrok. Vedle základní varianty testujeme pojistku, která při závěrečném propadu účtu o 25 % zastaví další pokyny, ponechá otevřené pozice a v daném období se znovu nezapne.
- Úplný původní seznam a tehdy dostupné historické odhady forward P/E jsme nedohledali. Cenový test vynechává výkazy, ocenění, kontrolu stáří maxima, obchodovatelnost u brokera a průběžné zmenšování přerostlých pozic. Ověřuje tedy cenové pravidlo na náhradním koši, jehož diverzifikace může tlumit propady jednotlivých akcií.

## Výsledky po nákladech

| Období | Strategie | Držet koš | Držet SPY | Max. propad strategie / koše / SPY | Nákupy / prodeje |
| --- | ---: | ---: | ---: | --- | --- |
| 2012–2022 | +174,36 % | +255,71 % | +267,67 % | −35,46 % / −34,83 % / −33,72 % | 72 / 67 |
| 2023 až 30. 11. 2026 | +84,86 % | +69,67 % | +99,51 % | −12,89 % / −16,39 % / −18,76 % | 35 / 30 |
| 2.–30. 11. 2026, po vydání videa | −2,38 % | −2,38 % | −3,69 % | −7,24 % / −7,16 % / −10,04 % | 5 / 0 |

Strategie zaostala za SPY v obou víceletých obdobích i po vypuštění nákladů (+182,41 % a +87,46 %). Proti pasivnímu držení stejných sektorů přineslo načasování lepší výnos i menší propad v novějším období. Ve starším období vyšlo hůř v obou ukazatelích. Měsíc po zveřejnění obsahoval pět nákupů a žádný prodej, takže zatím neposkytuje údaje o dokončených obchodech.

Pojistka zastavila další pokyny pouze ve starším období. Otevřené pozice zůstaly v portfoliu a tato varianta nakonec vydělala +198,86 %. Hranice 25 % je spouštěč zastavení obchodů, zatímco tržní hodnota držených pozic se dál mění.

Výpočet lze zopakovat příkazem `python code/navrat_k_maximu.py --stahni`. Stažené ceny se uloží do `code/data/navrat_k_maximu.csv`. Další spuštění se obejde bez připojení.
