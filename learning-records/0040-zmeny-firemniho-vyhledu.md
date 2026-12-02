# Změna firemního výhledu a následný výnos

Raph v dodaném přepisu popisuje, jak Earnings Reviewer porovnává čtvrtletní přepisy a mimo jiné vyhledává změny firemního výhledu. V pilotu jsem výhledy odečetl přímo z výsledkových zpráv a měřil následný výnos. Přesnost a rychlost automatického odečtu by vyžadovaly vlastní měření. [Video](https://www.youtube.com/watch?v=fcQPTX8TbQY) · [Anthropic](https://www.anthropic.com/news/finance-agents)

## Protokol před výpočtem

- Firmy Walmart (WMT) a Target (TGT), dva velcí maloobchodníci s číselným celoročním výhledem a společným benchmarkem [XRT](https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-sp-retail-etf-xrt). Každý první výhled na rok vydaný v kalendářním roce 2024 nebo 2025 zakládá srovnání. Zahrnuji všechny následné zprávy za první až třetí čtvrtletí daného fiskálního roku. Číslo fiskálního roku používám podle označení firmy.
- Změnu počítám ze středu rozpětí upraveného zisku na akcii pro stejný fiskální rok. Zvýšení je kladná změna, snížení záporná, shodný střed je beze změny. Výslovný slovní posun bez nového rozpětí ponechávám zvlášť. Walmart v květnu 2024 očekával horní hranici nebo trochu víc a pro další číselné srovnání ponechávám poslední zveřejněné číselné rozpětí. Čísla Walmartu beru po splitu.
- Jako doložený čas dostupnosti používám přijetí příslušného formuláře 8-K v databázi SEC. Obchod simuluji při prvním řádném otevření po tomto čase a výstup na konci 20. obchodního dne, přičemž den nákupu se počítá. Ceny v USD jsou upravené o dividendy a splity. Modelový náklad 0,10 % při nákupu a 0,10 % při prodeji u akcie i fondu XRT. Výstupem je rozdíl jejich čistých výnosů v procentních bodech, jeho průměr a počet kladných případů v každé skupině.

## Výsledky

U všech 12 aktualizací předcházel doložený čas přijetí otevření burzy, proto je prvním vstupem otevření téhož dne. Základní výhledy slouží jen k porovnání a do 12 případů se nepočítají.

| Změna výhledu | Případů | Akcie nad XRT | Průměrný rozdíl | Medián rozdílu |
| --- | ---: | ---: | ---: | ---: |
| Číselné zvýšení | 5 | 2 | +1,52 p. b. | −0,27 p. b. |
| Beze změny | 3 | 1 | −3,98 p. b. | −2,64 p. b. |
| Číselné snížení | 3 | 2 | +1,60 p. b. | +2,62 p. b. |
| Slovní zvýšení | 1 | 1 | +5,76 p. b. | +5,76 p. b. |

V pěti případech číselného zvýšení byly rozdíly +11,44, −6,45, +5,05, −2,16 a −0,27 procentního bodu. Bez nejlepšího případu by průměr zbývajících čtyř byl −0,96 procentního bodu. Při započtení slovního zvýšení byl počet kladných 3 ze 6. Nejlepší výsledek po číselném zvýšení byl Walmart z 15. 8. 2024. [Zpráva Walmartu](https://stock.walmart.com/sec-filings/all-sec-filings/content/0000104169-24-000131/earningsreleasefy25q2.htm)

**Závěr.** V tomto malém vzorku číselná zvýšení neukázala spolehlivou převahu nad XRT. Čtyři z pěti zvýšení byly od stejné firmy. Čtvrtletní zpráva zveřejňuje zároveň další výsledky a výhled se porovnává s předchozím výhledem firmy. Překvapení proti očekávání investorů a příčinu pohybu tím neměříme.

## Reprodukce

Z kořene repozitáře po aktivaci prostředí podle [návodu](../code/README.md):

```sh
python code/01_stahni_data.py WMT 4
python code/01_stahni_data.py TGT 4
python code/01_stahni_data.py XRT 4
python code/vyhled_maloobchod.py
python -m unittest discover -s code -p 'test_*.py'
```

[Tabulka vstupů](../code/vstupy/vyhled_maloobchod.csv) obsahuje odkaz na výsledkovou zprávu u každé hodnoty. Časy pocházejí z polí `acceptanceDateTime` u podání 8-K s položkou 2.02. [SEC Walmart](https://data.sec.gov/submissions/CIK0000104169.json) · [SEC Target](https://data.sec.gov/submissions/CIK0000027419.json)

Ceny jsou z Yahoo Finance. Dne 1. 12. 2026 prošlo všech 51 testů. Nová kontrola ověřuje mimo jiné, že se při zprávě vydané v průběhu seance použije až další otevření a že se porovnává výhled na tentýž fiskální rok.
