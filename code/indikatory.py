"""Lekce 29: sada technických indikátorů a jejich výdělek v čase.

Každý indikátor je funkce ceny/minulosti -> signál 0 nebo 1.
Signál 1 znamená: "drž SPY další den". Signál 0: "buď mimo".

Výdělek indikátoru = signál_dnes * výnos_zítra.
Skóre = součet výdělků za posledních N dní (rolling okno).
"""
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).parent / "data"
NAZVY = [
    "sma20", "sma50", "sma20_50", "mom10", "mom20",
    "rsi50", "rsi30", "bb_nizko", "bb_vysoko", "vol_klid",
]


def sma(close, n):
    return close.rolling(n).mean()


def rsi(close, n=14):
    """Jednoduché RSI: průměrný zisk/ztráta za n dní."""
    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(n).mean()
    avg_loss = loss.rolling(n).mean()
    rs = avg_gain / avg_loss
    hodnota = 100 - 100 / (1 + rs)
    # když není ztráta, RS je nekonečno -> RSI 100; když není zisk ani ztráta, RSI 50
    hodnota = hodnota.where(avg_loss != 0, 100.0)
    hodnota = hodnota.where(~((avg_gain == 0) & (avg_loss == 0)), 50.0)
    return hodnota


def _bool_na(podminka, platne):
    s = podminka.astype(float).where(platne)
    return s


def signaly(df):
    """Vrátí 10 signálů (0/1, nebo NaN když nejde spočítat)."""
    close = df["Close"]
    s20 = sma(close, 20)
    s50 = sma(close, 50)
    std20 = close.rolling(20).std()
    r14 = rsi(close, 14)
    mom10 = (close / close.shift(10) - 1) * 100
    mom20 = (close / close.shift(20) - 1) * 100

    out = pd.DataFrame(index=df.index)
    out["sma20"] = _bool_na(close > s20, s20.notna())
    out["sma50"] = _bool_na(close > s50, s50.notna())
    out["sma20_50"] = _bool_na(s20 > s50, s20.notna() & s50.notna())
    out["mom10"] = _bool_na(mom10 > 0, mom10.notna())
    out["mom20"] = _bool_na(mom20 > 0, mom20.notna())
    out["rsi50"] = _bool_na(r14 > 50, r14.notna())
    out["rsi30"] = _bool_na(r14 < 30, r14.notna())
    out["bb_nizko"] = _bool_na(close < s20 - 2 * std20, s20.notna() & std20.notna())
    out["bb_vysoko"] = _bool_na(close > s20 + 2 * std20, s20.notna() & std20.notna())
    out["vol_klid"] = _bool_na(std20 < std20.shift(5), std20.notna() & std20.shift(5).notna())
    return out[NAZVY]


def vydelky(df):
    """Přidá denní výnos, výnos zítra a výdělek každého indikátoru."""
    t = df.copy()
    sig = signaly(t)
    for sl in NAZVY:
        t[sl] = sig[sl]
    t["vysledek"] = (t["Close"] / t["Close"].shift(1) - 1) * 100
    t["vysledek_pot"] = t["vysledek"].shift(-1)
    for sl in NAZVY:
        t[f"v_{sl}"] = t[sl] * t["vysledek_pot"]
    t["rok"] = t.index.year
    return t


def skore(v, okno=20):
    """Rolling součet výdělků za posledních `okno` dní (jen známé, ne budoucí)."""
    nazvy = [c.removeprefix("v_") for c in v.columns if c.startswith("v_")]
    s = pd.DataFrame(index=v.index)
    for sl in nazvy:
        s[f"s_{sl}"] = v[f"v_{sl}"].shift(1).rolling(okno).sum()
    return s


def aplikuj_vyber(v, s, top=1, pouze_kladne=False):
    """Pro každý den vybere top indikátory podle skóre a vrátí jejich průměrný výdělek."""
    nazvy = [c.removeprefix("s_") for c in s.columns if c.startswith("s_")]
    out = []
    for i in range(len(v)):
        kandidati = []
        for n in nazvy:
            sc = s[f"s_{n}"].iloc[i]
            vy = v[f"v_{n}"].iloc[i]
            if pd.notna(sc) and pd.notna(vy):
                if (not pouze_kladne) or sc > 0:
                    kandidati.append((sc, vy))
        if not kandidati:
            out.append(0.0 if pouze_kladne else float("nan"))
            continue
        kandidati.sort(key=lambda x: x[0], reverse=True)
        vybrane = kandidati[:top]
        out.append(sum(x[1] for x in vybrane) / len(vybrane))
    return pd.Series(out, index=v.index)


