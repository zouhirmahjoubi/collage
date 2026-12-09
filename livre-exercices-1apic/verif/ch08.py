# -*- coding: utf-8 -*-
"""Vérification du chapitre 8 : périmètres et aires.

Les coordonnées des figures sont lues dans sources/ch08.tex (\\coordinate) : on vérifie
que les longueurs écrites sur les figures et les aires correspondent au tracé.
"""
import math
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI.parent))
from outils import *  # noqa: F401,F403
from generer import lire_source  # noqa: E402

SRC = lire_source(ICI.parent / "sources" / "ch08.tex")


def _val(s):
    s = s.strip()
    if s.startswith("{") and s.endswith("}"):
        s = s[1:-1]
    env = {"cos": lambda a: math.cos(math.radians(a)), "sin": lambda a: math.sin(math.radians(a)),
           "sqrt": math.sqrt, "__builtins__": {}}
    return float(eval(s, env))


def _texte(n, partie):
    return "\n".join(SRC["exos"][n - 1]["enonce" if partie == "enonce" else "sol"])


def figures(n, partie="enonce"):
    figs = re.findall(r"\\begin\{tikzpicture\}(.*?)\\end\{tikzpicture\}", _texte(n, partie), re.S)
    res = []
    for f in figs:
        d = {}
        for nom, x, y in re.findall(
                r"\\coordinate\s*\((\w+)\)\s*at\s*\(\s*(\{[^}]*\}|[^,{]+?)\s*,\s*(\{[^}]*\}|[^)]+?)\s*\)\s*;", f):
            d[nom] = (_val(x), _val(y))
        res.append(d)
    return res


def rectangles(n, partie="enonce"):
    """Rectangles tracés par \\draw[trait] (x1,y1) rectangle (x2,y2); : liste (largeur, hauteur, x1, y1)."""
    res = []
    for x1, y1, x2, y2 in re.findall(r"\\draw\[trait\]\s*\(([\d.]+),([\d.]+)\)\s*rectangle\s*\(([\d.]+),([\d.]+)\)",
                                     _texte(n, partie)):
        x1, y1, x2, y2 = map(float, (x1, y1, x2, y2))
        res.append((round(x2 - x1, 9), round(y2 - y1, 9), x1, y1))
    return res


def dist(P, Q):
    return math.hypot(Q[0] - P[0], Q[1] - P[1])


def aire(*pts):
    """Aire d'un polygone (formule du lacet)."""
    s = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def perim(*pts):
    return sum(dist(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts)))


def r9(v):
    return round(v, 9)


def para(P, Q, R, S):
    return abs((Q[0] - P[0]) * (S[1] - R[1]) - (Q[1] - P[1]) * (S[0] - R[0])) < 1e-9


def perp(P, Q, R, S):
    return abs((Q[0] - P[0]) * (S[0] - R[0]) + (Q[1] - P[1]) * (S[1] - R[1])) < 1e-9


# ---------------------------------------------------------------- exercice 1
ex(1)
f = figures(1)[0]
egal("AB", r9(dist(f["A"], f["B"])), "4"); egal("BC", r9(dist(f["B"], f["C"])), "3")
egal("CA", r9(dist(f["C"], f["A"])), "5")
egal("DE", r9(dist(f["D"], f["E"])), "6"); egal("EF", r9(dist(f["E"], f["F"])), "5")
egal("FG", r9(dist(f["F"], f["G"])), "3"); egal("GD", r9(dist(f["G"], f["D"])), "4")
calc("4 + 3 + 5", "12"); calc("6 + 5 + 3 + 4", "18"); calc("6 × 2,5", "15")
egal("périmètre DEFG sur la figure", r9(perim(f["D"], f["E"], f["F"], f["G"])), "18")
vrai("angles droits marqués en B, D, G", perp(f["B"], f["A"], f["B"], f["C"]) and perp(f["D"], f["E"], f["D"], f["G"])
     and perp(f["G"], f["D"], f["G"], f["F"]))

# ---------------------------------------------------------------- exercice 2
ex(2)
calc("2 × (7,5 + 4,2)", "23,4"); calc("7,5 + 4,2", "11,7"); calc("4 × 6,5", "26")
calc("34 ÷ 4", "8,5"); calc("50 ÷ 2", "25"); calc("25 − 15", "10")
calc("2 × (15 + 10)", "50")

