# Zásadní reframování: cílem je graf příčin a následků, ne jedna hypotéza

Status: active (navazuje na LR-0021 až 0023; opravuje zaměření na AI)

Uživatel objasnil: **AI nebyl jeho vlastní zájem**, jen ukázka odvětví. Podstatou je:
1. Chce pochopit, **jaké druhy ETF existují a co na ně může působit** (nikoli znovu definici ETF, tu už umí z LR-0012).
2. Chce sestavit **graf příčin a následků** (causal map) vztahů mezi vlivy a cenou.
3. Z takového grafu by po analýze měly vzejít **konkrétní měřitelné veličiny**, ze kterých se dá dál vycházet.

Důsledek pro výuku:
- Přestat se soustředit na adopci AI jako takovou; ta byla ilustrace.
- Mostem mezi druhem ETF a jeho vlivy je **pravidlo indexu** – co fond drží, určuje, co ho může ovlivnit. Druhy ETF (široký trh, odvětví, region, dluhopisy, komodita…) mají různé vlivy.
- Graf sám čísla nevyrobí. Každý uzel musí dostat: měřítko, zdroj, datum zveřejnění a směr působení. Bez toho je to jen mapa příběhů, kterou nelze testovat (viz LR-0017 a 0021).
- Hrany grafu jsou **hypotézy**, ne fakta – podléhají stejné kontrole jako lead–lag (rozdělení dat, vyřazení jednoho roku).

Další krok: nechat uživatele vybrat jeden druh ETF, na kterém graf začneme stavět. Teprve pak definovat uzly a měřítka. Žádný kód, dokud nebude jasná struktura.

Evidence: uživatelova zpráva 29. 11. 2026.
