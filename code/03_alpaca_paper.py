"""Lekce 4: první kontakt s brokerem přes API - POUZE paper účet Alpaca.

Klíče se čtou z proměnných prostředí ALPACA_KEY a ALPACA_SECRET (NIKDY je nevkládej do kódu ani do chatu).
Klient je natvrdo paper=True, takže skript nemůže poslat reálný příkaz.

  code\\.venv\\Scripts\\python code\\03_alpaca_paper.py             # jen účet + data, žádný příkaz
  code\\.venv\\Scripts\\python code\\03_alpaca_paper.py --objednat   # navíc paper nákup 1 ks SPY
"""
import os
import sys
from datetime import datetime, timedelta, timezone

from alpaca.data.enums import DataFeed
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame
from alpaca.trading.client import TradingClient
from alpaca.trading.enums import OrderSide, TimeInForce
from alpaca.trading.requests import MarketOrderRequest

key, secret = os.environ.get("ALPACA_KEY"), os.environ.get("ALPACA_SECRET")
if not key or not secret:
    sys.exit("Nastav proměnné prostředí ALPACA_KEY a ALPACA_SECRET (paper klíče).")

trading = TradingClient(key, secret, paper=True)  # paper=True je pojistka
ucet = trading.get_account()
print(f"Účet: stav {ucet.status}, hotovost {ucet.cash} USD, kupní síla {ucet.buying_power} USD")

data = StockHistoricalDataClient(key, secret)
bary = data.get_stock_bars(
    StockBarsRequest(
        symbol_or_symbols="SPY",
        timeframe=TimeFrame.Day,
        start=datetime.now(timezone.utc) - timedelta(days=30),
        feed=DataFeed.IEX,  # free plán = data jen z burzy IEX
    )
).df
print(f"Staženo {len(bary)} denních svíček SPY, poslední zavírací cena {bary['close'].iloc[-1]:.2f}")

if "--objednat" in sys.argv:
    objednavka = trading.submit_order(
        MarketOrderRequest(symbol="SPY", qty=1, side=OrderSide.BUY, time_in_force=TimeInForce.DAY)
    )
    print(f"Paper příkaz odeslán: id {objednavka.id}, stav {objednavka.status}")
    print("Zkontroluj ho na dashboardu paper účtu; příkaz mimo obchodní hodiny počká na otevření trhu.")
else:
    print("Žádný příkaz nebyl odeslán (přidej --objednat pro paper nákup 1 ks).")