# ---------------------------------------------------------------- exercice 3
ex(3)
calc("2 × 3,14 × 5", "31,4"); calc("3,14 × 12", "37,68"); calc("3,14 × 40", "125,6")

# ---------------------------------------------------------------- exercice 4
ex(4)
calc("8 × 5,5", "44"); calc("7 × 7", "49"); calc("40 × 20", "800"); calc("8 × 8", "64")

# ---------------------------------------------------------------- exercice 5
ex(5)
calc("6 × 4 ÷ 2", "12"); calc("4 × 3 ÷ 2", "6"); calc("5 × 3 ÷ 2", "7,5")
f = figures(5)[0]
egal("aire ABC tracée", r9(aire(f["A"], f["B"], f["C"])), "12")
egal("aire DEF tracée", r9(aire(f["D"], f["E"], f["F"])), "6")
egal("AB", r9(dist(f["A"], f["B"])), "6"); egal("CH", r9(dist(f["C"], f["H"])), "4")
egal("DE", r9(dist(f["D"], f["E"])), "4"); egal("FK", r9(dist(f["F"], f["K"])), "3")
vrai("CH ⊥ AB", perp(f["C"], f["H"], f["A"], f["B"]))
vrai("FK ⊥ (DE) et K hors de [DE]", perp(f["F"], f["K"], f["D"], f["E"]) and f["K"][1] == f["D"][1]
     and f["K"][0] > max(f["D"][0], f["E"][0]))

# ---------------------------------------------------------------- exercice 6
ex(6)
calc("7 × 4", "28"); calc("8 × 5 ÷ 2", "20"); calc("(9 + 5) × 4 ÷ 2", "28"); calc("14 × 4 ÷ 2", "28")
p, l, t = figures(6)
egal("aire du parallélogramme tracé", r9(aire(p["P1"], p["P2"], p["P3"], p["P4"])), "28")
vrai("P1P2P3P4 parallélogramme", para(p["P1"], p["P2"], p["P4"], p["P3"]) and para(p["P1"], p["P4"], p["P2"], p["P3"]))
egal("aire du losange tracé", r9(aire(l["L1"], l["L2"], l["L3"], l["L4"])), "20")
egal("diagonale L1L3", r9(dist(l["L1"], l["L3"])), "8"); egal("diagonale L2L4", r9(dist(l["L2"], l["L4"])), "5")
vrai("losange : quatre côtés égaux", len({r9(dist(l[a], l[b])) for a, b in
                                         [("L1", "L2"), ("L2", "L3"), ("L3", "L4"), ("L4", "L1")]}) == 1)
egal("aire du trapèze tracé", r9(aire(t["T1"], t["T2"], t["T3"], t["T4"])), "28")
egal("grande base", r9(dist(t["T1"], t["T2"])), "9"); egal("petite base", r9(dist(t["T3"], t["T4"])), "5")
egal("hauteur", r9(dist(t["T4"], t["T5"])), "4")
vrai("bases parallèles", para(t["T1"], t["T2"], t["T4"], t["T3"]))

# ---------------------------------------------------------------- exercice 7
ex(7)
calc("3,14 × 3 × 3", "28,26"); calc("10 ÷ 2", "5"); calc("3,14 × 5 × 5", "78,5")
calc("1,5 × 1,5", "2,25"); calc("3,14 × 1,5 × 1,5", "7,065")

# ---------------------------------------------------------------- exercice 8
ex(8)
calc("3,5 × 10000", "35 000"); calc("1250 ÷ 10000", "0,125"); calc("7 × 100", "700")
calc("4,2 × 10000", "42 000"); calc("85000 ÷ 10000", "8,5"); calc("2,3 × 100", "230")
calc("650 ÷ 100", "6,5"); calc("0,8 × 100", "80")

# ---------------------------------------------------------------- exercice 9
ex(9)
calc("3,14 × 1,2 ÷ 2", "1,884"); calc("1,5 + 1,2 + 1,5", "4,2"); calc("4,2 + 1,884", "6,084")
calc("1,2 × 1,5", "1,8"); calc("3,14 × 0,6 × 0,6 ÷ 2", "0,5652"); calc("1,8 + 0,5652", "2,3652")
f = figures(9)[0]
egal("largeur tracée", r9(dist(f["A"], f["B"])), "1,2"); egal("hauteur tracée", r9(dist(f["B"], f["C"])), "1,5")
vrai("rayon de l'arc = moitié de la largeur", "radius=0.6" in _texte(9, "enonce"))

