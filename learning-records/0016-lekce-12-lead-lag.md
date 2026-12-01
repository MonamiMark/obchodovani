# Lekce 12: měření zpožděného vlivu mezi cenovými řadami

Status: active (navazuje na LR-0015, nová mise)

Vytvořena `lessons/0012-predbiha-jedna-akcii-druhou.html` a `code/11_lead_lag.py`. Lekce učí na čtyřech dnech, co dělá `shift(1)`, pak měří korelaci výnosů posunuté řady A vůči řadě B pro posuny 0–5. Data se dělí na ladicí polovinu (výběr posunu) a nevidenou polovinu (ověření).

Ověřený výstup pro `SPY -> QQQ` (10 let, 2514 dní): posun 0 = 0,918/0,951 (současný pohyb, ne předvídání); posun 1 = −0,236 v ladění, ale −0,057 v nevidené části. Skript po úpravě prahu (`max(0.10, 0.3 * abs(lad))`) správně hlásí, že vztah v nevidené části zeslábl a hypotéza neobstála. Důležité: dřívější práh 0,05 by vztah chybně označil za přetrvávající – opraveno.

Lekce obsahuje tři pasti (náhoda při zkoušení 6 posunů, ladění na všech datech, náklady), kvíz (3 otázky, ověřeno) a odkaz na primární zdroj Lo & MacKinlay (1990) v RESOURCES.md. Všechny interní odkazy ověřeny.

Důsledek pro ZPD: uživatel má udělat úkol – spustit `SPY EFA` a `QQQ SPY`, hlásit nejsilnější posun v ladění a výsledek v nevidené části. Podle odpovědi výsledek rozebrat a teprve pak přejít k lekci 13 (od korelace k obchodnímu pravidlu).

Evidence: výpis skriptu a kontrola kvízu/odkazů 29. 11. 2026.
