# Obchodní desk v Codexu

Codex koordinuje šest specializovaných agentů. TradingKit obstarává tržní data, provádí běhy v Pine Scriptu a drží jejich reporty. Přehled v repozitáři uchovává srovnání s benchmarky i zamítnuté pokusy.

## Spuštění

V Codexu otevři tento projekt a napiš:

```text
Použij $obchodni-desk. Z tohoto videa vyber jednu měřitelnou strategii.
Ověř, že jsme ji ještě netestovali, a spusť základní backtest v TradingKitu proti kup a drž.
[odkaz na video]
```

Konfigurace přidává dva servery v rozsahu projektu. `tradingkit-docs` poskytuje veřejnou příručku a `tradingkit` vyžaduje autorizaci účtu. Po načtení projektové konfigurace dokonči přihlášení v prohlížeči přes `codex mcp login tradingkit` spuštěné z kořene projektu. Pak v Codexu ověř účet dotazem „Zobraz můj účet TradingKit“. Dostupnost výpočetních nástrojů a historie se řídí účtem. [Oficiální připojení](https://app.tradingkit.com/install) · [Katalog trhů](https://kb.tradingkit.com/backtests/markets-and-dates/)

## Tým

| Agent | Výstup |
| --- | --- |
| `desk_research` | Hypotéza, pravidla, odkazy a kontrola duplicit |
| `desk_backtest` | Pine v6, základní report a benchmark z TradingKitu |
| `desk_optimization` | Předem vymezená optimalizace a výsledky chronologické validace |
| `desk_markets` | Test pevného nastavení na dalších trzích a intervalech |
| `desk_audit` | Nezávislá kontrola dat, pravidel, obchodů a závěru |
| `desk_incubator` | Návrh inkubace nebo kontrola existujícího zmrazeného běhu |

Při základním pokusu koordinátor po rešerši nechá analytika a oponenta pracovat paralelně, pokud je jejich práce nezávislá. Po dokončení analytika nechá oponenta zkontrolovat také skutečný report. U rozšířeného pokusu analytik nejdřív ověří základní běh, poté se spustí zadaná optimalizace nebo matice. Matice testuje stejné nastavení napříč trhy. Optimalizace vybírá nastavení na dřívější části dat a vyhodnocuje je na pozdější. [Matice](https://kb.tradingkit.com/optimisation/asset-matrices/) · [Výzkumný postup TradingKitu](https://kb.tradingkit.com/getting-started/research-workflow/) · [Inkubace](https://kb.tradingkit.com/forward-testing/incubator/)

## Co zůstane po běhu

Každý pokus eviduje otázku, předem stanovený protokol, účinnou verzi Pine, skutečný trh a období, náklady, benchmark a výsledek auditu. Závěr patří do [přehledu otestovaných hypotéz](../learning-records/PREHLED-TESTU.md). Pokud chybí účet nebo nástroj, záznam popíše, do jaké fáze se pokus dostal. Výsledky inkubace a grafy se sledují v TradingKitu.

[První ověřený běh v TradingKitu](pilot/README.md) používá Apple a křížení průměrů 20/50. Obsahuje i rozdíl mezi zadanou a skutečně použitou exekucí.
