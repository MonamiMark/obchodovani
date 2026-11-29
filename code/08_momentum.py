"""Lekce 8: momentum - každý měsíc držím ETF, které za posledních L měsíců vyrostlo nejvíc.

Pravidlo: na konci měsíce seřadím ETF podle výnosu za L měsíců, koupím TOP nejlepších a držím je další měsíc.
Varianta "filtr": ETF se záporným výnosem nekupuji, jeho díl zůstane v hotovosti (výnos 0).
Poctivost: rozhodnutí platí až od dalšího měsíce, náklad z každé koupené i prodané částky,
L / TOP / filtr se vybírají jen na 1. polovině dat.

Spuštění: code\\.venv\\Scripts\\python code\\08_momentum.py [NAKLAD] [VYNECHAT_TICKER]
Příklad:  code\\.venv\\Scripts\\python code\\08_momentum.py 0.001
          code\\.venv\\Scripts\\python code\\08_momentum.py 0.001 QQQ
Data (Yahoo Finance, jen na učení) se stáhnou jednou do code\\data\\momentum.csv.
"""
import sys
from pathlib import Path

import pandas as pd

TICKERY = ["SPY", "QQQ", "EFA", "EEM", "TLT", "GLD"]  # USA, Nasdaq, vyspělé mimo USA, rozvíjející se, dluhopisy, zlato
NAKLAD = float(sys.argv[1]) if len(sys.argv) > 1 else 0.001
VYNECHAT = sys.argv[2] if len(sys.argv) > 2 else None
KAPITAL, LIMIT, DAN = 10_000, 100_000, 0.15

soubor = Path(__file__).parent / "data" / "momentum.csv"
if not soubor.exists():
    import yfinance as yf

    stazeno = yf.download(TICKERY, period="20y", interval="1d", auto_adjust=True, progress=False)
    soubor.parent.mkdir(exist_ok=True)
    stazeno["Close"].to_csv(soubor)

denni = pd.read_csv(soubor, index_col=0, parse_dates=True)[TICKERY].dropna()
if VYNECHAT:
    denni = denni.drop(columns=VYNECHAT)
mesicni = denni.resample("ME").last()                 # poslední cena každého měsíce
if denni.index[-1] < mesicni.index[-1] - pd.offsets.BDay(1):
    mesicni = mesicni.iloc[:-1]                       # neúplný poslední měsíc zahodím
ret = mesicni.pct_change()


def vahy(l, top, filtr):
    """Tabulka: kolik peněz (0 až 1) je v daném měsíci v každém ETF."""
    skore = mesicni.pct_change(l)                     # výnos za posledních l měsíců
    poradi = skore.rank(axis=1, ascending=False)      # 1 = nejlepší v daném měsíci
    vyber = poradi <= top
    if filtr:
        vyber = vyber & (skore > 0)
    return (vyber.astype(int) / top).shift(1).fillna(0)  # platí až od dalšího měsíce


def vynosy(l, top, filtr):
    w = vahy(l, top, filtr)
    obrat = w.diff().abs().sum(axis=1)                # prodané + koupené části portfolia
    return (w * ret).sum(axis=1) - obrat * NAKLAD


