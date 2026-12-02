"""Vstup po návratu k 9 EMA a 20 SMA na pětiminutových svíčkách."""
import pandas as pd

from pruraz_po_gapu import JADRO, ceny_syncster


NAKLAD = 0.001


def priprav_dny(ticker):
    denni, ceny = ceny_syncster(ticker)
    seance = ceny.between_time("09:30", "15:55").copy()
    seance["EMA"] = seance["Close"].ewm(span=9, adjust=False, min_periods=9).mean()
    seance["SMA"] = seance["Close"].rolling(20).mean()
    seance["Trend"] = (
        seance["EMA"].gt(seance["SMA"])
        & seance["EMA"].gt(seance["EMA"].shift(1))
        & seance["SMA"].gt(seance["SMA"].shift(1))
        & seance["Close"].gt(seance["EMA"])
    )
    seance["Navrat"] = seance["Low"].between(seance["SMA"], seance["EMA"])
    vcera = denni["Close"].shift(1)
    for datum, den in seance.groupby(seance.index.normalize().tz_localize(None)):
        if len(den) == 78:
            gap = den["Open"].iloc[0] / vcera.at[datum] - 1
            yield datum, gap, den


def obchod(den, signal, naklad):
    """První uskutečnitelný vstup, stop na minimu signální svíčky."""
    for cas, svicka in signal.iterrows():
        po_signalu = den.loc[cas + pd.Timedelta(minutes=5):]
        vstup = po_signalu["Open"].iloc[0]
        stop = svicka["Low"]
        if vstup <= stop:
            continue
        # Poslední svíčka už slouží jen k časovému výstupu na jejím otevření.
        zasahy = po_signalu.iloc[:-1].loc[lambda bary: bary["Low"].le(stop)]
        vystup = po_signalu["Open"].iloc[-1] if zasahy.empty else min(
            stop, zasahy["Open"].iloc[0],
        )
        return vystup * (1 - naklad) / (vstup * (1 + naklad)) - 1
    return None


def simulace(dny, naklad):
    vysledky = []
    for datum, gap, den in dny:
        nakup, trend = None, None
        if gap >= 0.03:
            rano = den.between_time("09:55", "11:55")
            trendove = rano.loc[rano["Trend"]]
            trend = obchod(den, trendove, naklad)
            nakup = obchod(den, trendove.loc[trendove["Navrat"]], naklad)
        vysledky.append((datum, nakup, trend, den["Open"].iloc[0], den["Close"].iloc[-1]))
    return pd.DataFrame(vysledky, columns=["Den", "Návrat", "Trend", "Open", "Close"]).set_index("Den")


def metriky(rady, od, do, naklad):
    prubehy = []
    for ticker, vysledek in rady.items():
        v = vysledek.loc[od:do]
        vynosy = v[["Návrat", "Trend"]]
        hodnoty = (1 + vynosy.fillna(0)).cumprod()
        hodnoty["Držet"] = v["Close"] / (v["Open"].iloc[0] * (1 + naklad))
        hodnoty.loc[hodnoty.index[-1], "Držet"] *= 1 - naklad
        prubehy.append(hodnoty)
        print(f"{ticker}: {vynosy['Návrat'].count()} návratů, {vynosy['Trend'].count()} trendových vstupů"
              f" | návrat {hodnoty['Návrat'].iloc[-1] - 1:+.2%}"
              f" | trend {hodnoty['Trend'].iloc[-1] - 1:+.2%}"
              f" | držet {hodnoty['Držet'].iloc[-1] - 1:+.2%}")
    ucet = sum(prubehy) / len(prubehy)
    for varianta in ucet:
        rada = ucet[varianta]
        propad = rada.div(rada.cummax().clip(lower=1)).sub(1).min()
        print(f"{varianta} | celkem {rada.iloc[-1] - 1:+.2%} | max. závěrečný propad {propad:.2%}")


def main():
    dny = {
        ticker: list(priprav_dny(ticker))
        for ticker in JADRO
    }
    spolecne = set.intersection(*[{datum for datum, _, _ in rada} for rada in dny.values()])
    for naklad in (NAKLAD, NAKLAD / 2, 0):
        rady = {
            ticker: simulace((zaznam for zaznam in rada if zaznam[0] in spolecne), naklad)
            for ticker, rada in dny.items()
        }
        for od, do in [("2016-01-01", "2022-12-31"), ("2023-01-01", "2026-10-23"),
                       ("2026-09-14", "2026-10-23")]:
            print(f"\n{od} až {do} | náklad na stranu {naklad:.2%}")
            metriky(rady, od, do, naklad)


if __name__ == "__main__":
    main()
