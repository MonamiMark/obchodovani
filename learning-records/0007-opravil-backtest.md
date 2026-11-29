# Uživatel sám opravil tři chyby backtestu a rozdělil data

Uživatel samostatně doplnil posun signálu (`shift(1)`), náklad při změně pozice a rozdělení na ladicí a nevidenou polovinu. Zbývající chyby: náklad zadal jako 0,1 místo 0,001 (opraveno po upozornění) a při dělení dat nechal pandas zarovnat řadu s `NaN`, takže roční výnos počítal ze špatné délky; srovnával také s benchmarkem z celého období místo téže poloviny. Rozumí logice backtestu a umí ji psát; slabé místo je zarovnání pandas řad podle indexu.

Po opravě uživatel reprodukoval správné výsledky (SMA 20: 13,3 % v ladění, 0,1 % v nevidené části) a tím prokázal, že umí poctivý backtest s posunem signálu, náklady a out-of-sample testem. Nová laťka: lze přejít k vlastním strategiím a k započtení daní a skluzu.

Evidence: uživatelem napsaný `04_chybny_backtest.py` s funkcí `backtest(n, half)` a výsledkem SMA 20.
