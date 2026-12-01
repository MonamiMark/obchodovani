# Lekce 23: jak se sazba dostane k ceně akcií

Status: active (navazuje na LR-0031 a na brainstorming 30. 11. 2026)

Uživatel řekl „pokračujeme". Na otázku, co mu na vztahu sazba → akcie nesedí, odpověděl, že ještě není zběhlý v terminologii, a proto nedokáže na abstraktní otázku odpovědět. Z toho jsem odvodil, že další krok má být intuice a slova, ne další data.

## Průběh brainstormingu
- První otázka byla příliš abstraktní („proč by sazby měly pohybovat akciemi") – uživatel ji nedokázal zodpovědět pro neznalost pojmů. Opraveno konkrétním obrázkem: pekař a půjčka na novou pec.
- Uživatel namítl, že se diví, že by mu půjčka zdražila – myslel si, že procenta jsou daná a nemění se. Zároveň navrhl, že by pekař „zaplatil co nejrychleji, aby se cena nezvyšovala".
- Uživatel měl pravdu v tom, že moje ukázka byla nepřesná: u už podepsané půjčky s fixní sazbou se nic nezmění. Zdraží jen nová půjčka (nebo stará s pohyblivou sazbou). Jeho reakce „zaplatit dřív" byla logická, ale vycházela z jiného předpokladu.
- Navrhl jsem lekci bez nových dat: pekař, tři kroky (dražší půjčka → méně investic → menší zisk), malá tabulka co se mění/co zůstává, žádné korelace. Uživatel odpověděl „ano" – směr odsouhlasen.

## Co vzniklo
- `lessons/0023-jak-sazba-dosahne-na-akcie.html` – oprava ukázky, tabulka fixní/nová/pohyblivá sazba, tříkrokový řetězec k ceně akcie, vysvětlení proč se to v denních datech neukázalo, 3 otázky v kvízu, úkol.
- `GLOSSARY.md` – nová sekce „Sazba a půjčka": sazba, fixní sazba, pohyblivá sazba, výnos státní půjčky.
- Žádný nový Python kód, žádná nová data (podle dohody).

## Klíčový obsah
- Sazba = cena půjčky. Fixní sazba je zamčená při podpisu; mění se cena nových peněz, ne staré smlouvy. Pohyblivá sazba je třetí případ.
- Desetiletá sazba v našich datech (DGS10) je výnos státní půjčky, základní měřítko, ne úrok hypotéky.
- Řetězec: dražší nová půjčka → odložená investice → menší zisk → cena akcie by mohla klesnout. Každý krok je možný, ne jistý (firma má hotovost, zákazníci, atd.).
- Proč lekce 22 neviděla efekt: účinek je zpožděný, sazba se hýbe zároveň s jinými zprávami, první krok nemusí nastat. Není to chyba dat, ale povaha nepřímého vlivu.

## Důsledek pro ZPD
Úkol: jednou větou vysvětlit pekaři rozdíl mezi starou fixní a novou půjčkou a nakreslit tři šipky s protiklady. Příští krok: zjistit, zda se uzel „zisk firem" dá měřit z čtvrtletních výsledků místo denní ceny.

Poučení pro výuku: otázky uživatele nestačí pokládat abstraktně, dokud si neověřím, že ovládá pojmy; a vlastní illustrative příklad musím sám zkontrolovat, abych nevyučoval chybnou představu.

Evidence: odpovědi uživatele a odsouhlasení směru v chatu 30. 11. 2026.

## Doplnění – vazba půjčka → investice (30. 11. 2026)
Uživatel řekl „Pořád nerozumím té vazbě půjčka-investice", ale sám ji popsal přesně: při vysoké sazbě by pekař neinvestoval, protože obsluha peněz je drahá. Diagnóza: chybí mu ne mechanizmus, ale jeho **důsledek** („Takže co to znamená?"). Vysvětleno na číslech: půjčka 100 000 Kč, úrok 3 % = 3 000 Kč ročně versus 10 % = 10 000 Kč ročně; když nová pec přinese 5 000 Kč zisku navíc, hranice vyplatitelnosti je 5 %. Klíčový posun: sazba nemění cenu akcie přímo, mění **rozhodnutí investovat**, a to jen u firmy, která si musí půjčit. To vysvětluje, proč se v denních datech vazba neukázala. Kontrolní otázka uživateli: kde je hranice, kdy se pec znovu vyplatí. Uživatel odpověděl „menší než 5 %" – správně; doplněno, že při přesně 5 % je to bod zlomu (přidaný zisk = úrok) a pod 5 % se investice vyplatí. Porozumění vazby půjčka → investice uzavřeno."
