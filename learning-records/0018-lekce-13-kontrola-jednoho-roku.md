# Lekce 13: kontrola „vyndej postupně každý rok"

Status: active (navazuje na LR-0017 a uživatelovu větu o covidu)

Uživatel shrnul předchozí zjištění sám: „No protože to není univerzální pravidlo, platilo to jen pro ten rok, mimochodem rok covidu." Pochopení je tedy správné a posouváme se k metodě, jak takovou situaci odhalit systematicky.

Vytvořena `lessons/0013-jeden-rok-nedela-pravidlo.html` a `code/13_jeden_rok.py`. Skript postupně vyřadí každý rok z ladicí poloviny a znovu změří korelaci posunu 1; pokud se výsledek změní o víc než polovinu, označí vztah za nestabilní.

Ověřené výstupy:
- SPY→QQQ: −0,236 → bez 2020 −0,072 (změna +0,165)
- SPY→EFA: −0,186 → bez 2020 −0,040 (změna +0,146)
- QQQ→SPY: −0,201 → bez 2020 −0,035 (změna +0,166)

U všech tří párů je to tedy stejný rok 2020. Lekce obsahuje mini příklad průměru, kde jedna hodnota udělá většinu výsledku, a upřesnění, že stabilita je jen nutná kontrola, ne důkaz ziskovosti. Kvíz (3 otázky) a odkazy ověřeny; opravena chyba v JSON (nepaired česká uvozovka).

Důsledek pro ZPD: uživatel má spustit skript pro zbylé dva páry a hlásit, zda se rok shoduje. Pak lekce 14: přechod od korelace k obchodnímu pravidlu se striktním oddělením hledání a testování.

Evidence: výpis skriptu a uživatelova zpráva 29. 11. 2026.
