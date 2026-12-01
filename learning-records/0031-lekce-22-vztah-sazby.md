# Lekce 22: test hrany sazba → SPY

Status: active (navazuje na LR-0030; uživatel „Nechám to na tobě" – rozhodnutí jsem udělal sám)

Uživatel delegoval další krok. Rozhodl jsem se otestovat jednu hranu existujícího grafu dřív, než přidáme další uzly: hypotezu „vyšší sazba → nižší výnos SPY". Důvod: graf byl postaven, ale tvrzení nebylo nikdy změřeno; přidávat uzly na neotestovanou hranu by bylo stavění na písku.

## Co vzniklo
- `code/vztah.py` – `priprav` (včerejší změna sazby + číslo roku), `korelace(v, x, y, od, do)` s `dropna`, `rozdel(v, od)`, `po_rocich(v, x, y)`; `main()` vypisuje obě varianty na celých datech, na ladicí a nevidené části a po letech.
- `code/22_vztah.py` – číslovaný spouštěč.
- `code/test_22_vztah.py` – čtyři testy na tabulce x=[1,2,3,4], y=[1,3,2,4] (ručně spočtená korelace 0,8): posun a rok, korelace, včerejší den s `dropna`, rozdělení, po letech. Red (ModuleNotFoundError) → green ověřeno.
- `lessons/0022-vztah-sazby-a-spy.html`, aktualizován `code/README.md`.

## Výsledky (30. 11. 2026)
2494 dnů, 2016-11-29 → 2026-11-25; ladicí ≤2022 = 1522 dnů, nevidená ≥2023 = 972 dnů.
- stejný den: vše +0,108 (2493), ladění +0,189 (1521), nevidená −0,029 (972)
- včerejší den: vše −0,046 (2492), ladění −0,078 (1520), nevidená +0,007 (972)
- stejný den po letech: 2016 −0,076; 2017 +0,374; 2018 +0,354; 2019 +0,515; 2020 +0,472; 2021 +0,102; 2022 −0,175; 2023 −0,072; 2024 −0,071; 2025 +0,130; 2026 −0,157. Znaménko se čtyřikrát obrací.

Hypotéza očekávala záporné znaménko; současný den je v ladění kladný, v nevidené ~0. Mírný záporný náznak z včerejšího dne v ladicí části se v nevidené ztratil. Závěr: hrana není daty podložená, žádné obchodní pravidlo. Možné vysvětlení kladného znaménka je společná příčina (např. zisky firem táhnou sazby i akcie zároveň) – stále jen hypotéza.

## Důležité výhrady
- Korelace je symetrická, neumí orientovat šipku ani určit příčinu; +0,189 neznamená „sazba způsobuje růst SPY".
- Současný den je souběžný pohyb, ne predikce; včerejší den je jediná varianta, která by mohla předpovědět, a ta v nevidené části selhala.
- Malý vzorek roku 2016 (22 dnů); 2026 je neúplný rok (225 dnů).
- Nevidenou část jsme měli během průzkumu k dispozici, ale hypotézu jsme z ní neodvozovali – sloužila jen ke kontrole.

## Důsledek pro ZPD
Úkol: spustit skript a test a vysvětlit, proč `x.corr(y)` i `y.corr(x)` vracejí +0,8. Příští krok: rozhodnout, zda přidat další uzel, nebo změnit způsob testování grafu, když korelace nestačí na orientaci šipky.

Evidence: výpis `code/22_vztah.py`, výsledky testů 30. 11. 2026.

## Doplnění – připomínka k číslu 0,8 (30. 11. 2026)
Uživatel řekl: „já žádné 0,8 nevidím. Ale kdyby bylo, znamenalo by to symetrii – nelze určit, kdo je příčinou." Koncepční část odpověděl **správně** (symetrie korelace → nelze orientovat šipku). Praktická připomínka byla oprávněná: 0,8 bylo jen v HTML lekci a v těle testu, ale spouštěč `22_vztah.py` ho nevypisoval, takže zadaný úkol odkazoval na neviditelný údaj. Opraveno přidáním `maly_priklad()` do `vztah.py` (čtyři řádky x=[1,2,3,4], y=[1,3,2,4], obě korelace 0,8) a jeho výpisem na začátku `main()`; nový test `test_maly_priklad_je_symetricky` prošel red (ImportError) → green. Nyní 5 testů v `test_22_vztah.py`, aktualizováno zadání úkolu v lekci. Poučení pro výuku: úkol nesmí odkazovat na číslo, které student ve výpisu neuvidí."