# ---------------------------------------------------------------- exercice 10
ex(10)
for f in figures(10) + figures(10, "sol"):
    pts = [f[k] for k in "ABCDEF"]
    egal("périmètre tracé", r9(perim(*pts)), "30")
    egal("aire tracée", r9(aire(*pts)), "46")
f = figures(10)[0]
cotes = {"AB": "8", "BC": "5", "CD": "5", "DE": "2", "EF": "3", "FA": "7"}
for s, v in cotes.items():
    egal(f"côté {s}", r9(dist(f[s[0]], f[s[1]])), v)
calc("8 + 5 + 5 + 2 + 3 + 7", "30"); calc("8 × 5 + 3 × 2", "46"); calc("3 × 7 + 5 × 5", "46")

# ---------------------------------------------------------------- exercice 11
ex(11)
calc("12 × 12", "144"); calc("3,14 × 2 × 2", "12,56"); calc("144 − 12,56", "131,44")
calc("131,44 ÷ 25", "5,2576"); calc("5 × 25", "125")
egal("nombre de sacs", math.ceil(nb("131,44 ÷ 25")), "6")
f = figures(11)[0]
vrai("bassin au centre du carré", f["O"] == (6.0, 6.0) and f["C"] == (12.0, 12.0))

# ---------------------------------------------------------------- exercice 12
ex(12)
calc("4,5 × 3,6", "16,2"); calc("0,3 × 0,3", "0,09"); calc("16,2 ÷ 0,09", "180")
calc("450 ÷ 30", "15"); calc("360 ÷ 30", "12"); calc("15 × 12", "180"); calc("180 × 6,50", "1170")

# ---------------------------------------------------------------- exercice 13
ex(13)
calc("250 × 160", "40 000"); calc("40000 ÷ 10000", "4"); calc("2 × (250 + 160)", "820")
calc("820 × 18", "14 760"); calc("4 × 12000", "48 000")

# ---------------------------------------------------------------- exercice 14
ex(14)
calc("54 ÷ 9", "6"); calc("2 × (9 + 6)", "30"); calc("2 × 24", "48"); calc("48 ÷ 8", "6")
calc("2 × 30", "60"); calc("60 ÷ 10", "6"); calc("42 ÷ 3,5", "12")
calc("8 × 6 ÷ 2", "24"); calc("10 × 6 ÷ 2", "30"); calc("12 × 3,5", "42")

# ---------------------------------------------------------------- exercice 15
ex(15)
calc("3,14 × 70", "219,8"); calc("219,8 ÷ 100", "2,198"); calc("500 × 2,198", "1099")
calc("2,198 × 1000", "2198"); calc("2198 ÷ 2,198", "1000")

# ---------------------------------------------------------------- exercice 16
ex(16)
f = figures(16)[0]
egal("aire F1 (lacet)", aire(f["A"], f["B"], f["C"], f["D"]), "12")
egal("aire F2 (lacet)", aire(f["E"], f["F"], f["G"]), "12")
egal("aire F3 (lacet)", aire(f["H"], f["I"], f["J"], f["K"]), "12")
calc("4 × 3", "12"); calc("6 × 4 ÷ 2", "12"); calc("(5 + 3) × 3 ÷ 2", "12")
vrai("F1 parallélogramme", para(f["A"], f["B"], f["D"], f["C"]) and para(f["A"], f["D"], f["B"], f["C"]))
vrai("F3 trapèze (un seul couple de côtés parallèles)",
     para(f["H"], f["I"], f["K"], f["J"]) and not para(f["H"], f["K"], f["I"], f["J"]))
vrai("dimensions F1 : base 4, hauteur 3", dist(f["A"], f["B"]) == 4 and f["D"][1] - f["A"][1] == 3)
vrai("dimensions F2 : base 6, hauteur 4", dist(f["E"], f["F"]) == 6 and f["G"][1] == 4)
vrai("dimensions F3 : bases 5 et 3, hauteur 3", dist(f["H"], f["I"]) == 5 and dist(f["K"], f["J"]) == 3
     and f["K"][1] == 3)

# ---------------------------------------------------------------- exercice 17
ex(17)
calc("3,14 × 5 × 5", "78,5"); calc("3,14 × 9", "28,26"); calc("78,5 − 28,26", "50,24")
vrai("rayons tracés 5 et 3", "circle (5) (O) circle (3)" in _texte(17, "enonce"))

