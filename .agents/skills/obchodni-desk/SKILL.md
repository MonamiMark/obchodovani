---
name: obchodni-desk
description: Spusť tým projektových subagentů nad videem nebo obchodní hypotézou, proveď výzkum a backtest v TradingKitu nebo zkontroluj existující inkubaci.
---

# Obchodní desk

Hlavní agent je koordinátor. Řiď práci podle [provozní příručky](../../../desk/README.md) a použij role z `.codex/agents`. Během jedné fáze zadávej nezávislé úkoly paralelně. Když nástroj pro delegování vybírá agenta podle názvu, použij role uvedené v příručce. Pokud nástroj přijímá pouze instrukce, předej příslušnou definici role v zadání a ve výstupu uveď, které role skutečně pracovaly.

1. Urči typ práce. Pro nový zdroj pokračuj až k prvnímu testu, pokud to zadání a přístup dovolí. Pro stávající běh nejdřív načti známé ID a pokračuj od jeho stavu. Použij rešerši a přehled projektu, aby se stejný protokol nespouštěl znovu.
2. Ověř dostupné nástroje TradingKitu. Dokumentační server slouží pouze ke čtení příručky. Použij výpočetní server pro test, optimalizaci a další výzkum; při chybějícím přihlášení dokonči rešerši a připrav zdroj a parametry pro test a uveď překážku. Backtest označ za provedený až se skutečným reportem nebo výstupem výpočetního nástroje.
3. Před odesláním vyber pravidla, přesný trh, kontrolu, interval, období, náklady a kritérium vyhodnocení. Uchovej znění protokolu a pozdější změny zapisuj jako novou verzi. Výchozí zkouška je jedna základní simulace a srovnatelný benchmark. Rozšíření o parametry a trhy spusť jen v rozsahu zadání nebo potvrzeného plánu. Jakmile TradingKit přijme úlohu, drž se jejího ID.
4. Deleguj běh analytikovi a kontrolu protokolu oponentovi. Pro rozšířený pokus předej pevnou konfiguraci agentům pro optimalizaci a testy trhů. Oponent nakonec ověří účinný zdroj a výsledky. Po pozitivním výsledku může agent inkubace připravit pokračování na nových datech.
5. Ulož verzi strategie a reprodukci do `learning-records/` a hotový výsledek přidej do `learning-records/PREHLED-TESTU.md`. Doplň i zamítnuté varianty, náklady, přesný instrument, chybějící ověření a ID úloh. Identifikátory soukromých účtů a jejich neveřejné odkazy ponech mimo verzované soubory. Samotné napojení brokera a živé objednávky jsou mimo výzkumný postup.
