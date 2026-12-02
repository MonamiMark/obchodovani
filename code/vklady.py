"""Pravidelné vklady s brzdou nad dlouhodobým trendem (LR-0048).

Spuštění: python code/vklady.py
Stáhne měsíční ^GSPC, SPY (Yahoo) a TB3MS (FRED). Protokol: learning-records/0048-pravidelne-vklady-s-brzdou.md
"""
import io

import numpy as np
import pandas as pd
import requests
import yfinance as yf

VKLAD = 1000.0
OKNO = 600  # 50 let po měsících


def odchylka_od_trendu(cena, okno=OKNO):
    """cena / trend - 1; trend = přímka proložená log(cena) za posledních `okno` měsíců včetně daného."""
    logc = np.log(cena.to_numpy(dtype=float))
    x = np.arange(okno)
    vysledek = np.full(len(logc), np.nan)
    for i in range(okno - 1, len(logc)):
        sklon, posun = np.polyfit(x, logc[i - okno + 1 : i + 1], 1)
        trend = posun + sklon * (okno - 1)
        vysledek[i] = np.exp(logc[i] - trend) - 1
    return pd.Series(vysledek, index=cena.index)


def nakup_podle_odchylky(odchylka, vklad=VKLAD):
    """Kolik z vkladu jde do nákupu (zbytek do rezervy)."""
    if odchylka > 0.20:
        return vklad * 0.5
    if odchylka > 0.10:
        return vklad * 0.75
    return vklad


def simuluj(cena, odchylka, urok_mesicni, brzda=True, vklad=VKLAD):
    """Měsíc po měsíci. Signál z odchylky předchozího měsíce, nákup na závěru aktuálního.

    urok_mesicni: úrok rezervy za měsíc (např. 0.004), Series se stejným indexem.
    Vrací tabulku s nákupem, kusy, rezervou a majetkem.
    """
    signal = odchylka.shift(1)
    kusy = rezerva = dil = 0.0
    zbyva = 0
    radky = []
    for datum in cena.index:
        rezerva *= 1 + urok_mesicni.loc[datum]
        d = signal.loc[datum]
        if brzda and not pd.isna(d):
            nakup = nakup_podle_odchylky(d, vklad)
            rezerva += vklad - nakup
            if d < -0.10 and rezerva > 0 and zbyva == 0:
                dil, zbyva = rezerva / 6, 6
            if zbyva > 0:
                extra = min(dil, rezerva)
                nakup += extra
                rezerva -= extra
                zbyva -= 1
        else:
            nakup = vklad
        kusy += nakup / cena.loc[datum]
        radky.append((datum, nakup, kusy, rezerva, kusy * cena.loc[datum] + rezerva))
    return pd.DataFrame(radky, columns=["datum", "nakup", "kusy", "rezerva", "majetek"]).set_index("datum")


def mesicni(ticker):
    # denní data (měsíční řada ^GSPC na Yahoo začíná až 1985) -> poslední závěr v měsíci
    df = yf.download(ticker, period="max", interval="1d", auto_adjust=True, progress=False)
    df.columns = df.columns.get_level_values(0)
    cena = df["Close"].dropna()
    cena = cena.groupby(cena.index.to_period("M")).last()
    dnes = pd.Timestamp.today().to_period("M")
    return cena[cena.index < dnes]  # jen dokončené měsíce


def tb3ms():
    r = requests.get("https://fred.stlouisfed.org/graph/fredgraph.csv?id=TB3MS", timeout=30)
    s = pd.read_csv(io.StringIO(r.text), index_col=0, parse_dates=True).iloc[:, 0]
    s = pd.to_numeric(s, errors="coerce")
    s.index = s.index.to_period("M")
    return s / 100 / 12


def porovnej(cena, odchylka, urok):
    a = simuluj(cena, odchylka, urok, brzda=False)
    b = simuluj(cena, odchylka, urok, brzda=True)
    return a, b


def report(nazev, cena, odchylka, urok_tb):
    print(f"\n=== {nazev}: {cena.index[0]} až {cena.index[-1]} ({len(cena)} měsíců) ===")
    for popis, urok in [("rezerva bez úroku", pd.Series(0.0, index=cena.index)),
                        ("rezerva s úrokem TB3MS", urok_tb.reindex(cena.index).ffill().shift(1).fillna(0))]:
        a, b = porovnej(cena, odchylka, urok)
        rozdil = b["majetek"].iloc[-1] / a["majetek"].iloc[-1] - 1
        mesice_s_brzdou = int((b["nakup"] < VKLAD - 1e-9).sum())
        print(f"{popis}: vloženo {VKLAD * len(cena):,.0f}; pravidelný {a['majetek'].iloc[-1]:,.0f}; "
              f"s brzdou {b['majetek'].iloc[-1]:,.0f} ({rozdil:+.2%}); "
              f"měsíců s nižším nákupem {mesice_s_brzdou}; největší rezerva {b['rezerva'].max():,.0f}")
    return


def useky(cena, odchylka, urok_tb, delka_let=20):
    print(f"\n--- {delka_let}leté úseky od ledna ---")
    for popis, urok_cely in [("bez úroku", pd.Series(0.0, index=cena.index)),
                             ("s úrokem", urok_tb.reindex(cena.index).ffill().shift(1).fillna(0))]:
        rozdily = []
        rok = cena.index[0].year
        while True:
            od, do = pd.Period(f"{rok}-01", "M"), pd.Period(f"{rok + delka_let - 1}-12", "M")
            if do > cena.index[-1]:
                break
            if od >= cena.index[0]:
                c = cena[od:do]
                a, b = porovnej(c, odchylka, urok_cely[od:do])
                rozdily.append((rok, b["majetek"].iloc[-1] / a["majetek"].iloc[-1] - 1))
            rok += 1
        r = pd.Series(dict(rozdily))
        print(f"{popis}: úseků {len(r)}, brzda výš v {int((r > 0).sum())}, "
              f"medián {r.median():+.2%}, nejhorší {r.min():+.2%} ({r.idxmin()}), nejlepší {r.max():+.2%} ({r.idxmax()})")


def main():
    gspc = mesicni("^GSPC")
    spy = mesicni("SPY")
    urok = tb3ms()
    odch = odchylka_od_trendu(gspc)
    hodnoceno = gspc[gspc.index >= pd.Period("1978-01", "M")]
    report("S&P 500 (index bez dividend)", hodnoceno, odch, urok)
    useky(hodnoceno, odch, urok)
    print(f"^GSPC od {gspc.index[0]}")
    spy_c = spy[spy.index > spy.index[0]]  # první měsíc SPY je neúplný
    report("SPY s dividendami, signál z ^GSPC", spy_c, odch.reindex(spy_c.index), urok)
    posledni = odch.dropna()
    print(f"\nOdchylka od 50letého trendu za {posledni.index[-1]}: {posledni.iloc[-1]:+.1%}")


if __name__ == "__main__":
    main()
