# Mission: Graf příčin a následků pro ETF

## Why
Postavit mapu vlivů na jeden typ ETF a z ní odvodit měřitelná čísla s daty, ze kterých půjde dál vycházet. Uživatel nezná druhy ETF a chce pochopit, co který typ může ovlivnit; AI byl jen ilustrativní ukázka odvětví, ne vlastní cíl.

## Success looks like
- Umím jmenovat hlavní druhy ETF a u každého říct, co fond drží a co ho může ovlivnit.
- Umím nakreslit graf příčin a následků pro jeden typ ETF; u každého uzlu určím měřítko, zdroj, datum zveřejnění a směr.
- Umím odlišit hypotézu v grafu od prokázaného vztahu a ověřit ji na datech (ladicí / nevidená část, kontrola jednoho roku).
- Umím z grafu vybrat vstup s dostatečnou historií a rozhodnout, zda stojí za paper test.

## Constraints
- Základy (akcie, index, ETF, benchmark „kup a drž") už jsou zvládnuté – neopakovat je.
- Čeština; žádné nevysvětlené zkratky (UCITS, TER, ETC…); nové pandas řádky vždy na malých tabulkách.
- Nevracet se jako k objevu k věcem, které uživatel označil za jasné (např. časové razítko textu).
- Kapitál do cca 10 000 Kč; do té doby jen paper trading, reálně jen po výslovném rozhodnutí uživatele.
- Výuka, ne investiční poradenství. Fakty (data, poplatky, výsledky studií) ověřovat ve zdrojích.

## Out of scope
- Forex, deriváty s pákou, krypto.
- Výběr konkrétního titulu podle regionu, zájmu nebo osobní preference.
- Rychlý obchodní signál z jednotlivých titulků – tato cesta už byla uzavřena (LR-0019, LR-0021).
