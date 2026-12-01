# Lekce 15: sociální nálada jako textová data

Status: active (navazuje na LR-0019 a původní zájem v LR-0014)

Uživatel potvrdil, že žádné z pravidel neporazilo kup a drž v nevidené části. Cenová cesta je tedy prozatím vyčerpaná a přesouváme se k druhému tématu, které uživatel zmínil: sociální tlak / nálada ovlivňující cenu.

Vytvořena `lessons/0015-socialni-nalada.html` a `code/15_nalada.py` (čistě syntetická figurína, žádné API ani klíče). Hlavní poučení: u textu je časové razítko důležitější než slovo. Titulek vydaný po 16:00 obsahuje už známý výsledek dne; použit jako signál je viděním do budoucnosti.

Ověřený výstup skriptu (240 titulků, půlka před/půlka po trhu):
- všechny titulky: +0,673
- jen před 16:00: +0,487 (poctivé)
- jen po 16:00: +0,805 (podvod)

Lekce dále vysvětluje, že odpověď AI na otázku „jaká byla nálada v den X" je vzpomínka z tréninku (obsahuje pozdější znalosti), ne měření. Testovatelný vstup musí mít přesné razítko, pevné pravidlo převodu na číslo a musí předcházet rozhodnutí. Primární zdroj Tetlock (2007) přidán do RESOURCES.md; ověřen abstract na RePEc.

Upřímné omezení zapsané do lekce: zatím nemáme zdroj historických zpráv s časovými razítky, takže končíme u pochopení, ne u výsledku. Kvíz (3 otázky) a odkazy ověřeny.

Důsledek pro ZPD: uživatel má spustit skript a vysvětlit jednou větou titulek z 18:00. Pak lekce 16 o tom, kde se dají sehnat historické zprávy s razítky a proč většina zdrojů nestačí.

Evidence: výpis skriptu a webový abstract 29. 11. 2026.
