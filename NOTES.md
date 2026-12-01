# Poznámky

- Výuka česky.
- Uživatel: umí Python, střednědobý/krátkodobý horizont (opraveno z "dlouhodobý"), do ~10 000 Kč, role AI zatím neví.
- Nejdřív vždy paper trading; žádné reálné příkazy bez výslovného rozhodnutí uživatele.
- Python umí, ale pandas/numpy NE: každý nový řádek kódu vysvětlit na malém příkladu (preferuje malé čísla a tabulky).
- Opakovat: nejde o investiční poradenství.
- Nespoléhat se na paměť u poplatků/daní – ověřovat ve zdrojích.
- Pro reálný nákup v ČR počítat s UCITS ETF (americké ETF retailu kvůli PRIIPs obvykle nejsou); SPY apod. jen pro backtest a paper. Zjištěno až v lekci 8.
- Paper objednávka přes `03_alpaca_paper.py --objednat` potvrzena (29. 11. 2026). Žádné reálné příkazy bez výslovného rozhodnutí.
- Uživatel neví, který konkrétní titul by ho zajímal → další výuka: výběr jednoho UCITS fondu, ne ladění parametrů.
- Lekce a skripty fungují na macu i Windows: `code/README.md`; po aktivaci stačí `python code/...`. Virtuální prostředí je v `code/.venv` (mimo git).
- Mise změněna a potvrzena (29. 11. 2026): zkoumat číselné vztahy mezi cenami, zejména zpožděný vliv jedné řady na druhou (lead–lag), okrajově sociální nálada. Výběr titulů a UCITS fondů stranou. Viz MISSION.md a LR-0015.
- DŮLEŽITÉ reframování (29. 11. 2026, LR-0024): AI byl jen ukázka odvětví, ne vlastní zájem. Cílem je **graf příčin a následků** vlivů na ETF a z něj odvozená měřitelná čísla. Uživatel nezná druhy ETF a co na ně působí – mostem je pravidlo indexu (co fond drží). Nezatěžovat adopcí AI jako takovou. Viz LR-0024.
- DŮLEŽITÉ upřesnění (29. 11. 2026, LR-0021): „sociální tlak" neznamená rychlé skóre titulku → výnos zítra. Uživatel myslí **strukturální proudy ve společnosti** (např. co ovlivňuje rozvoj AI), které mění pravidla indexu / složení tematického ETF a popř. peníze proudící do fondu, na delším horizontu. Neopakovat lekci 15 jako odpověď; časové razítko je pro uživatele jasné, podstatou je pozorovatelnost proudu a vztah k pravidlu fondu.
- Uživatel si osvojil základ ETF (29. 11. 2026): „fond, který obsahuje mnoho akcií a kopíruje index". Pořád začínat od základů, žádné zkratky (UCITS, TER, spread) dřív, než jsou vysvětlené. Lekce 8–10 byly moc rychlé; zpomalit a ověřovat pochopení jednou otázkou. Pojmy akcie (část podniku), index (množina akcií podle charakteristiky) a benchmark (kup a drž jako základní linie) už uživatel vysvětlil sám. Připomenout: ETF držení není vklad se zaručeným zůstatkem; index se nekupuje, kopíruje ho fond.