# ---------------------------------------------------------------- exercice 18
ex(18)
calc("3,14 × 60", "188,4"); calc("100 + 100 + 188,4", "388,4"); calc("5 × 388,4", "1942")
calc("100 × 60", "6000"); calc("3,14 × 30 × 30", "2826"); calc("6000 + 2826", "8826")
calc("8826 ÷ 500", "17,652"); egal("nombre de sacs", math.ceil(nb("8826 ÷ 500")), "18")
f = figures(18)[0]
vrai("rectangle 100 × 60 tracé", dist(f["A"], f["B"]) == 100 and dist(f["B"], f["C"]) == 60)

# ---------------------------------------------------------------- exercice 19
ex(19)
calc("24 ÷ 2", "12")
rect = [(L, 12 - L) for L in range(11, 5, -1)]
vrai("toutes les possibilités (L ≥ ℓ ≥ 1)", rect == [(L, l) for L in range(1, 12) for l in range(1, 12)
                                                    if L + l == 12 and L >= l][::-1])
for (L, l), a in zip(rect, ["11", "20", "27", "32", "35", "36"]):
    egal(f"aire {L} × {l}", L * l, a)
vrai("maximum pour le carré 6 × 6", max(rect, key=lambda r: r[0] * r[1]) == (6, 6))

# ---------------------------------------------------------------- exercice 20
ex(20)
calc("4 × 3", "12"); calc("3 × 3", "9"); calc("4 × 6", "24"); calc("6 × 6", "36")
calc("24 ÷ 12", "2"); calc("36 ÷ 9", "4")
calc("2 × 3,14 × 2", "12,56"); calc("3,14 × 2 × 2", "12,56")
calc("2 × 3,14 × 4", "25,12"); calc("3,14 × 4 × 4", "50,24")
calc("25,12 ÷ 12,56", "2"); calc("50,24 ÷ 12,56", "4")
calc("3 × 3", "9"); calc("9 × 9", "81"); calc("81 ÷ 9", "9")

# ---------------------------------------------------------------- exercice 21
ex(21)
calc("10 × 6", "60"); calc("4 × 6 ÷ 2", "12"); calc("10 − 4", "6"); calc("6 × 6 ÷ 2", "18")
calc("60 − 12 − 18", "30"); calc("10 × 6 ÷ 2", "30")
f = figures(21)[0]
egal("aire ABM tracée", aire(f["A"], f["B"], f["M"]), "30")
egal("aire ADM tracée", aire(f["A"], f["D"], f["M"]), "12")
egal("aire BCM tracée", aire(f["B"], f["C"], f["M"]), "18")
egal("DM tracé", dist(f["D"], f["M"]), "4")
vrai("aire de ABM indépendante de M", all(aire(f["A"], f["B"], (x, 6)) == 30 for x in range(0, 11)))

# ---------------------------------------------------------------- exercice 22
ex(22)
calc("5 × 2,8", "14"); calc("1,2 × 1", "1,2"); calc("0,9 × 2,1", "1,89"); calc("14 − 1,2 − 1,89", "10,91")
calc("2 × 10,91", "21,82"); approx("21,82 ÷ 6", "3,64", 0.005); calc("3 × 6", "18")
egal("nombre de pots", math.ceil(nb("21,82 ÷ 6")), "4"); calc("4 × 85", "340")
f = figures(22)[0]
vrai("mur 5 × 2,8 tracé", dist(f["A"], f["B"]) == 5 and dist(f["B"], f["C"]) == 2.8)
rs = rectangles(22)
vrai("fenêtre 1,2 × 1 et porte 0,9 × 2,1 tracées", [(w, h) for w, h, _, _ in rs] == [(1.2, 1.0), (0.9, 2.1)])
vrai("porte posée au sol", rs[1][3] == 0)

# ---------------------------------------------------------------- exercice 23
ex(23)
calc("30 ÷ 2", "15"); calc("3,14 × 15 × 15", "706,5"); calc("3,14 × 225", "706,5")
calc("3,14 × 10 × 10", "314"); calc("2 × 314", "628"); calc("2 × 30", "60"); calc("706,5 − 628", "78,5")

if __name__ == "__main__":
    sys.exit(fin("ch08"))
