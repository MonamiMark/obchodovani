# Lekce 29: 10 indikátorů, časové skóre a výběr top indikátoru

Status: active (navazuje na lekci 28; uživatel chtěl „vztahy čísel / rytmus", časové průběhy úspěšnosti a strategii přepínání)

Uživatel explicitně nechtěl řešit riziko. Chtěl otestovat sadu technických indikátorů, sledovat jejich úspěšnost v čase a zkusit strategii, která by na další den vybírala nejlepší (nebo top 2–3) podle nedávné výkonnosti.

## Rozhodnutí
- 10 indikátorů z denních OHLCV dat SPY/QQQ: SMA20, SMA50, SMA20>SMA50, Mom10, Mom20, RSI14>50, RSI14<30, BB nízko, BB vysoko, Vol klid. Vše signál 0/1 známý na závěru dne.
- Výdělek indikátoru = `signál_d * výnos_{d+1}`. Žádný pohled do budoucnosti.
- Skóre = rolling součet výdělků za posledních N dní, ale **posunutý o 1 den** (`shift(1).rolling(N).sum()`), aby obsahoval jen známé výsledky.
- Benchmark = „vždy v fondu" (signál 1 každý den).
- Kontrola: ladicí ≤2022 / neviděná ≥2023; SPY i QQQ; okna skóre 20 a 60 dní; varianta `pouze_kladne=True`.

## Kritická oprava (lookahead)
První verze počítala skóre z `v_*` včetně stejného dne, kde `v_*` obsahuje `výnos_{d+1}`. To byl lookahead. Zachytil jsem ho před reportem uživateli, přidal regresní test `test_skore_nepouziva_budouci_vydelek`, opravil na `shift(1).rolling(okno).sum()` a přepočítal výsledky. Před opravou vypadal top1 falešně dobře; po opravě ne.

## Výsledky (po opravě)
- SPY 20d, neviděná ≥2023: vždy SPY +0,0758 %/den; top1 +0,0118 %; top2 +0,0277 %; top3 +0,0337 %.
- SPY 60d, neviděná ≥2023: top1 +0,0313 %; top2 +0,0370 %; top3 +0,0424 %.
- QQQ 20d, neviděná ≥2023: vždy QQQ +0,1054 %; top1 +0,0782 %; top2 +0,0751 %; top3 +0,0676 %.
- QQQ 60d, neviděná ≥2023: top1 +0,0531 %; top2 +0,0544 %; top3 +0,0590 %.
- `pouze_kladne` (skóre > 0, jinak hotovost) nevytvořilo hranu nad vždy v fondu; snížilo expozici, ale také výnos.

## Závěr
Časový průběh skóre existuje a křivky jsou plynulejší než denní výnosy, ale plynulost/přizpůsobení posledních 20–60 dní nevytvořilo stabilní výběrovou hranu. Výběr nedávno nejlepšího indikátoru na těchto datech pod výkonností vždy v fondu. Nejde o investiční doporučení.

## Soubory
- `code/indikatory.py`, `code/test_indikatory.py`, `code/29_indikatory.py`
- `code/data/indikatory_skore*.csv/html` (generovaná data/grafy; data/ je mimo git)
- `lessons/0029-indikatory-a-vyber.html`

## Poznámka k stavu repozitáře
V pracovním stromu zůstávají i necommitnuté soubory z lekcí 27–28 (`pohlceni.py`, `okna.py`, testy, spouštěče). Tato lekce je balí až pro 29; commit/push uživatel řeší samostatně.

Evidence: výpisy `29_indikatory.py`, inline výpočty 60d a pouze_kladne, 42/42 testů zelených, 1. 12. 2026.