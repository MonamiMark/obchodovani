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

## Wisdom (Communities)

_(zatím nehledáno – doplnit po prvním backtestu; kandidáti: r/algotrading, české investiční fórum)_

## Gaps

- Ceníky ověřeny u XTB, Trading 212, Fio (29. 11. 2026). Chybí: IBKR přímo, směna měny u IBKR a Fia, spready, Portu, dostupnost titulů a zlomků.
- Kvalitní kniha/kurz o backtestingu a overfittingu (kandidát: López de Prado – Advances in Financial Machine Learning; ověřit).
- Zdroj pro zdanění zahraničních dividend (srážková daň, formulář W-8BEN) – ověřit.
