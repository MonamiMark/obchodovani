# Slovník: backtest a obchodování

Pojmy z lekcí 1–7, které uživatel správně použil při opravě vlastního backtestu. Širší nezávazný přehled je v [reference/slovnik-backtestu.html](reference/slovnik-backtestu.html).

## Strategie a pozice

**Signál**:
Rozhodnutí vypočtené z dat daného dne: 1 = chci být v trhu, 0 = chci být v hotovosti. Je to stav, ne jednorázový povel.
_Avoid_: příkaz, obchod

**Pozice**:
To, co skutečně držím daný den; signál posunutý o jeden den.
_Avoid_: signál (nepřesně)

**Obchod**:
Jeden nákup nebo jeden prodej; změna pozice o jednotku.

## Náklady

**Transakční náklad**:
Cena za provedení obchodu (provize, spread, skluz); v backtestu 0,1 % z hodnoty obchodu při každé změně pozice. Platí se při změně pozice, ne za držení.
_Avoid_: poplatek (jen provize)

## Poctivost backtestu

**Vidění do budoucnosti**:
Použití informace, kterou jsem v době rozhodnutí neměl(a); opravuje se posunem signálu o den.
_Avoid_: look-ahead (jen v odborné literatuře)

**Overfitting**:
Přizpůsobení pravidel nebo parametrů minulým datům způsobem, který se nezobecní na nová data.

**Nevidená data (out-of-sample)**:
Část dat, kterou jsem při ladění parametrů nepoužil(a) a která slouží jen k závěrečnému zkoušení.

**Benchmark**:
Jednoduchá srovnávací varianta (kup a drž široký index), kterou musí strategie po nákladech porazit nebo nabídnout jiný přínos.
