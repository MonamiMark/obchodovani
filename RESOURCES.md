# Obchodování s AI – zdroje

## Knowledge

- [money.cz – Osvobození příjmů z prodeje cenných papírů 2025 a 2026](https://money.cz/novinky-a-tipy/dane/osvobozeni-prijmu-z-prodeje-cennych-papiru-a-obchodnich-podilu-v-roce-2025/)
  Časový test (3 roky) a hodnotový test (100 000 Kč). Použít pro: daně z akcií/ETF v ČR. Před reálným obchodem ověřit v zákoně o daních z příjmů / na finančním úřadě.
- [e15 – Zdanění akcií a dividend 2026](https://www.e15.cz/zdaneni-akcii-dividend-danove-priznani-2026)
  Přehled pro daňové přiznání, zrušení limitu 40 mil. Kč od 2026. Použít pro: praktické daňové otázky.
- [BrokerChooser – brokeři v ČR 2026](https://brokerchooser.com/cs/czech-republic)
  Srovnání brokerů dostupných Čechům (poplatky, měnové konverze). Použít pro: výběr brokera. Pozor: jde o srovnávač s affiliate modelem; ověřit na ceníku brokera.
- [ib_async (GitHub README)](https://github.com/ib-api-reloaded/ib_async)
  Aktuální Python knihovna pro Interactive Brokers (nástupce ib_insync). Paper TWS port 7497, live 7496. Použít pro: první skript s paper účtem.
- [IBKR Campus – Paper trading / API lekce](https://www.interactivebrokers.com/campus/trading-lessons/python-placing-orders)
  Oficiální výuka od brokera. Použít pro: zadávání objednávek z Pythonu.
- [vectorbt – oficiální zdroje](https://vectorbt.dev/getting-started/resources/)
  Rychlý backtesting v Pythonu. Použít pro: první backtest a walk-forward test.

- [Chague, De-Losso, Giovannetti – Day Trading for a Living? (SSRN)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101)
  Studie brazilských day traderů (futures): 97 % těch, kdo vydrželi přes 300 dní, byli ve ztrátě. Použít pro: realistická očekávání u denního obchodování. Jiný trh než akcie; jiné studie (např. Tchaj-wan) ukazují lepší podíl ziskových, ověřit v původním textu.

- [Trading 212 Public API – equity orders](https://docs.trading212.com/api/equity-orders)
  Oficiální dokumentace s demo prostředím. Použít pro: záložní variantu k IBKR. Dostupnost pro ČR ověřit.
- [Alpaca – Market Data API](https://docs.alpaca.markets/docs/market-data)
  Free plán = data z IEX, paper zdarma. Použít pro: rychlé paper testy na US akciích.
- [IBKR – ceník akcií](https://www.interactivebrokers.com/en/pricing/commissions-stocks.php)
  Fixed vs. tiered; Lite jen pro rezidenty USA/SG. Použít pro: odhad nákladů backtestu (české sazby ověřit).

- [IBKR – About Paper Trading Accounts](https://www.ibkrguides.com/clientportal/aboutpapertradingaccounts.htm)
  Paper účet vyžaduje financovaný ostrý účet. Použít pro: rozhodnutí, zda IBKR vůbec.
- [IBKR Campus – Installing & Configuring TWS for the API](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/)
  Nastavení API v TWS (Read-Only blokuje příkazy, porty). Použít pro: až bude IBKR účet.
- [Alpaca – availability outside the US](https://alpaca.markets/support/is-alpaca-available-outside-the-us)
  Paper-only účet zdarma s e-mailem. Použít pro: cvičení API bez peněz.

- [Moskowitz, Ooi, Pedersen – Time Series Momentum (SSRN)](https://papers.ssrn.com/abstract=2089463)
  Základní práce o absolutním momentu (futures). Použít pro: momentum; protiváha: Huang a kol. 2020, JFE.
- [Daniel, Moskowitz – Momentum Crashes (NBER)](https://www.nber.org/papers/w20439)
  Prudké ztráty momentum strategií. Použít pro: rizika.
- [McLean, Pontiff – Does Academic Research Destroy Stock Return Predictability?](https://www.gwern.net/doc/economics/2016-mclean.pdf)
  Slábnutí výhod po publikaci. Použít pro: očekávání.
- [ČNB – otázky a odpovědi k PRIIPs](https://www.cnb.cz/cs/dohled-financni-trh/legislativni-zakladna/stanoviska-k-regulaci-financniho-trhu/RS2018-12) a [justETF – americké ETF](https://www.justetf.com/news/etf/us-domiciled-etfs.html)
  Proč retail v EU obvykle nekoupí americké ETF. Použít pro: výběr titulů pro reálný nákup.

- [XTB – tabulka poplatků 20. 10. 2026](https://xas-new-cdn.xtb.com/file/0104/83/8296ba49-5b1a-4add-83cf-26ddcd32e4ac/tabulkapoplatkuaprovizi20102026.pdf), [Trading 212 – poplatky Invest](https://helpcentre.trading212.com/hc/en-us/articles/11471996799517-What-are-the-fees-in-the-Invest-ISAs-and-SIPP), [Fio – ceník](https://www.fio.cz/docs/cz/C_zaklad_260216.pdf), [IBKR – evropské akcie](https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php)
  Primární ceníky (IBKR jen z výtahu vyhledávače). Použít pro: náklady backtestu.
- [Trading 212 – dokumentace API](https://docs.trading212.com/api)
  Beta, demo i live. Použít pro: případný skript u evropského brokera.
- [justETF](https://www.justetf.com/en/etf-profile.html?isin=IE00B5BMR087)
  Profily UCITS ETF podle ISIN (TER, burzy). Použít pro: hledání obdob.
- [justETF Academy – What is an ETF?](https://www.justetf.com/en/academy/what-is-an-etf.html)
  Základní vysvětlení pro začátečníky: fond + index + obchodování na burze. Ověřeno 29. 11. 2026. Použít pro: lekci 11 (co je ETF).
- [justETF Academy – Make the right ETF selection](https://www.justetf.com/en/academy/make-the-right-etf-selection.html)
  3 kroky výběru (třída aktiv → index → fond) a kritéria: TER, velikost fondu, stáří, tracking difference, trading costs. Ověřeno 29. 11. 2026. Použít pro: lekci 10 (výběr jednoho titulu). Pozor: text je psaný pro britského investora; daňové pasáže na ČR neplatí.
- [justETF Academy – 3 types of ETFs every investor should know about](https://justetf.com/en/academy/3-types-of-etfs.html)
  1. 11. 2024, úroveň beginner. Rozděluje ETF na akciové, dluhopisové a komoditní (ETC); akciové dál na geografické, odvětvové, smart beta / faktorové a tematické. Vysvětluje dluhopis jako půjčku a měnový vliv u komodit. Ověřeno 29. 11. 2026. Použít pro: lekci 17 a referenci `druhy-etf.html`. Pozor: text je investičně laděný, české daňové pasáže se na něj neváží.
- [Lo a MacKinlay – When are Contrarian Profits Due to Stock Market Overreaction? (MIT, 1990)](https://web.mit.edu/Alo/www/Papers/lo-mackinlay-90b.html)
  Klasická práce o cross-autocorrelations: výnosy velkých firem částečně předbíhají výnosy malých, což vysvětluje část kontrariánských zisků. Abstract ověřen 29. 11. 2026. Použít pro: lekci 12 (lead–lag). Pozor: týká se portfolií podle velikosti na americkém trhu, ne dvou konkrétních ETF; náš výsledek jej nepotvrzuje ani nevyvrací.
- [Tetlock – Giving Content to Investor Sentiment: The Role of Media in the Stock Market (RePEc, 2007)](https://ideas.repec.org/a/bla/jfinan/v62y2007i3p1139-1168.html)
  Denní text sloupku Abreast of the Market v WSJ; vysoký pesimismus předpovídal tlak na ceny a následný návrat k fundamentům, extrémní nálada i vysoký objem obchodů. Abstract ověřen 29. 11. 2026. Použít pro: lekci 15 (sociální nálada). Pozor: studie používá dlouhou historii a pevné skóre slov, ne otázku položenou AI.
- [Eurostat – Use of artificial intelligence in enterprises](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises)
  Oficiální časová řada adopce AI ve firmách (dataset `isoc_eb_ai`). Ověřeno 29. 11. 2026: EU firmy s 10+ zaměstnanci používaly AI v roce 2023 nad 8 %, 2024 13,48 %, 2025 19,95 % (+6,47 procentního bodu). Data čerpána v prosinci 2025, šetření proběhlo v prvních měsících 2025 – tedy se zpožděním publikace. Použít pro: hypotézu adopce AI (LR-0022). Zásadní omezení: jen 3 roční body, na test ceny ETF nestačí.
- [S&P Dow Jones Indices – S&P U.S. Indices Methodology](https://spglobal.com/spdji/en/methodology/article/sp-us-indices-methodology)
  Oficiální metodika: S&P 500 měří velké americké firmy, 500 konstituentů; vážení podle tržní kapitalizace (ověřeno v brochuře indexu). Ověřeno 29. 11. 2026. Použít pro: lekci 18 (výběr indexu pro první graf).
- [BLS – Schedule of Releases for the Consumer Price Index](https://data.bls.gov/schedule/news_release/cpi.htm)
  Oficiální harmonogram zveřejnění CPI. Konkrétně: data za říjen 2026 vyšla 10. 11. 2026 v 8:30, listopad 2026 má vyjít 10. 12. 2026, prosinec 2026 13. 1. 2027, září 2027 14. 10. 2027. Ověřeno 29. a 30. 11. 2026. Zveřejnění je vždy kolem 10.–14. dne následujícího měsíce, proto v kódu používáme opatrný posun měsíc + 15 dní. Použít pro: lekci 18 a lekci 26 (datum zveřejnění v uzlu inflace).
- [FRED – Consumer Price Index for All Urban Consumers (CPIAUCSL)](https://fred.stlouisfed.org/series/CPIAUCSL)
  Měsíční index cen (BLS), 1982–84 = 100, od 1947. CSV bez klíče na `https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL`. Ověřeno 30. 11. 2026: 957 hodnot 1947-01-01 → 2026-10-01, poslední hodnota 337,476. Datum v souboru je první den měsíce, ne den vydání; data podléhají revizím. Použít pro: lekci 26 a `code/inflace_sazba.py`.
- [U.S. Department of the Treasury – Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2026)
  Oficiální denní výnosy státních půjček, sloupec 10 Yr; historické CSV archivy od roku 1990. Ověřeno 29. 11. 2026. Použít pro: lekci 18 (uzel úroková sazba).
- [FRED – 10-Year Treasury Constant Maturity Rate (DGS10)](https://fred.stlouisfed.org/series/DGS10)
  Pobočka Federal Reserve Bank of St. Louis; denní řada od 1962, CSV bez API klíče na `https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10`. Chybějící dny jsou označeny tečkou. Ověřeno 29. 11. 2026: stážení funguje i z Pythonu přes `requests` (certifikáty přes certifi), poslední hodnota 25. 11. 2026 = 4,85 %. Použít pro: lekci 19 a `code/18_data.py`. Pozor: sazba se zveřejňuje až po uzávěrce, v backtestu ji proto posouváme o den.
- [Columbia Mailman – Path Analysis](https://publichealth.columbia.edu/research/population-health-methods/path-analysis)
  Přehledná vysvětlující stránka: path analysis je předchůdce a podmnožina SEM, je theory-driven, rozkládá přímé, nepřímé a zdánlivé (ze společné příčiny) efekty. Klíčová věta: path modely vycházejí z korelací, **nemohou dokázat kauzalitu ani určit směr efektu**; shoda modelu s daty neznamená ověření hypotézy. Předpoklady: linearita, žádné zpětné vazby, žádné chyby měření, všechny relevantní proměnné v modelu. Ověřeno 29. 11. 2026. Použít pro: otázku uživatele o SEM (LR-0028).
- [Pearl – The Causal Foundations of Structural Equation Modeling (UCLA, 2021)](http://ftp.cs.ucla.edu/pub/stat_ser/r370.pdf)
  Rozlišuje statistickou SEM a kauzální SCM; kauzální předpoklady nelze určit z joint distribuce pozorovaných proměnných. Abstrakt ověřen přes vyhledávání 29. 11. 2026 (PDF nelze načíst přímo). Použít pro: rozlišení SEM vs. SCM.
- [Federal Reserve – Meeting calendars and information (všechny roky)](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm?view=all)
  Oficiální kalendář jednání FOMC pro roky 2021–2027. Datum prohlášení lze číst z názvu odkazu `monetaryYYYYMMDDa.htm` (např. 28. 1. 2026). Ověřeno 29. 11. 2026: 48 datumů, stažení přes `requests` funguje. Použít pro: lekci 20 a `code/zasahy.py`.
- [Federal Reserve – Historical Materials by Year](https://www.federalreserve.gov/monetarypolicy/fomc_historical_year.htm)
  Vstup na roční stránky `fomchistorical2016.htm` ... `fomchistorical2020.htm`; stejný vzor odkazů na prohlášení. Ověřeno 29. 11. 2026: dohromady 93 jedinečných datumů 2016–2026. Použít pro: lekci 20 (starší roky).
- [Federal Reserve – příklady prohlášení](https://www.federalreserve.gov/newsevents/pressreleases/monetary20161214a.htm)
  Ověření času zveřejnění: 14. 12. 2016 i 28. 1. 2026 mají „For release at 2:00 p.m. EST"; mimořádné jednání [3. 3. 2020](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm) mělo 10:00. Použít pro: lekci 20 (reakce po události, ne předpověď).
- [FRED – Federal Funds Target Range Upper Limit (DFEDTARU)](https://fred.stlouisfed.org/series/DFEDTARU)
  Horní hranice cílového pásma, denní řada od 2008. CSV bez klíče přes `https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFEDTARU`. Ověřeno 30. 11. 2026: 22. 6. 2022 má 1,00 a 23. 6. 2022 už 1,75 – změna je tedy zaznamenána **až dnem účinnosti**, den po oznámení; v analýze ji posouváme zpět. Použít pro: lekci 21 (skutečné rozhodnutí Fedu).
- [FRED – 2-Year Treasury Constant Maturity Rate (DGS2)](https://fred.stlouisfed.org/series/DGS2)
  Denní výnos dvouleté státní půjčky, citlivější na měnovou politiku než DGS10. Ověřeno 30. 11. 2026 stažením přes `requests`. Použít pro: lekci 21 (proxy přehodnocení očekávání; pouze tržní reakce, ne nezávislý údaj o očekávání).
- [FRED – Corporate Profits with IVA and CCAdj (CPROFIT)](https://fred.stlouisfed.org/series/CPROFIT)
  Čtvrtletní zisky amerických firem od BEA; jednotka mld USD, sezónně očištěné a **přepočtené na rok**. CSV bez klíče na `https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPROFIT`. Ověřeno 30. 11. 2026: 319 hodnot 1947-01-01 → 2026-07-01, Q3 2026 = 4 915,491, stránka uvádí update 25. 11. 2026 a další vydání 23. 12. 2026. FRED výslovně říká, že data podléhají revizím. Použít pro: lekci 24 a `code/zisky.py`. Pozor: pokrývá celou americkou ekonomiku, ne jen konstituenty S&P 500; stažená historie obsahuje pozdější opravy.
- [BEA – Release Schedule (full a 2025)](https://www.bea.gov/news/schedule/full)
  Oficiální harmonogram zveřejnění. Ověřeno 30. 11. 2026: zisky firem Q4 2025 vyšly 9. 4. 2026, Q1 2026 28. 5. 2026, Q2 2026 26. 8. 2026, Q3 2026 25. 11. 2026; v roce 2025 to bylo 27. 3. (Q4 2024), 29. 5. (Q1), 28. 8. (Q2), 23. 12. (Q3). Použít pro: lekci 24 (kontrola posunu data zveřejnění). Způsob, jakým se datum v řadě FRED liší od data vydání, je důvod pro konzervativní posun o 7 měsíců od začátku čtvrtletí. Strojově čitelný JSON odkazuje na API s registrací, neověřeno bez klíče.

## Wisdom (Communities)

_(zatím nehledáno – doplnit po prvním backtestu; kandidáti: r/algotrading, české investiční fórum)_

## Gaps

- Ceníky ověřeny u XTB, Trading 212, Fio (29. 11. 2026). Chybí: IBKR přímo, směna měny u IBKR a Fia, spready, Portu, dostupnost titulů a zlomků.
- Kvalitní kniha/kurz o backtestingu a overfittingu (kandidát: López de Prado – Advances in Financial Machine Learning; ověřit).
- Zdroj pro zdanění zahraničních dividend (srážková daň, formulář W-8BEN) – ověřit.
