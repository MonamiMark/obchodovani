# Tori Trades: čekat po průrazu trendové čáry na retest?

[Video Tori Trades z 29. 10. 2026](https://www.youtube.com/watch?v=zai2jojP1hY) popisuje přístup *break and retest*: po průrazu trendové čáry počkat na návrat ceny k čáře a na potvrzení, že úroveň drží. Testujeme vlastní mechanickou variantu nákupů na čtyřech ETF (SPY, QQQ, GLD, XLE). Parametry níže jsou definice tohoto testu. Strategie z videa zahrnuje také analýzu více časových rámců, řízení rizika a vlastní výstupy.

- Denní data Yahoo Finance od roku 2005 do 30. 11. 2026, upravená o dividendy a splity. Trendovou čáru tvoří dva poslední potvrzené klesající vrcholy vzdálené alespoň pět seancí. Vrchol musí převýšit maxima dvou sousedních svíček na každé straně, takže je potvrzen až o dvě seance později. První vrchol je nejvýše 60 seancí starý.
- Signál vzniká při prvním zavření nad prodlouženou čárou. Přímý vstup nastává při dalším otevření. Varianta s retestem čeká nejvýše deset seancí, až se denní minimum přiblíží k čáře na čtvrtinu 14denního průměrného skutečného rozpětí (ATR) a závěr bude na čáře nebo nad ní. Při závěru pod čárou o více než toleranci se čekání ukončí. Po platném retestu se vstupuje při dalším otevření.
- Obě varianty mají stejný výstup na otevření 20 seancí po přímém vstupu a stejný náklad 0,1 % na každé straně. Pokud retest nevznikne, čekající varianta ponechá danou příležitost v hotovosti s nulovým výnosem. Příležitosti se mohou překrývat. Výsledky jsou průměry na příležitost, bez simulace kapitálu a souběžných pozic.

| Období | Průrazy | Retesty | Vstup hned | Čekání včetně hotovosti | Přínos čekání tam, kde retest nastal |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2005–2022 | 488 | 230 | +0,41 % | +0,17 % | +0,48 p. b. |
| 2023 až 30. 11. 2026 | 92 | 37 | +0,98 % | +0,15 % | +0,37 p. b. |

Na případech s retestem bylo čekání lepší ve 139 z 230 případů ve starším období a ve 23 z 37 v novějším. Tohle srovnání popisuje případy, kdy retest skutečně nastal. V rozhodnutí při průrazu ještě nevíme, zda takový návrat přijde. Se všemi příležitostmi vyšel přímý vstup lépe v souhrnu obou období. V novějším období bylo čekání lepší pouze na SPY (+1,09 % proti +0,47 % na příležitost). Po vydání videa nebyl do 30. 11. k dispozici žádný průraz s dokončeným výstupem.

Výpočet lze zopakovat příkazem `python code/retest_trendove_cary.py --stahni`. Stažené ceny lze znovu použít bez přepínače.

## Vydělal by přímý vstup po průrazu?

Nejprve srovnáváme výnos po jednotlivém průrazu s průměrem 20seančních výnosů po dnech bez signálu na stejném ETF, ve stejném kalendářním čtvrtletí a ve stejném stavu vůči 50dennímu klouzavému průměru. Oba vstupy probíhají na dalším otevření po rozhodném dni a mají stejné náklady. Kontrolní dny se mohou použít opakovaně.

| Období | Porovnání | Průraz | Kontrola | Rozdíl |
| --- | ---: | ---: | ---: | ---: |
| 2005–2022 | 487 | +0,42 % | +0,41 % | +0,01 p. b. |
| 2023 až 30. 11. 2026 | 92 | +0,98 % | +0,57 % | +0,41 p. b. |
| Celá historie | 582 | +0,54 % | +0,46 % | +0,08 p. b. |

Výstup musí spadat do vyhodnocovaného období. Při spojení období se tedy mohou přidat obchody z přelomu let 2022 a 2023. V novějším období přínos proti kontrole pocházel z GLD a XLE. Na SPY a QQQ byl rozdíl záporný.

V simulaci účtu dostane každé ETF čtvrtinu počátečního kapitálu a obchoduje za hotovost své části. Dokud je pozice otevřená, další nákup stejného ETF se přeskočí. Výstup je při otevření po 20 seancích, případně na závěru posledního dne simulace. Hotovost nenese úrok, základní náklad činí 0,1 % za každou stranu. Pasivní varianty drží bez rebalancování.

| Období | Průraz | Při dvojnásobných nákladech | Držet koš ETF | Začít s 40 % v koši a 60 % v hotovosti | Držet SPY |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2005–2022 | +60,82 % | +34,85 % | +399,66 % | +159,87 % | +344,92 % |
| 2023 až 30. 11. 2026 | +13,98 % | +9,66 % | +101,01 % | +40,40 % | +99,51 % |
| Celá historie | +86,24 % | +50,10 % | +957,30 % | +382,92 % | +793,96 % |

Účet za celou historii vydělal 2,88 % ročně, měl 425 vstupů a maximální propad 27,88 %. Přibližně 61 % účtu v průměru leželo v hotovosti. Pasivní varianta se 60 % počáteční hotovosti měla v celém období menší maximální propad (22,88 %) a vyšší výnos. Podíl hotovosti se u pasivního srovnání v čase mění. Výsledek dokládá historický nominální zisk při daných předpokladech a jen malý průměrný rozdíl proti srovnatelným dnům bez průrazu.

Simulaci účtu a kontroly spustí `python code/retest_trendove_cary.py --ziskovost`.
