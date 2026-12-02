# Přehled otestovaných investičních hypotéz

Každý řádek uvádí, co pokus porovnal a jak dopadl. Odkaz vede na původní výsledky, pravidla nebo spustitelný výpočet. Procenta v různých řádcích mají různé jednotky podle toho, jak byl pokus postavený.

| Hypotéza nebo pravidlo | Výsledek | Podklady |
| --- | --- | --- |
| Držet SPY nad klouzavým průměrem (SMA) | Nejlepší okno z ladění dalo v neviděné části 0,1 % ročně proti 10,4 % při držení SPY. | [Lekce 3](../lessons/0003-prvni-backtest.html) |
| Koupit SPY po denním poklesu a držet jeden den | Vítězný práh 2 % dal v neviděné části −1,0 % ročně po nákladech proti 10,4 % při držení SPY. | [Lekce 7](../lessons/0007-kratkodoba-strategie-naklady-dan.html) |
| Měsíční momentum mezi šesti ETF | Žádná z 20 variant nepřekonala SPY v neviděné části. Varianta zvolená při ladění dosáhla 11,4 % ročně po nákladech proti 14,7 %. | [Lekce 8](../lessons/0008-momentum-a-rozhodnuti.html) |
| Včerejší výnos SPY nebo QQQ předpoví pohyb jiného fondu | Korelace SPY, QQQ a EFA zeslábly mimo ladicí data. Velkou část původního vztahu tvořil rok 2020. Pravidlo SPY → QQQ dalo −0,7 % ročně proti +11,1 % při držení QQQ. | [Stabilita po letech](0018-lekce-13-kontrola-jednoho-roku.md) · [Pravidlo a výnos](0019-lekce-14-od-korelace-k-pravidlu.md) |
| Změna výnosu amerických desetiletých dluhopisů předpoví SPY | Korelace včerejší změny výnosu s dnešním výnosem SPY byla v neviděné části +0,007. | [Lekce 22](0031-lekce-22-vztah-sazby.md) |
| Růst zisků firem předpoví růst SPY v následujícím čtvrtletí | Korelace v neviděné části −0,262 měla opačný směr než hypotéza. | [Lekce 25](0034-lekce-25-zisk-a-spy.md) |
| Vyšší inflace předpoví růst desetiletého výnosu v dalším měsíci | Korelace v neviděné části −0,002. | [Lekce 26](0035-lekce-26-inflace-a-sazba.md) |
| Býčí pohlcení na SPY | Od roku 2023 přišlo po vzoru −0,035 % za den proti +0,079 % v ostatních dnech. Varianta s cenou nad 20denním průměrem obrátila znaménko mezi obdobími a měla v neviděné části 23 případů. | [Výpočet lekce 27](../code/27_pohlceni.py) |
| Souhlas růstu v oknech 5, 20 a 60 dní na SPY | Od roku 2023 dal souhlas růstu +0,023 % následující den, při nesouhlasu +0,146 %. | [Výpočet lekce 28](../code/28_okna.py) |
| Přepínání podle 1–3 nedávno nejúspěšnějších indikátorů | Na SPY a QQQ žádná z testovaných variant nepřekonala držení daného fondu od roku 2023. | [Lekce 29](0036-lekce-29-indikatory-a-vyber.md) |
| Odrazové zóny podle mediánu nebo průměru dokončených pohybů | Od roku 2023 obě varianty zaostaly za držením příslušného fondu na SPY, QQQ, GLD i XLE. | [Lekce 30](0037-lekce-30-odrazove-zony.md) |
| Elektrická infrastruktura a utility v období rozmachu AI | Koš 50 % GRID a 50 % XLU od roku 2023 do 30. 11. 2026 vydělal po modelovaných nákladech +62,27 %, SPY +101,37 %. Koš zaostal i v okně po vydání videa. | [Protokol a výsledky](0038-ai-infrastruktura.md) |
| Ray Fu – křížení 20denního a 50denního průměru na Apple | Od roku 2023 do 30. 11. 2026 strategie po modelovaných nákladech vydělala +60,82 %, držení Apple +176,23 %. Po vydání videa zatím bez nákupu. | [Protokol a výsledky](0039-ray-fu-sma-20-50.md) |
| Zvýšení ročního výhledu zisku na akcii u Walmartu a Targetu | V pěti případech číselného zvýšení překonala akcie XRT za 20 seancí dvakrát. Průměrný rozdíl +1,52 p. b., medián −0,27 p. b. | [Protokol a výsledky](0040-zmeny-firemniho-vyhledu.md) |
| Měsíční výběr z 10 pravidel s možností držet SPY | Od ledna 2023 do 30. 11. 2026 přepínání vydělalo +39,70 % po modelovaných nákladech proti +99,71 % u SPY. Zaostalo každý rok i v simulaci bez nákladů. | [Protokol a výsledky](0041-mesicni-vyber-pravidla-spy.md) |

Při přidání pokusu stačí uvést hypotézu, období, benchmark, hlavní výsledek a odkaz na detail. V detailu je místo pro pravidlo, zdroj dat, náklady a omezení testu.