def _uloz_graf(s, cesta):
    """Jednoduchý SVG graf 10 křivek skóre v čase."""
    sloupce = [c for c in s.columns if c.startswith("s_")]
    data = s[sloupce].dropna(how="all")
    if data.empty:
        return
    # zřeď na cca 500 bodů
    krok = max(1, len(data) // 500)
    data = data.iloc[::krok]
    vals = data.values.astype(float)
    vmin, vmax = float(np.nanmin(vals)), float(np.nanmax(vals))
    if vmin == vmax:
        vmax = vmin + 1
    W, H, L, R, T, B = 1100, 520, 55, 20, 20, 40
    iw, ih = W - L - R, H - T - B

    def x(i):
        return L + i / max(1, len(data) - 1) * iw

    def y(v):
        return T + (1 - (v - vmin) / (vmax - vmin)) * ih

    barvy = [
        "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd",
        "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22", "#17becf",
    ]
    casti = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="11">',
        f'<rect width="100%" height="100%" fill="#fff"/>',
        f'<line x1="{L}" y1="{y(0):.1f}" x2="{W-R}" y2="{y(0):.1f}" stroke="#999" stroke-dasharray="4"/>',
    ]
    for sl, barva in zip(sloupce, barvy):
        body = []
        for i, val in enumerate(data[sl].values):
            if pd.notna(val):
                body.append(f"{x(i):.1f},{y(float(val)):.1f}")
        if body:
            casti.append(f'<polyline fill="none" stroke="{barva}" stroke-width="1.2" points="{" ".join(body)}"/>')
    for i, (sl, barva) in enumerate(zip(sloupce, barvy)):
        nazev = sl.removeprefix("s_")
        xx = L + (i % 5) * 210
        yy = H - 18 + (i // 5) * 14
        casti.append(f'<rect x="{xx}" y="{yy-9}" width="10" height="10" fill="{barva}"/>')
        casti.append(f'<text x="{xx+14}" y="{yy}" fill="#222">{nazev}</text>')
    casti.append(f'<text x="{L}" y="{T+10}" fill="#555">max {vmax:.2f}%</text>')
    casti.append(f'<text x="{L}" y="{H-B-5}" fill="#555">min {vmin:.2f}%</text>')
    casti.append("</svg>")
    cesta.write_text("\n".join(casti), encoding="utf-8")


def main(ticker="SPY", okno_skore=20):
    print(f"1) 10 indikátorů na {ticker}, denní signál 0/1, výdělek = signál * výnos dalšího dne.")
    df = pd.read_csv(DATA / f"{ticker}.csv", index_col=0, parse_dates=True)
    v = vydelky(df)
    s = skore(v, okno=okno_skore)
    print(f"   data: {df.index.min().date()} -> {df.index.max().date()} | {len(df)} dni")

    pripona = "" if ticker == "SPY" else f"_{ticker}"
    pripona += "" if okno_skore == 20 else f"_w{okno_skore}"
    out_csv = DATA / f"indikatory_skore{pripona}.csv"
    s.join(v[["Close"]]).to_csv(out_csv)
    out_html = DATA / f"indikatory_skore{pripona}.html"
    _uloz_graf(s, out_html)
    print(f"   ulozeno: {out_csv}")
    print(f"   graf:    {out_html}")

    print("\n2) Průměrný denní výdělek indikátoru (v %, jen dny se signálem).")
    platne = v["vysledek_pot"].notna()
    for sl in NAZVY:
        m = platne & v[sl].notna()
        aktivni = m & (v[sl] == 1)
        vydelek = v.loc[aktivni, f"v_{sl}"].mean()
        print(f"   {sl:10s} | aktivni {int(aktivni.sum()):4d} dni | prumer {vydelek:+.4f}%")

    print(f"\n3) Strategie: vyber top 1/2/3 podle {okno_skore}denního skóre.")
    vzdy_nazev = f"vzdy {ticker}"
    vzdy = v.loc[platne, "vysledek_pot"]
    print(f"   {vzdy_nazev:18s} | prumer {vzdy.mean():+.4f}% | suma {vzdy.sum():+.2f}%")
    for top in [1, 2, 3]:
        vy = aplikuj_vyber(v, s, top=top)
        m = vy.notna() & platne
        print(f"   {'top '+str(top):18s} | prumer {vy[m].mean():+.4f}% | suma {vy[m].sum():+.2f}%")

    print("\n4) Kontrola na neviděné části >=2023.")
    mask_test = v.index >= pd.Timestamp("2023-01-01")
    vzdy_t = v.loc[platne & mask_test, "vysledek_pot"]
    print(f"   {vzdy_nazev:18s} | prumer {vzdy_t.mean():+.4f}% | suma {vzdy_t.sum():+.2f}%")
    for top in [1, 2, 3]:
        vy = aplikuj_vyber(v, s, top=top)
        m = vy.notna() & platne & mask_test
        print(f"   {'top '+str(top):18s} | prumer {vy[m].mean():+.4f}% | suma {vy[m].sum():+.2f}%")

    print(f"\n5) Pozor: výběr 'nejlepšího za {okno_skore} dní' je náchylný k přeučení.")
    print("   Hladká křivka skóre neznamená predikovatelnost; zkontroluj neviděnou část.")
    print("   Vyuka, ne investicni poradenstvi.")
