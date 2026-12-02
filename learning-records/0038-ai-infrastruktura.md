# Elektrická infrastruktura a utility v období rozmachu AI

## Hypotéza a protokol

Hypotéza inspirovaná Danem Martellem: po rozmachu generativní AI překonají elektrické sítě a utility široký americký akciový trh. Martell popisuje hledání dodavatelů a firem těžících z trendu nepřímo. Tento pokus se omezuje na výnos pevného koše veřejně obchodovaných fondů. [Video od 0:56](https://www.youtube.com/watch?v=b6aLGChngnE&t=56s) · [Článek autora](https://www.danmartell.com/im-changing-how-i-invest-my-money-because-of-ai/)

- Složení zvolené před výpočtem podle zaměření fondů. 50 % GRID (globální infrastruktura elektrických sítí, založen 2009), 50 % XLU (utility z indexu S&P 500 včetně vody a plynu, založen 1998). Benchmark SPY. Uvedu i samostatné fondy, aby bylo vidět, odkud výsledek koše pochází. [Založení GRID](https://ir.nasdaq.com/news-releases/news-release-details/first-trust-launches-new-exchange-traded-fund-grid-based-nasdaq) · [Metodika GRID](https://www.ftportfolios.com/Retail/Etf/EtfSummary.aspx?Ticker=grid) · [Metodika XLU](https://www.ssga.com/us/en/institutional/etfs/state-street-utilities-select-sector-spdr-etf-xlu)
- Pravidlo v každém okně. Nakoupit na závěru první seance a držet do závěru poslední seance. Váhy po nákupu volně kolísají. Vstup i výstup stojí shodně 0,10 % hodnoty obchodu včetně modelovaného skluzu. Jde o předpoklad pro simulaci, daně jsou mimo výpočet. Použiji denní závěry v USD upravené o dividendy a splity.
- Hlavní období od 1. 1. 2023 do 30. 11. 2026. Hranice odpovídá prvnímu kalendářnímu roku po spuštění ChatGPT 30. 11. 2022. Pro kontext stejný postup od 1. 1. 2019 do 31. 12. 2022. Zvlášť okno od první seance po datu zveřejnění ve zdrojových metadatech YouTube (9. 7. 2026) do 30. 11. 2026. [Oznámení ChatGPT](https://openai.com/index/chatgpt/) · [YouTube](https://www.youtube.com/watch?v=b6aLGChngnE)
- Výnos se počítá z hodnoty portfolia, se složením výnosů v čase. Vypíšu kumulativní čistý výnos, rozdíl proti SPY a největší propad hodnoty od dosavadního maxima. Výsledky staršího i krátkého okna slouží jako kontext pro hlavní test. Fondy šly koupit už tehdy, ale jejich výběr pro tuto hypotézu je zpětný.

## Výsledky

Kumulativní čistý výnos v USD, po modelovaném nákupu a prodeji.

| Seance od–do | Koš | SPY | Koš proti SPY | GRID | XLU |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2. 1. 2019 – 30. 12. 2022 | +92,86 % | +63,06 % | +29,80 p. b. | +132,25 % | +53,47 % |
| 3. 1. 2023 – 30. 11. 2026 | +62,27 % | +101,37 % | −39,10 p. b. | +86,48 % | +38,07 % |
| 10. 7. 2026 – 30. 11. 2026 | −9,48 % | −2,87 % | −6,61 p. b. | −15,41 % | −3,56 % |

V hlavním okně činil největší propad koše −18,31 %, u SPY −18,76 %. V krátkém okně po videu to bylo −13,31 % a −11,46 %. Bez nákladů koš v hlavním okně zaostal o 39,18 procentního bodu. Stejná procentní ztráta při vstupu a výstupu všech portfolií nemění jejich pořadí.

Sekundární přehled uvádí u videa 31. 7. 2026. Posun začátku krátkého okna na první následující seanci 3. 8. 2026 dal koši −7,69 % a SPY −3,22 %, tedy odstup −4,47 procentního bodu. [YouTube](https://www.youtube.com/watch?v=b6aLGChngnE) · [Sekundární přehled](https://subsrank.com/video/b6aLGChngnE)

**Závěr.** Koš zaostal od roku 2023 i po vydání videa. Před rokem 2023 naopak uspěl hlavně díky GRID. Test se týká dvou předem existujících fondů zvolených zpětně. Obsahují i firmy bez přímé vazby na datacentra a GRID má globální záběr. Z tohoto srovnání nedokážeme určit příspěvek AI k výnosu ani vyhodnotit Martellův individuální výběr firem.

## Reprodukce

Z kořene repozitáře po aktivaci prostředí podle [návodu](../code/README.md):

```sh
python code/ai_infrastruktura.py --stahni
python -m unittest discover -s code -p 'test_*.py'
```

Druhý běh skriptu bez parametru použije uložená data. Zdroj výpočtu je [ai_infrastruktura.py](../code/ai_infrastruktura.py). Yahoo Finance přes `yfinance` poskytlo upravené denní závěry GRID, XLU a SPY. Soubor `code/data/ai_infrastruktura_2019_2026.csv` je v místní složce dat. Otisk SHA-256 použitého souboru je `64f82206da140cf81f23cdff2d6e353435d633727196f4f6478468055901d421`. Závěrečné výnosy koše a SPY byly ověřeny nezávislým výpočtem z první a poslední ceny. Dne 1. 12. 2026 prošlo všech 49 testů.
