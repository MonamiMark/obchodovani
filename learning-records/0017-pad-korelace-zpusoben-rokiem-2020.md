# Proč korelace v nevidené části spadla: jeden výjimečný rok

Status: active (navazuje na LR-0016 a odpověď uživatele)

Uživatel spustil oba páry a správně hlásil: „V ladění ten první, nicméně korelace pak v neviděné oblasti padla dolů." Ověřeno na datech:
- SPY → EFA: posun 1, ladění −0,186 → nevidená −0,015
- QQQ → SPY: posun 1, ladění −0,201 → nevidená −0,029
- (SPY → QQQ: ladění −0,236 → nevidená −0,057)

Rozbor po letech ukázal příčinu: korelace posunu 1 je výrazně záporná hlavně v roce 2020 (SPY→QQQ −0,358, SPY→EFA −0,267, QQQ→SPY −0,324), jinak je většinou kolem nuly. Bez roku 2020 klesá ladění na −0,072 / −0,040 / −0,035. Celý „objev" tedy držel jeden výjimečný rok (COVID), ne stabilní vztah.

Kontrola na čisté náhodě (`code/12_nahoda.py`, 8 pokusů): „nejlepší" posun v ladění vychází jen ±0,03–0,06. Reálná data mají tedy v posunu 1 skutečnou, ale nestálou strukturu – nelze ji ztotožnit s náhodou, ale nelze ji obchodovat.

Důsledek pro ZPD: NEpřecházet k obchodnímu pravidlu. Další krok (lekce 13): jak navrhnout test, aby o výsledku nerozhodoval jediný rok – opakované rozdělení na ladicí a nevidenou část / walk-forward. Lekce 12 doplněna o vysvětlení a odkaz na `12_nahoda.py`; plánovaný „příště" upraven.

Evidence: výpis skriptů a uživatelova zpráva 29. 11. 2026.
