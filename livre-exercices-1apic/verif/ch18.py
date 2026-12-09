# -*- coding: utf-8 -*-
"""Vérification du chapitre 18 : prisme droit et cylindre (pi pris égal à 3,14)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403

PI = nb("3,14")


def cyl_lat(r, h):
    return 2 * PI * nb(r) * nb(h)


def cyl_vol(r, h):
    return PI * nb(r) * nb(r) * nb(h)


def patron_cube(cases):
    """Vrai si les 6 carrés se plient en cube (on fait rouler un dé sur le patron)."""
    cases = set(cases)
    if len(cases) != 6:
        return False
    depart = next(iter(cases))
    o = dict(bas=1, haut=6, n=2, s=5, e=3, o=4)
    vus = {depart: o}
    pile = [depart]

    def rouler(o, d):
        o = dict(o)
        if d == "e":
            o["bas"], o["e"], o["haut"], o["o"] = o["e"], o["haut"], o["o"], o["bas"]
        if d == "o":
            o["bas"], o["o"], o["haut"], o["e"] = o["o"], o["haut"], o["e"], o["bas"]
        if d == "n":
            o["bas"], o["n"], o["haut"], o["s"] = o["n"], o["haut"], o["s"], o["bas"]
        if d == "s":
            o["bas"], o["s"], o["haut"], o["n"] = o["s"], o["haut"], o["n"], o["bas"]
        return o
    while pile:
        c = pile.pop()
        for d, (dx, dy) in dict(e=(1, 0), o=(-1, 0), n=(0, 1), s=(0, -1)).items():
            v = (c[0] + dx, c[1] + dy)
            if v in cases and v not in vus:
                vus[v] = rouler(vus[c], d)
                pile.append(v)
    return len(vus) == 6 and len({vus[c]["bas"] for c in cases}) == 6


ex(1)
# 1 pavé, 3 prisme triangulaire, 5 cube : prismes ; 2 pyramide ; 4 cylindre
sans_calcul(1, "reconnaissance de solides")

ex(2)
n = 3
egal("faces", n + 2, "5"); egal("sommets", 2 * n, "6"); egal("arêtes", 3 * n, "9")
vrai("Euler F+S-A=2", 5 + 6 - 9 == 2)
egal("hauteur = AD", nb("3"), "3")

ex(3)
nets = {1: [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)],
        2: [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)],
        3: [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],
        4: [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1)],
        5: [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)],
        6: [(0, 0), (1, 0), (2, 0), (1, 1), (2, 1), (3, 1)]}
attendu = {1: True, 2: False, 3: True, 4: False, 5: True, 6: False}
for k, cases in nets.items():
    vrai(f"figure {k} patron = {attendu[k]}", patron_cube(cases) == attendu[k])
vrai("figure 6 contient un bloc 2x2", {(1, 0), (2, 0), (1, 1), (2, 1)} <= set(nets[6]))

ex(4)
egal("nombre de faces", 6, "6")
# patron dessiné : colonne de largeur 4, hauteurs 2,3,2,3 ; côtés 2 x 3 accrochés au dessous
vrai("hauteurs 2+3+2+3 = 10", 2 + 3 + 2 + 3 == 10)
vrai("côtés du patron raccord : côté 3 = hauteur du dessous", 5 - 2 == 3)

ex(5)
calc("(3 + 4 + 5) × 7", "84"); calc("3 × 4 / 2", "6"); calc("84 + 2 × 6", "96")
calc("4 × 2,5", "10"); calc("10 × 6", "60"); calc("2,5 × 2,5", "6,25"); calc("60 + 2 × 6,25", "72,5")

ex(6)
calc("6 × 4 × 2,5", "60"); calc("3 × 3 × 3", "27"); calc("6 × 4 / 2", "12"); calc("12 × 10", "120")
calc("15,5 × 8", "124")

ex(7)
calc("2 × 3,14 × 3", "18,84"); egal("aire latérale", cyl_lat(3, 10), "188,4")
calc("3,14 × 3 × 3", "28,26"); egal("volume", cyl_vol(3, 10), "282,6")

ex(8)
calc("2,5 × 1000", "2500"); calc("750 / 1000", "0,75"); calc("3,2 × 1000", "3200")
calc("45", "45"); calc("45 / 1000", "0,045"); calc("1,5 × 1000", "1500")
calc("33 / 100 × 1000", "330"); calc("0,08 × 1000", "80"); calc("12000 / 1000", "12")

ex(9)
for n, (f, s, a) in {3: (5, 6, 9), 4: (6, 8, 12), 5: (7, 10, 15), 6: (8, 12, 18)}.items():
    vrai(f"n={n} faces", n + 2 == f); vrai(f"n={n} sommets", 2 * n == s); vrai(f"n={n} arêtes", 3 * n == a)
solution("3x = 24", "8"); egal("faces", 8 + 2, "10"); egal("sommets", 2 * 8, "16")
vrai("20 n'est pas multiple de 3", 20 % 3 == 2)

ex(10)
vrai("triangle 3-4-5 rectangle (dessin)", 3**2 + 4**2 == 5**2)
calc("3 + 4 + 5", "12"); calc("12 × 6", "72"); calc("3 × 4 / 2", "6"); calc("72 + 2 × 6", "84")
calc("6 × 6", "36")
vrai("rectangle du patron : largeurs 3, 4, 5 total 12", 3 + 4 + 5 == 12)

ex(11)
calc("2 × 3,14 × 2", "12,56"); egal("aire latérale", cyl_lat(2, 5), "62,8")
calc("3,14 × 2 × 2", "12,56"); calc("62,8 + 2 × 12,56", "87,92")

ex(12)
calc("120 / (6 × 4)", "5"); calc("4 × 4 × 4", "64"); calc("3 × 3 × 3", "27"); calc("96 / 16", "6")
calc("2 × 3,14 × 3", "18,84"); calc("94,2 / 18,84", "5")
calc("3,14 × 5 × 5", "78,5"); calc("471 / 78,5", "6")

ex(13)
calc("60 × 30 × 40", "72000"); calc("72000 / 1000", "72")
calc("60 × 30 × 35", "63000"); calc("63000 / 1000", "63")
calc("60 × 30", "1800"); calc("2 × 60 × 40", "4800"); calc("2 × 30 × 40", "2400")
calc("1800 + 4800 + 2400", "9000"); calc("9000 / 10000", "0,9")

ex(14)
calc("3,14 × 4 × 4", "50,24"); egal("volume", cyl_vol(4, 11), "552,64")
approx("552,64 / 1000", "0,55", 0.005)
vrai("500 < 552,64", 500 < nb("552,64"))
calc("2 × 3,14 × 4", "25,12"); egal("étiquette", cyl_lat(4, 11), "276,32")

ex(15)
vrai("pan du toit 5 m (3-4-5)", 3**2 + 4**2 == 5**2)
calc("6 × 3", "18"); calc("6 × (7 − 3) / 2", "12"); calc("18 + 12", "30"); calc("30 × 10", "300")
calc("6 + 3 + 5 + 5 + 3", "22"); calc("22 × 10", "220"); calc("2 × 5 × 10", "100"); calc("100 / 8", "12,5")

ex(16)
calc("12 × 6 × 1,5", "108"); calc("108 × 1000", "108000"); calc("108 / 9", "12")
calc("12 × 6", "72"); calc("2 × 12 × 1,5", "36"); calc("2 × 6 × 1,5", "18"); calc("72 + 36 + 18", "126")
calc("126 × 85", "10710")

ex(17)
egal("volume Yassine", cyl_vol(5, 8), "628"); calc("10 × 8 × 8", "640"); calc("640 − 628", "12")
calc("3,14 × 5 × 5", "78,5"); calc("10 × 8", "80")

ex(18)
calc("3,14 × 1,5 × 1,5", "7,065"); egal("volume", cyl_vol("1,5", 2), "14,13"); calc("14,13 × 1000", "14130")
calc("14130 / 150", "94,2"); calc("14130 − 94 × 150", "30")
egal("aire latérale", cyl_lat("1,5", 2), "18,84"); calc("18,84 + 7,065", "25,905")
calc("14130 − 4710", "9420"); approx("9,42 / 7,065", "1,33", 0.005); approx("9,42 / 7,065", "1,333", 0.0005)

ex(19)
calc("4 × 4 × 4", "64")
vrai("8 sommets", 8 == 8)
egal("deux faces", 12 * (4 - 2), "24"); egal("une face", 6 * (4 - 2) ** 2, "24"); egal("aucune", (4 - 2) ** 3, "8")
calc("8 + 24 + 24 + 8", "64")
# dénombrement direct
cpt = {0: 0, 1: 0, 2: 0, 3: 0}
for i in range(4):
    for j in range(4):
        for k in range(4):
            cpt[sum(1 for c in (i, j, k) if c in (0, 3))] += 1
vrai("dénombrement direct 8/24/24/8", cpt == {3: 8, 2: 24, 1: 24, 0: 8})

ex(20)
calc("3 × 2 × 1,5", "9"); calc("2 × (3 × 2) + 2 × (3 × 1,5) + 2 × (2 × 1,5)", "27")
calc("6 × 4 × 3", "72"); calc("72 / 9", "8"); calc("2 × 24 + 2 × 18 + 2 × 12", "108"); calc("108 / 27", "4")
egal("cylindre", cyl_vol(2, 5), "62,8"); egal("rayon doublé", cyl_vol(4, 5), "251,2"); calc("251,2 / 62,8", "4")
egal("hauteur doublée", cyl_vol(2, 10), "125,6"); calc("125,6 / 62,8", "2")

ex(21)
egal("bouteille", cyl_vol(4, 25), "1256"); egal("verre", cyl_vol(3, 10), "282,6")
approx("1256 / 282,6", "4,4", 0.05); vrai("4 verres pleins", int(nb("1256") / nb("282,6")) == 4)
calc("4 × 282,6", "1130,4"); calc("1256 − 1130,4", "125,6"); calc("3,14 × 3 × 3", "28,26")
approx("125,6 / 28,26", "4,44", 0.005); approx("125,6 / 28,26", "4,4", 0.05)

ex(22)
calc("(30 − 2 × 5) × (20 − 2 × 5) × 5", "1000")
for x, v in {2: "832", 3: "1008", 4: "1056", 5: "1000", 6: "864"}.items():
    calc(f"(30 − 2 × {x}) × (20 − 2 × {x}) × {x}", v)
vrai("maximum pour x = 4", max(range(2, 7), key=lambda x: (30 - 2 * x) * (20 - 2 * x) * x) == 4)
vrai("1056 > 1000", 1056 > 1000)

ex(23)
calc("40 × 25 × 0,8", "800"); egal("tranche", cyl_vol(3, 1), "28,26"); calc("28,26 / 3", "9,42")

if __name__ == "__main__":
    sys.exit(fin("ch18"))
