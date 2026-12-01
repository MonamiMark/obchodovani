"""Lekce 15: proc je u textovych dat casove razitko dulezitejsi nez znameni.

Spuštění (po aktivaci prostředí, viz code/README.md): python code/15_nalada.py

Tohle je cvičná figurína - zadne realne zpravy, zadne API.
Vygeneruje titulky, z nich udela skore a porovna:
  a) titulek vydany PRED uzaverkou trhu (pouzitelny)
  b) titulek vydany PO uzaverce (unik - obsahuje uz zname vysledky)
"""
import random

CL = 0.5  # polovina titulku vychazi az po trhu


def data():
    rng = random.Random(11)
    rady = []
    for _ in range(240):
        nalada = rng.choice([-1, 0, 1])              # skutecny podnet pred trhem
        vyroba = 0.01 * nalada + rng.gauss(0, 0.015)  # nalada cenu trochu ovlivni
        pozde = rng.random() < CL                     # titulek az po 16:00
        if pozde:
            skore = 1 if vyroba > 0 else -1           # popisuje, co se STALO -> unik
        else:
            skore = nalada                             # predpoved, co se stane
        rady.append((skore, vyroba, pozde))
    return rady


def korelace(par):
    xs = [x for x, _ in par]
    ys = [y for _, y in par]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    cis = sum((x - mx) * (y - my) for x, y in par)
    den = (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
    return cis / den if den else 0.0


rady = data()
vse = [(s, v) for s, v, _ in rady]
vcas = [(s, v) for s, v, p in rady if not p]
pozde = [(s, v) for s, v, p in rady if p]

print(f"Korelace skore titulku s vynosem TÉHOŽ dne:")
print(f"  vsechny titulky dohromady : {korelace(vse):+.3f}")
print(f"  jen titulky pred 16:00    : {korelace(vcas):+.3f}  <- poctive")
print(f"  jen titulky po 16:00      : {korelace(pozde):+.3f}  <- podvod")
print(f"\nPocet titulku: {len(vse)} (pred {len(vcas)}, po {len(pozde)})")
print("Titulek v 18:00 uz vidi vysledek dne. Pouzit ho pro rozhodnuti v 15:59")
print("nelze - i kdyz korelace vypada tak dobre.")
