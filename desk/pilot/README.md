# Ověření propojení na AAPL

Pilot používá již známé křížení denních jednoduchých průměrů 20/50. Slouží k ověření, že TradingKit skutečně provede backtest a že výpis obchodů odpovídá očekávanému načasování. Protokol vychází z [dřívějšího backtestu](../../learning-records/0039-ray-fu-sma-20-50.md).

- Skutečná akcie `TWELVEDATA:XNGS:AAPL`, denní interval, 3. 1. 2023 až 30. 11. 2026.
- Signál na závěru, tržní plnění na dalším otevření, pozice v akcii nebo hotovosti. Počáteční kapitál 10 000 USD a modelová provize 0,10 % z každé strany. Kontrola je pasivní držení stejného instrumentu.
- Před porovnáním výnosů zkontrolujeme skutečně použitý Pine, data, zaokrouhlení velikosti pozice a zacházení s otevřenou pozicí na konci okna. Katalog TradingKitu uvádí úpravu cen o splity. Dřívější ceny zahrnovaly i dividendy.

[Pine strategie](aapl-sma-20-50.pine)

## Výsledek v TradingKitu

Výpočet dokončen 2. 12. 2026. Obě varianty v tabulce používají stejnou verzi dat `td-101974-879fdcc3b0f44234`, 981 hodnocených denních svíček a 300 svíček pro výpočet před začátkem. TradingKit označil 55 z 1 281 načtených svíček jako sestavených z částečných dat. Ceny nedoplňoval.

| Varianta | Konečný stav z 10 000 USD | Celkový výnos | Max. propad |
| --- | ---: | ---: | ---: |
| Průměry 20/50 | 15 562,45 USD | +55,62 % | −24,89 % |
| Koupit a držet Apple od prvního závěru | 27 949,66 USD | +179,50 % | −33,14 % |

Celkový výnos vychází z konečného stavu účtu včetně otevřených pozic. Strategie měla 11 uzavřených obchodů a jeden otevřený. Benchmark koupil 79 akcií za 125,05 USD a držel je do konce. Obě varianty měly modelovou provizi 0,10 % za uskutečněný nákup nebo prodej, nulový skluz, celé akcie a ocenění otevřené pozice na konci okna. [Pine pro držení Apple](aapl-kup-a-drz.pine)

**Odchylka od původního protokolu.** Účinný zdroj a profil na reportu mají `process_orders_on_close=true` a `pyramiding=1`. Zadaný zdroj přitom obsahoval `false` a `0`. První nákup a prodej ve výpisu patří k závěrům 3. 2. a 16. 8. 2023. U původního testu šlo o následující otevření 6. 2. a 17. 8. 2023. Provedené srovnání je tedy variantou s plněním na závěru. Původní běh s plněním při dalším otevření, úpravou o dividendy a konečným prodejem zůstává samostatný. Pracující role byly koordinátor, rešeršér a nezávislý oponent. Historické výpočty a výpisy obchodů dodal TradingKit přes MCP.

[Předpoklady exekuce TradingKitu](https://kb.tradingkit.com/backtests/execution-assumptions/)
