# Dotaz: strukturální rovnice (SEM) jako nástroj pro odlišení korelace a příčiny

Status: resolved (otázka uživatele 29. 11. 2026, odpověď v chatu, bez lekce)

Uživatel se zeptal: „Napadá mě použití i structural equation analysis – SEA nebo tak nějak se to jmenuje – o odlišení korelace a příčiny. Je to mimo?"

Co je třeba si pamětovat:
- Správný název je **SEM (structural equation modeling)**, česky modelování strukturálních rovnic. „Structural equation analysis" není běžný název. Jednodušší podmnožinou je **path analysis** (cestovní analýza) – ta pracuje jen s pozorovanými proměnnými a odpovídá našemu grafu.
- Odděleně existuje **SCM (structural causal model)** podle Pearla – DAG + do-calculus. To je bližší „grafu příčin a následků" než statistická SEM.
- Zásadní upozornění (Columbia Mailman): path analýza je theory-driven; stejná data mohou odpovídat mnoha kauzálním vzorcům; shoda s daty neověřuje kauzální hypotézu; modely nemohou ani určit směr efektu. SEM teprve **testuje** strukturu, kterou jí dodáme, neobjevuje šipky z dat.
- Pro náš případ: SEM/path analýza umí rozdělit přímý a nepřímý efekt (inflace → SPY přímo versus inflace → sazba → SPY), což je přesně to, co náš graf potřebuje. Ale (a) zatím máme jen dvě proměnné a (b) standardní SEM předpokládá nezávislé pozorování a žádné zpětné vazby – časová řada s autokorelací a reakce centrální banky na trh tyto předpoklady porušují.
- Doporučení: není to mimo, ale je to předčasné. Nejdřív dokončit jednoduchou kontrolu vztahu na dvou řadách, pak teprve zvážit SEM pro tříuzlový graf.

Zdroje přidány do RESOURCES.md: Columbia Mailman (path analysis), Pearl 2021 (UCLA).

Reakce uživatele na otázku „co určuje směr šipky": „empirie". Částečně správné – empirie rozhoduje o síle vztahu a o tom, zda obstojí v nevidené části. Chybí ale, že korelace je symetrická, takže z dat samotných směr neplyne; směr jsme dali časovým pořadím (včerejší sazba) a příběhem (sazba je cena peněz). Další krok k prokázání směru by byla intervence / přirozený experiment (rozhodnutí centrální banky), což je už cesta k SCM a do-calculus. Uživatel zopakoval „data"; pochopení se posunulo, až když jsem rozlišil **víc stejných pozorování** (směr nevyřeší) od **dat ze zásahu** (nečekané rozhodnutí centrální banky ≈ přirozený experiment). Příští lekce by mohla pracovat s dny velké nečekané změny sazby, ne s průměrem za celé období. Uživatel na závěr vybral možnost (b) – jeden den s nečekaným zvýšením sazby před deseti tisíci běžnými dny; pochopení je tedy uzavřené. Další krok: naše data mají denní sazbu a SPY, ale ne data zasedání centrální banky – ta je třeba doplnit, aby šlo udělat první přirozený experiment.

Evidence: uživatelova zpráva a ověřené webové zdroje 29. 11. 2026.
