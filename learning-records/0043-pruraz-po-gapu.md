# Má po kladném gapu smysl čekat na průraz?

[Video Humbled Trader](https://www.youtube.com/watch?v=UgWQtQ3MEVE) a [doprovodný popis](https://www.humbledtrader.com/blog/ai-trading-bot-claude-ibkr/) popisují intradenní strategii Trend Join Long. Zde měříme, zda vstup po potvrzeném průrazu vyšel lépe než vstup ve stejný čas na jiném způsobilém dni téže akcie.

## Předběžná kontrola na denních datech

Na denních cenách Yahoo Finance upravených o splity a dividendy vybíráme seance, které otevřely nejméně 3 % nad předchozím závěrem a jejichž předchozí závěr byl nad tehdejším 200denním průměrem. Tabulka uvádí průměrný pohyb od otevření do zavření před náklady a počet vybraných seancí. Měří účinek samotného cenového filtru bez intradenního průrazu a objemu.

| Akcie | 2012–2022 | 2023 až 30. 11. 2026 |
| --- | ---: | ---: |
| AMD | +0,35 % (75) | +0,36 % (48) |
| MU | −0,11 % (43) | +0,32 % (75) |
| NVDA | +0,31 % (45) | −0,32 % (26) |

Průměr u MU a NVDA mezi obdobími změnil znaménko. U AMD byl kladný v obou obdobích, ale ve starším období byl medián −0,20 %.

## První test na pětiminutových datech

- Pětiminutová data Yahoo Finance pokrývají 6. 10. až 1. 12. 2026, včetně předobchodní fáze. Prvních 14 úplných seancí se použilo k výpočtu referenčního objemu. Test zahrnuje AMD, MU a NVDA z ukázky autorky a pevný doplňkový koš 15 polovodičových titulů uvedených ve skriptu.
- Kandidát otevírá nejméně 3 % nad předchozím závěrem a předchozí závěr leží nad 200denním průměrem. Průraz nastává, když pětiminutová svíčka zavře nad včerejším maximem, předobchodním maximem i maximem předchozích svíček dne. Objem od otevření musí dosáhnout alespoň dvojnásobku průměru ve stejnou minutu za předchozích 14 úplných seancí.
- Vstup na otevření další svíčky mezi 10:05 a 15:30 newyorského času. Kontrola používá stejnou akcii a čas na jiném kandidátním dni, kdy do dané minuty nevznikl signál. Pro zjištění přínosu samotného cenového průrazu navíc hledáme kontroly, které ve stejný čas splnily objemový filtr.
- Výstup v obou případech na otevření svíčky v 15:55. Modelovaný náklad je 0,1 % na každé straně. Stejný výstup srovnává vstupy bez vlivu odlišných stopů a částečných prodejů z původní strategie. Zkrácené nebo neúplné seance jsou vynechány.

Z 18 titulů prošlo podmínkou gapu a trendu šest kombinací akcie a dne. Jediný kompletní signál byl na AMD. Při vstupu v 11:00 dosáhl 9. 11. výnosu **+1,12 %**, kontrolní vstup 11. 11. dosáhl **−0,70 %**, rozdíl byl **+1,82 procentního bodu**. Kontrola nesplnila podmínku zvýšeného objemu. Z jediného páru nelze posoudit opakovatelnost a bez kontroly se stejnou podmínkou objemu nelze oddělit jeho vliv od vlivu průrazu.

Výpočet z uložených dat spustí `python code/pruraz_po_gapu.py`. Příkaz `python code/pruraz_po_gapu.py --stahni-do 2026-12-02` ukládá denní a pětiminutová data do `code/data/`, dokud je poskytovatel pro požadované období ještě nabízí. [Omezení historie v dokumentaci yfinance](https://ranaroussi.github.io/yfinance/reference/api/yfinance.download.html).

## Delší historie AMD, MU a NVDA

Z [minutového archivu Syncster](https://huggingface.co/datasets/syncster-data/historical-market-data) jsme získali ceny od 4. 1. 2016 do 23. 10. 2026. Minutové obchody jsme seskupili do pětiminutových svíček v newyorském čase. Včerejší závěr, maximum a SMA se počítají z běžné seance téhož zdroje, aby všechny cenové podmínky používaly stejnou cenovou stupnici. Prvních 200 seancí slouží k zahřátí SMA. Časy, filtry, výstup i modelované náklady zůstaly stejné.

| Období | Kandidáti | Signály s objemovou kontrolou | Průraz | Bez průrazu při zvýšeném objemu | Průměrný rozdíl | Medián rozdílu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Celá historie po zahřátí | 270 | 37 | +0,06 % | −0,50 % | +0,55 p. b. | +0,52 p. b. |
| Do konce roku 2022 | 128 | 24 | +0,15 % | −0,69 % | +0,85 p. b. | +0,49 p. b. |
| 2023 až 23. 10. 2026 | 142 | 13 | −0,12 % | −0,44 % | +0,32 p. b. | +0,08 p. b. |

Průraz překonal průměr kontrol v 20 z 37 případů. Průměrný rozdíl po titulech činil +0,51 p. b. u AMD (17 signálů), −0,08 p. b. u MU (12) a +1,60 p. b. u NVDA (8). Při srovnání se všemi kandidátními dny bez signálu bez ohledu na objem byl průměrný rozdíl +0,16 p. b. a medián −0,10 p. b.

Porovnání používá stejnou akcii a čas, kontroly se vybírají uvnitř každého období a jejich průměr tvoří jeden srovnávací výnos pro každý signál. Stejný kontrolní den se může použít opakovaně a objemový filtr zaručuje jen společný minimální práh, nikoli stejný přesný objem nebo velikost gapu. Jde o výnosy na signál, bez simulace souběžných pozic. V samostatném okně po vydání videa archiv obsahuje dva signály a žádný pár při zvýšeném objemu.

Pro zopakování nainstalujte `pyarrow` do virtuálního prostředí a uložte soubory [AMD](https://huggingface.co/datasets/syncster-data/historical-market-data/resolve/main/data/stocks/1m/A/AMD.parquet), [MU](https://huggingface.co/datasets/syncster-data/historical-market-data/resolve/main/data/stocks/1m/M/MU.parquet) a [NVDA](https://huggingface.co/datasets/syncster-data/historical-market-data/resolve/main/data/stocks/1m/N/NVDA.parquet) do `code/data/` jako `pruraz_syncster_AMD.parquet`, `pruraz_syncster_MU.parquet` a `pruraz_syncster_NVDA.parquet`. Poté spusťte `python code/pruraz_po_gapu.py --syncster`.
