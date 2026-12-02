# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Co to je

Výukový projekt (čeština) o obchodování s ETF: lekce, backtesty v Pythonu a záznamy o testovaných hypotézách. Nejde o produkční software. Cíl a hranice jsou v `MISSION.md`, poznámky o uživateli v `NOTES.md`, pojmy v `GLOSSARY.md`, ověřené zdroje v `RESOURCES.md` – před novou lekcí nebo pokusem je přečti.

## Zásady práce (z MISSION.md / NOTES.md)

- Komunikace i texty česky. Žádné nevysvětlené zkratky (UCITS, TER, spread…). Pojmy z `GLOSSARY.md` používej v jejich významu a vyhýbej se slovům v `_Avoid_`.
- Uživatel umí Python, ale ne pandas/numpy: každý nový pandas řádek vysvětli na malé tabulce s malými čísly.
- Výuka, ne investiční poradenství. Fakty (poplatky, daně, výsledky studií) ověřuj ve zdrojích, ne z paměti.
- Jen paper trading. Žádné reálné příkazy bez výslovného rozhodnutí uživatele; `03_alpaca_paper.py` má natvrdo `paper=True`.
- Mimo rozsah: forex, páka, krypto, výběr titulu podle preference, rychlé signály z titulků (uzavřeno v LR-0019, LR-0021).
- Neopakuj jako objev to, co uživatel označil za jasné (viz NOTES.md).

## Prostředí a příkazy

Virtuální prostředí `code/.venv` (mimo git); závislosti: `pandas yfinance alpaca-py requests beautifulsoup4`. Podrobný návod pro mac i Windows a úplný seznam spouštěcích příkazů je v `code/README.md` – při přidání skriptu ho doplň.

```bash
source code/.venv/bin/activate
python code/01_stahni_data.py SPY 10      # stáhne data do code/data/ (nutné před většinou backtestů)
python code/30_odraz.py                   # spuštění lekce
python code/test_odraz.py                 # testy jednoho modulu
cd code && python -m unittest discover -p 'test_*.py'          # všechny testy
cd code && python -m unittest test_odraz.TestOdraz.test_priprav_nema_lookahead  # jeden test
```

Testy používají `unittest` a importují moduly holým jménem (`from odraz import ...`), proto se spouštějí z adresáře `code/` nebo jako `python code/test_x.py`. Žádný linter ani build není.

Alpaca paper klíče jsou v proměnných `ALPACA_KEY` a `ALPACA_SECRET`. Skripty `20_zasahy.py`, `21_rozhodnuti.py`, `24_zisky.py`, `26_inflace_sazba.py` potřebují internet (Fed kalendáře, FRED).

## Architektura

- **`code/`** – dvě vrstvy:
  - Očíslované `NN_nazev.py` = spouštěč lekce NN (často jen `from modul import main` a volání pro tickery).
  - Neočíslovaný modul (`odraz.py`, `okna.py`, `zasahy.py`…) = logika s čistými funkcemi (`priprav`, `report`, `main`…), testovaná v `test_<modul>.py` na malé ručně spočitatelné tabulce. Testy kontrolují hlavně absenci vidění do budoucnosti (signál dne D × výnos dne D+1).
  - Novější pokusy (`krizeni_prumeru.py`, `navrat_k_maximu.py`…) jsou samostatné moduly s přepínačem `--stahni`.
  - Data a výstupy (`code/data/`, všechna `*.csv`) jsou mimo git; výjimkou je ručně vložený vstup v `code/vstupy/`.
- **`lessons/NNNN-*.html`** – lekce jako statické HTML s `../assets/style.css` a `../assets/quiz.js`; mají upozornění „Výuka, ne investiční poradenství“. Číslo lekce odpovídá číslu skriptu v `code/`.
- **`learning-records/NNNN-*.md`** – číslované záznamy (LR-xxxx): posuny v porozumění uživatele, rozhodnutí a protokoly pokusů (hypotéza a pravidla stanovená *před* výpočtem, pak výsledky, audit, reprodukce). Každý dokončený pokus patří také jako řádek do `learning-records/PREHLED-TESTU.md` (hypotéza, období, benchmark, výsledek, odkaz).
- **`reference/*.html`** – trvalé přehledy (brokeři, daně, druhy ETF, kontrolní seznam backtestu).
- **`desk/`** – „obchodní desk“: workflow pro Codex se šesti rolemi (rešerše, backtest, optimalizace, trhy, audit, inkubace) a backtesty v Pine Scriptu v6 přes TradingKit (MCP). Pine zdroje jsou v `desk/pine/`, pilot v `desk/pilot/`. Postup popisují `desk/README.md` a `.agents/skills/obchodni-desk/SKILL.md`. ID soukromých účtů a úloh do verzovaných souborů nepatří (ukládají se do `code/data/`).

## Konvence pokusů

- Výsledek vždy srovnej s benchmarkem „kup a drž“ téhož fondu (obvykle SPY) po stejných nákladech (projekt používá 0,1 % za obchod).
- Rozděl data na ladicí a nevidenou část (typicky do 2022 / od 2023) a zkontroluj jednotlivé roky; parametry fixuj předem.
- Před novým pokusem zkontroluj `PREHLED-TESTU.md`, ať se netestuje už zamítnutá hypotéza.
- Pro reálný nákup v ČR počítej s UCITS ETF; americké ETF (SPY, QQQ…) slouží jen pro backtest a paper.