def cagr(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


def maxdd(r):
    eq = (1 + r).cumprod()
    return (eq / eq.cummax().clip(lower=1) - 1).min()


KOMBINACE = [(l, top, filtr) for l in [1, 3, 6, 9, 12] for top in [1, 2] for filtr in [False, True]]
start = 13                                            # prvních 12 měsíců nemá signál, všichni začínají stejně
pul = start + (len(ret) - start) // 2
ladeni, nevidena = slice(start, pul), slice(pul, None)

spy = ret["SPY"] if "SPY" in ret else ret.iloc[:, 0]
rovnomerne = ret.mean(axis=1)                         # všechna ETF stejným dílem (náklady srovnávání ignoruji)

print(f"ETF: {', '.join(ret.columns)} | náklad {NAKLAD:.2%}")
print(f"ladění:   {ret.index[start]:%m/%Y} až {ret.index[pul - 1]:%m/%Y}")
print(f"nevidená: {ret.index[pul]:%m/%Y} až {ret.index[-1]:%m/%Y}\n")
print(f"{'L':>3} {'TOP':>3} {'filtr':>5} | {'ladění':>7} | {'nevidená':>8}")
tab = {}
for k in KOMBINACE:
    r = vynosy(*k)
    tab[k] = (cagr(r.iloc[ladeni]), cagr(r.iloc[nevidena]))
    print(f"{k[0]:>3} {k[1]:>3} {'ano' if k[2] else 'ne':>5} | {tab[k][0]:>7.1%} | {tab[k][1]:>8.1%}")

nej = max(KOMBINACE, key=lambda k: tab[k][0])         # výběr JEN podle ladění
r = vynosy(*nej)
print(f"\nVybráno na ladění: L={nej[0]}, TOP={nej[1]}, filtr={'ano' if nej[2] else 'ne'}")
print(f"{'':>22} | {'ladění':>7} | {'nevidená':>8} | {'max propad (nevidená)':>21}")
for jmeno, x in [("strategie", r), ("kup a drž SPY", spy), ("všechna ETF stejně", rovnomerne)]:
    print(f"{jmeno:>22} | {cagr(x.iloc[ladeni]):>7.1%} | {cagr(x.iloc[nevidena]):>8.1%} | {maxdd(x.iloc[nevidena]):>21.1%}")

porazi = sum(v[1] > cagr(spy.iloc[nevidena]) for v in tab.values())
porazi_ew = sum(v[1] > cagr(rovnomerne.iloc[nevidena]) for v in tab.values())
median = pd.Series([v[1] for v in tab.values()]).median()
print(f"\nNa nevidené části: medián {len(tab)} variant {median:.1%}; "
      f"SPY porazilo {porazi}, rovnoměrné portfolio {porazi_ew} variant.")

# --- zjednodušená daň na nevidené části (celé roky) ---
w = vahy(*nej)
n = r.iloc[nevidena]
hodnota = KAPITAL * (1 + n).cumprod()
hodnota_pred = hodnota.shift(1).fillna(KAPITAL)       # hodnota na začátku měsíce
prodany_dil = (-w.diff()).clip(lower=0).sum(axis=1).iloc[nevidena]  # kolik portfolia jsem prodal
rok_prodeje = (n.index - pd.offsets.MonthEnd(1)).year  # prodává se na konci předchozího měsíce
prijmy = (hodnota_pred * prodany_dil).groupby(rok_prodeje).sum()
zisk = (hodnota - hodnota_pred).groupby(n.index.year).sum()
mesicu = n.groupby(n.index.year).size()
print(f"\nZjednodušená daň (kapitál {KAPITAL} Kč na začátku nevidené části, limit {LIMIT} Kč):")
print(f"{'rok':>5} | {'zisk Kč':>8} | {'příjmy z prodejů Kč':>20} | {'daň Kč':>7}")
for rok in zisk.index[mesicu == 12]:
    dan = DAN * zisk[rok] if (prijmy[rok] > LIMIT and zisk[rok] > 0) else 0
    print(f"{rok:>5} | {zisk[rok]:>8.0f} | {prijmy[rok]:>20.0f} | {dan:>7.0f}")

obchodu = (w.diff().abs() > 0).sum(axis=1).iloc[nevidena].sum() / (len(n) / 12)
print(f"\nPříkazů za rok (nevidená): {obchodu:.1f}")
for poplatek in [25, 75]:
    print(f"  pevný poplatek {poplatek} Kč za příkaz = {obchodu * poplatek:.0f} Kč ročně "
          f"= {obchodu * poplatek / KAPITAL:.1%} z {KAPITAL} Kč")
print(f"\nPoslední signál ({mesicni.index[-1]:%m/%Y}) - jen ukázka, ne doporučení:")
print(mesicni.pct_change(nej[0]).iloc[-1].sort_values(ascending=False).map("{:+.1%}".format).to_string())
