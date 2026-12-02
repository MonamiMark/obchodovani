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

## Sazba a půjčka (lekce 23)

**Sazba**:
Cena půjčky za rok, v procentech. Když stoupne, nová půjčka je dražší; stará se může změnit jen u pohyblivé sazby.
_Avoid_: „ty procenta jsou daná" (sazba se v čase mění; zamčená je jen smlouva s fixní sazbou)

**Fixní sazba**:
Sazba zamčená při podpisu smlouvy. Změna tržních sazeb se staré půjčky nedotkne.
_Avoid_: pohyblivá sazba

**Pohyblivá sazba**:
Sazba u existující půjčky, která se odvíjí od trhu a může se změnit.

**Výnos státní půjčky**:
Cena, za kterou si stát půjčuje; v našich datech desetiletá (DGS10). Slouží jako základní měřítko pro ostatní půjčky, není to úrok naší hypotéky.

## Zisky firem (lekce 24)

**Zisk firem**:
To, co firmám zbude po zaplacení nákladů. Řada CPROFIT sčítá zisky amerických firem před zdaněním; hodnota je v miliardách dolarů přepočtených na celý rok.
_Avoid_: „zisk S&P 500" – index obsahuje jen 500 vybraných firem, ne celou ekonomiku.

**Datum zveřejnění**:
Den, kdy číslo poprvé vyšlo. Není to totéž co datum přidělené řadě ve FREDu (začátek čtvrtletí).

**Revize**:
Pozdější oprava už jednou zveřejněného čísla. Historie stažená dnes už opravy obsahuje, takže pro backtest signálu není stejná jako tehdejší první verze.

**Přepočteno na rok (anualizováno)**:
Tempo, ne peníze za tři měsíce. Kdyby čtvrtletní zisk vydržel celý rok, firmy by vydělaly uvedenou částku. Pro porovnání směru (víc/méně) to nevadí.

**Mezikvartální růst zisku**:
Procentní změna zisku oproti předchozímu čtvrtletí: z 100 na 110 je +10 %. V pandas `zisk.pct_change() * 100`.

**Výnos před a po zveřejnění**:
„Před" je výnos SPY od minulého zveřejnění k dnešku (čtvrtletí, jehož zisk právě vyšel). Není to reakce na oznámení – číslo ještě nebylo známé –, ale pohyb ceny, do kterého se vliv zisků už promítl. „Po" je výnos od dneška k dalšímu zveřejnění; reakci na oznámení obsahuje, ale jako celé čtvrtletí, ne jako jeden den.

## Inflace a sazba (lekce 26)

**CPI**:
Index cen zboží a služeb, které kupuje běžná domácnost. Řada `CPIAUCSL` udává hodnotu za měsíc a má datum prvního dne měsíce – to ale není den vydání.
_Avoid_: „inflace" (CPI je index cen, inflace je jeho meziroční změna)

**Meziroční inflace**:
Procentní změna CPI oproti stejnému měsíci předchozího roku. V pandas `(cpi / cpi.shift(12) - 1) * 100`; prvních 12 měsíců je prázdných.
_Avoid_: „CPI" jako synonymum (index ≠ tempo změny)

**Bazický bod (bp)**:
Setina procentního bodu. Změna z 4,43 % na 4,27 % je −16 bp. V kódu `sazba.diff() * 100`.
_Avoid_: „procento" (0,16 procentního bodu = 16 bp, ne 0,16 bp)

**Cíl Fedu**:
Úrok, který stanoví centrální banka; v našich denních datech sloupec `cil`. Není totéž jako `sazba` (DGS10), která je tržním výnosem desetileté státní půjčky.

## Technické indikátory (lekce 29)

**SMA (klouzavý průměr)**:
Simple Moving Average – průměr posledních N zavíracích cen. SMA20 používá 20 dní. Používá jen minulá data.
_Avoid_: „průměr" bez uvedení okna

**RSI (Relative Strength Index)**:
Číslo 0–100, které porovnává průměrné zisky a ztráty za N dní. Nízké RSI (např. < 30) se často popisuje jako přeprodanost, vysoké (> 70) jako překoupenost; v lekci ho testujeme jako signál, ne jako pravdu.

**Bollingerova pásma**:
SMA20 ± 2 násobky směrodatné odchylky za 20 dní. Měří, jak daleko je cena od nedávného průměru; „nízko" znamená pod dolním pásmem.

**Signál indikátoru**:
Pravidlo převedené na 0/1: 1 = drž další den, 0 = buď mimo. Signál musí být známý na závěru dne rozhodnutí.

**Výdělek indikátoru**:
`signál_D × výnos_{D+1}`. Používá zítřejší výnos, takže ho známe až po dni D+1.

**Skóre indikátoru**:
Rolling součet známých výdělků za posledních N dní. V kódu `v.shift(1).rolling(N).sum()`, aby nevidělo budoucnost.

**Benchmark „vždy v fondu"**:
Srovnávací čára: každý den signál 1. Strategie má smysl zkoumat jen pokud ji v neviděné části poráží.

## Odrazové zóny (lekce 30)

**Dokončený pokles**:
Souvislá série dnů, kdy `Close` klesá den za dnem. Vrchol je zavření před sérií, dno poslední zavření série. Velikost = `(vrchol - dno) / vrchol * 100 %`. Do historie se počítá až v den potvrzeného obratu.

**Dokončený růst**:
Symetricky k poklesu: souvislá série růstů, velikost `(vrchol - dno) / dno * 100 %`, potvrzený při prvním dni dolů/rovně.

**Práh odrazu**:
Medián nebo průměr velikostí dokončených poklesů/růstů za posledních `x` obchodních dní. Používá jen dokončené pohyby známé v čase rozhodnutí.

**Aktuální (nedokončený) pokles/růst**:
Rozjetý pohyb, který ještě nemá potvrzený obrat. Může vyvolat signál, ale nesmí se započítat do historického prahu jako dokončený.

**Mimo trh / hotovost**:
Signál 0 v jednoduché strategii: nedržíš fond, výdělek za den je 0 %. Neznamená shortování.
