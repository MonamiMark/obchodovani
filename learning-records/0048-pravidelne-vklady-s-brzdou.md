# Pravidelné vklady s brzdou nad dlouhodobým trendem

## Protokol před výpočtem

**Zdroj.** Jason Graystone, „Best Investing Strategy EVER – Advanced Dollar Cost Averaging“ (YouTube, 14. 4. 2025). Video pravidlo jen popisuje jako hypotetický příklad, výsledky neukazuje.

**Otázka.** Nejde o to, kdy být v trhu, ale jak vkládat stejnou měsíční částku do fondu, který se drží pořád. Dosavadní pokusy v [přehledu](PREHLED-TESTU.md) tuto otázku neřešily.

**Hypotéza.** Vklady brzděné nad dlouhodobým trendem a dorovnané po poklesu pod trend skončí s vyšším majetkem než prostý pravidelný vklad stejné částky.

**Varianty** (obě vkládají 1 000 USD měsíčně, celkový přísun peněz je stejný):

- **Pravidelný vklad:** každý měsíc nákup za 1 000.
- **Vklad s brzdou** (prahy převzaté z videa, neladí se):
  - odchylka = cena / trend − 1, kde trend je přímka proložená logaritmem měsíčních cen za posledních 600 měsíců (50 let), spočtená jen z dat do daného měsíce;
  - odchylka nad +20 %: nákup za 500, 500 do rezervy; nad +10 %: nákup za 750, 250 do rezervy; jinak nákup za 1 000;
  - jakmile odchylka klesne pod −10 % a rezerva není prázdná, rezerva se rozdělí na šest stejných dílů a ty se přidávají k nákupům šest následujících měsíců.
- Signál se počítá ze závěru předchozího měsíce, nákup proběhne na závěru aktuálního měsíce.
- Rezerva leží v hotovosti ve dvou variantách: bez úroku a s úrokem tříměsíčních amerických státních pokladničních poukázek (FRED `TB3MS`, měsíčně /12).
- Hodnotí se konečný majetek = hodnota držených kusů + zbytek rezervy.

**Data.**

1. Hlavní test: index S&P 500 (`^GSPC`, Yahoo Finance, měsíční závěry od 1927). Index nezahrnuje dividendy, což mírně znevýhodňuje držení akcií proti hotovosti, tedy nahrává vkladu s brzdou. První hodnocený měsíc je leden 1978 (prvních 50 let slouží jen pro trend).
2. Kontrola: fond SPY s dividendami (upravené ceny Yahoo, od 1993), signál z trendu indexu `^GSPC`.

**Vyhodnocení.** Celé období 1978–2026 a dvacetileté úseky začínající každý leden 1978–2006. Pro úseky uvedeme, v kolika vklad s brzdou skončil výš, a medián rozdílu v procentech. Poplatky za nákup se nezapočítávají: obě varianty nakupují jednou měsíčně. Daně stranou. Hypotéza projde, jen pokud vklad s brzdou skončí výš za celé období i ve většině úseků v obou variantách úroku.

**Omezení.** Jeden trh (USA), který měl mimořádně dobré století. Prahy a délka trendu jsou z videa, nikoli z ladění, ale celé období už je známé.

## Výsledky

Výpočet 2. 12. 2026 skriptem [`code/vklady.py`](../code/vklady.py) (kontrola na malé tabulce v `code/test_vklady.py`). Měsíční řada `^GSPC` na Yahoo začíná až v roce 1985, proto se měsíční závěry skládají z denních dat (od prosince 1927). Jinak bez odchylky od protokolu.

**Celé období, vklad 1 000 USD měsíčně**

| Data | Rezerva | Vloženo | Pravidelný vklad | S brzdou | Rozdíl |
| --- | --- | ---: | ---: | ---: | ---: |
| S&P 500 bez dividend, 1978–11/2026 | bez úroku | 587 000 | 9 828 934 | 9 533 062 | −3,01 % |
| S&P 500 bez dividend, 1978–11/2026 | úrok TB3MS | 587 000 | 9 828 934 | 9 986 287 | +1,60 % |
| SPY s dividendami, 1993–11/2026 | bez úroku | 406 000 | 3 438 607 | 3 279 972 | −4,61 % |
| SPY s dividendami, 1993–11/2026 | úrok TB3MS | 406 000 | 3 438 607 | 3 585 019 | +4,26 % |

Na indexu brzda snižovala nákup v 256 z 587 měsíců. Rezerva vystoupala nejvýš na 89 750 USD bez úroku a na 141 777 USD s úrokem. U SPY šlo o 198 ze 406 měsíců.

**Dvacetileté úseky (index, začátky 1978–2006, 29 úseků)**

| Rezerva | Brzda výš | Medián rozdílu | Nejhorší | Nejlepší |
| --- | ---: | ---: | ---: | ---: |
| bez úroku | 13 z 29 | −2,90 % | −18,31 % (od 1987) | +7,92 % (od 1998) |
| úrok TB3MS | 18 z 29 | +4,25 % | −11,38 % (od 1987) | +15,20 % (od 1996) |

Úseky se z velké části překrývají, takže nejde o 29 nezávislých pozorování.

## Závěr

Hypotéza podle předem stanoveného kritéria **neprošla**. Bez úroku z rezervy skončila brzda níž v celém období i ve většině úseků. S úrokem tříměsíčních poukázek skončila mírně výš. Rozdíl tak tvoří hlavně úrok z hotovosti, ne lepší načasování nákupů. Část výhody pravděpodobně pochází z vysokých sazeb v 80. letech (samostatně neověřeno). Brzda zároveň držela velkou část peněz mimo akcie po polovinu sledovaného období. Podle tohoto pravidla byla na konci listopadu 2026 odchylka od 50letého trendu +20,2 %.

Omezení: jen americký trh s mimořádně dobrým stoletím; úrok je před zdaněním; v Česku by u malých měsíčních nákupů rozhodovaly i pevné poplatky brokera, které test nezahrnuje.
