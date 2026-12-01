# Lekce 14: od korelace k pravidlu se striktním oddělením testu

Status: active (navazuje na LR-0018)

Uživatel potvrdil, že se stejný rok (2020) ukázal i u zbylých dvou párů. Stabilní vztah tedy nemáme. Přesto je vhodné ukázat METODU přechodu k pravidlu – na nastrojené figuríně, kde vztah existuje, a pak na reálných datech, kde neobstojí.

Vytvořena `lessons/0014-od-korelace-k-pravidlu.html` a `code/14_pravidlo.py`. Pravidlo: směr se určí z ladicí poloviny podle korelace posunu 1; signál používá včerejší výnos A (shift(1), bez vidění do budoucnosti); náklad 0,1 % za změnu pozice; nevidená polovina se jen vyhodnocuje.

Ověřené výstupy:
- Syntetická data (B = včerejší A + šum): korelace +0,898; ladění +148,2 % vs kup a drž +3,4 %; nevidená +142,7 % vs −2,6 %. Figurína je úmyslně nastrojená, slouží jen jako kontrola kódu.
- SPY→QQQ: korelace −0,236; ladění +3,0 % vs +28,4 %; nevidená −0,7 % vs +11,1 %. Pravidlo neobstalo.

Lekce zdůrazňuje tři podmínky pro „kup": stabilita podle lekce 13, výnos v nevidené části aspoň srovnatelný s benchmarkem, zisk po nákladech a daních. Kvíz (3 otázky) a odkazy ověřeny.

Důsledek pro ZPD: uživatel má spustit skript pro SPY EFA a QQQ SPY a přečíst, zda aspoň jedno pravidlo porazilo kup a drž v nevidené části. Pak lekce 15 o sociální náladě / textových datech, jak uživatel sám zmínil v LR-0014.

Evidence: výpis skriptu a uživatelova zpráva 29. 11. 2026.
