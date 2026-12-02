# Emmanuel Malyarovich: návrat k 9 EMA a 20 SMA

[Video z 12. 9. 2026](https://www.youtube.com/watch?v=2e4WayvjLJo) používá 9 EMA a 20 SMA jako vodítka pro vstup při návratu ceny v rozběhnutém trendu. Autor rozhoduje také podle chování ceny, více časových rámců, katalyzátoru a úrovní na denním grafu. Test zkoumá jednu mechanickou nákupní variantu této myšlenky. [Přepis videa](https://prepublish.ai/youtube-transcript/2e4WayvjLJo)

- Používáme [minutový archiv Syncster](https://huggingface.co/datasets/syncster-data/historical-market-data) pro AMD, MU a NVDA od ledna 2016 do 23. 10. 2026. Data skládáme do pětiminutových svíček. Počítáme klouzavé průměry napříč běžnými seancemi a vyhodnocujeme společné úplné seance všech tří titulů.
- Vybíráme dny, kdy akcie otevřela alespoň o 3 % nad předchozím závěrem. Mezi 10:00 a 12:00 newyorského času má při dokončení svíčky 9 EMA ležet nad 20 SMA, oba průměry musí stoupat a závěr musí být nad 9 EMA. Varianta s návratem vyžaduje navíc, aby minimum téže svíčky bylo mezi oběma průměry.
- Vstup na dalším otevření, nejvýše jeden obchod za den a titul. Stop je na minimu signální svíčky. Otevření pod stopem ruší vstup, při pozdějším cenovém skoku pod stop používáme horší otevírací cenu. Časový výstup na otevření svíčky v 15:55. Trendová kontrola má stejné provedení, ale vstupuje po první použitelné trendové svíčce bez požadavku na návrat do pásma.
- Každý titul dostává třetinu počátečního kapitálu, část účtu se dále samostatně zhodnocuje. Hotovost nenese úrok. Pasivní srovnání drží tytéž tři tituly bez rebalancování. Test neobsahuje skutečný zpravodajský katalyzátor, vizuální výběr situací, potvrzení na dvouminutových datech, krátké pozice, postupné přikupování ani výstup na denních úrovních.

| Období | Počet vstupů s návratem | Návrat do pásma | Trend bez čekání | Kup a drž |
| --- | ---: | ---: | ---: | ---: |
| 2016–2022 | 201 | −9,01 % | −5,96 % | +1 400,80 % |
| 2023 až 23. 10. 2026 | 158 | −10,74 % | −8,39 % | +1 210,10 % |
| Po vydání videa | 6 | −0,61 % | −0,51 % | +0,87 % |

Tabulka uvádí kumulativní výsledky po nákladu 0,1 % za každou stranu. Při polovičním nákladu dal návrat −2,67 % a −5,94 % ve dvou víceletých obdobích. Bez nákladů činil výsledek +4,13 % a −0,85 %. Podmínka návratu snížila počet vstupů, ale v obou víceletých obdobích zaostala za jednodušším trendovým vstupem. Výsledek kup a drž patří k těmto třem vybraným technologickým titulům a nelze ho zobecnit na jiné akcie. Měřený největší propad denních závěrů u návratu byl −11,44 % a −13,87 %, u držení −64,22 % a −38,72 %.

Výpočet spustí `python code/navrat_k_prumerum.py`. Používá stejné soubory Parquet jako [test průrazu po gapu](0043-pruraz-po-gapu.md#delší-historie-amd-mu-a-nvda).
