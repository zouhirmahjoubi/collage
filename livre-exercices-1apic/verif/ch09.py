# -*- coding: utf-8 -*-
"""Vérification du chapitre 9 : angles d'un triangle et triangles particuliers.

Les coordonnées des figures sont lues dans sources/ch09.tex (\\coordinate) : on mesure
les angles et les longueurs sur ces coordonnées et on les compare aux réponses.
"""
import math
import re
import sys
from itertools import combinations
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI.parent))
from outils import *  # noqa: F401,F403
from generer import lire_source  # noqa: E402

SRC = lire_source(ICI.parent / "sources" / "ch09.tex")


def _val(s):
    s = s.strip()
    if s.startswith("{") and s.endswith("}"):
        s = s[1:-1]
    s = s.replace("^", "**")
    env = {"cos": lambda a: math.cos(math.radians(a)), "sin": lambda a: math.sin(math.radians(a)),
           "tan": lambda a: math.tan(math.radians(a)), "sqrt": math.sqrt, "__builtins__": {}}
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


def dist(P, Q):
    return math.hypot(Q[0] - P[0], Q[1] - P[1])


def angle(A, O, B):
    """Mesure en degrés de l'angle géométrique AOB (entre 0 et 180)."""
    u = (A[0] - O[0], A[1] - O[1])
    v = (B[0] - O[0], B[1] - O[1])
    c = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def arc_ccw(A, O, B):
    """Ouverture de l'arc tracé par pic {angle=A--O--B} (sens direct, de OA vers OB)."""
    a = math.degrees(math.atan2(A[1] - O[1], A[0] - O[0]))
    b = math.degrees(math.atan2(B[1] - O[1], B[0] - O[0]))
    return (b - a) % 360


def mesure(desc, valeur, attendu, tol=1e-6):
    approx(valeur, attendu, tol)


def alignes(P, Q, R):
    return abs((Q[0] - P[0]) * (R[1] - P[1]) - (Q[1] - P[1]) * (R[0] - P[0])) < 1e-7


def pics(n, partie):
    """Liste des (A, O, B, texte) des \\pic {angle=A--O--B} de chaque figure."""
    figs = re.findall(r"\\begin\{tikzpicture\}(.*?)\\end\{tikzpicture\}", _texte(n, partie), re.S)
    res = []
    for f in figs:
        res.append(re.findall(r"\\pic\[([^\]]*)\]\s*\{angle=(\w+)--(\w+)--(\w+)\}", f))
    return res


def verifier_arcs(n, partie="sol"):
    """Chaque arc d'angle étiqueté par $NN\\dg$ a bien cette ouverture sur la figure."""
    for fig, liste in zip(figures(n, partie), pics(n, partie)):
        for opts, a, o, b in liste:
            m = re.search(r"\$(\d+)\\dg\$", opts)
            ouv = arc_ccw(fig[a], fig[o], fig[b])
            vrai(f"arc {a}{o}{b} tracé du bon côté (< 180°)", ouv < 180)
            if m:
                approx(ouv, m.group(1), 1e-6)


def nature(a):
    if a == 0:
        return "nul"
    if a < 90:
        return "aigu"
    if a == 90:
        return "droit"
    if a < 180:
        return "obtus"
    if a == 180:
        return "plat"
    if a == 360:
        return "plein"
    return "?"


def constructible(a, b, c):
    m = max(a, b, c)
    return m < a + b + c - m


# ---------------------------------------------------------------- exercice 1
ex(1)
f = figures(1)[0]
approx(angle(f["A"], f["O"], f["B"]), "55", 1e-9)
vrai("C sur la demi-droite [OB)", alignes(f["O"], f["B"], f["C"]) and dist(f["O"], f["C"]) > dist(f["O"], f["B"]))
vrai("M à l'intérieur", 5 < math.degrees(math.atan2(f["M"][1], f["M"][0])) < 60)
vrai("N à l'extérieur", not (5 < math.degrees(math.atan2(f["N"][1], f["N"][0])) < 60))
vrai("55° aigu", nature(55) == "aigu")
verifier_arcs(1, "enonce")

# ---------------------------------------------------------------- exercice 2
ex(2)
for a, n in [(35, "aigu"), (90, "droit"), (147, "obtus"), (0, "nul"), (180, "plat"), (89, "aigu"),
             (360, "plein"), (91, "obtus")]:
    vrai(f"{a}° est {n}", nature(a) == n)

# ---------------------------------------------------------------- exercice 3
ex(3)
f1, f2, f3 = figures(3)
approx(angle(f1["X"], f1["O"], f1["Y"]), "40", 1e-9)
approx(angle(f2["A"], f2["B"], f2["C"]), "125", 1e-9)
approx(angle(f3["D"], f3["E"], f3["F"]), "75", 1e-9)
vrai("natures", [nature(40), nature(125), nature(75)] == ["aigu", "obtus", "aigu"])
verifier_arcs(3, "enonce")

# ---------------------------------------------------------------- exercice 4
ex(4)
g1, g2, g3 = figures(4, "sol")
approx(angle(g1["X"], g1["O"], g1["Y"]), "65", 1e-9)
approx(angle(g2["A"], g2["B"], g2["C"]), "130", 1e-9)
approx(angle(g3["E"], g3["F"], g3["G"]), "25", 1e-9)
vrai("natures", [nature(65), nature(130), nature(25)] == ["aigu", "obtus", "aigu"])
verifier_arcs(4)

# ---------------------------------------------------------------- exercice 5
ex(5)
calc("90 − 35", "55"); calc("90 − 72", "18"); calc("180 − 35", "145"); calc("180 − 110", "70")
calc("180 − 90", "90"); calc("48 + 42", "90"); calc("125 + 65", "190")
vrai("125 + 65 ≠ 180", 125 + 65 != 180)

# ---------------------------------------------------------------- exercice 6
ex(6)
calc("180 − (50 + 60)", "70"); calc("180 − (35 + 105)", "40"); calc("180 − (90 + 27)", "63")
calc("180 − (45 + 45)", "90"); calc("120 + 75", "195"); vrai("195 > 180", 195 > 180)

# ---------------------------------------------------------------- exercice 7
ex(7)
f = figures(7)[0]
approx(angle(f["A"], f["O"], f["B"]), "38", 1e-9)
approx(angle(f["B"], f["O"], f["Ap"]), "142", 1e-9)
approx(angle(f["Ap"], f["O"], f["Bp"]), "38", 1e-9)
approx(angle(f["Bp"], f["O"], f["A"]), "142", 1e-9)
vrai("A, O, A' et B, O, B' alignés", alignes(f["A"], f["O"], f["Ap"]) and alignes(f["B"], f["O"], f["Bp"]))
calc("180 − 38", "142"); calc("38 + 142 + 38 + 142", "360")
verifier_arcs(7, "enonce")

# ---------------------------------------------------------------- exercice 8
ex(8)
calc("180 − (40 + 70)", "70"); calc("180 − (45 + 90)", "45")
vrai("60+60+60 = 180", 60 * 3 == 180); vrai("90+30+60 = 180", 90 + 30 + 60 == 180)

# ---------------------------------------------------------------- exercice 9
ex(9)
f = figures(9)[0]
approx(angle(f["X"], f["O"], f["Y"]), "30", 1e-9); approx(angle(f["Y"], f["O"], f["Z"]), "50", 1e-9)
approx(angle(f["Z"], f["O"], f["T"]), "60", 1e-9)
approx(angle(f["X"], f["O"], f["Z"]), "80", 1e-9); approx(angle(f["Y"], f["O"], f["T"]), "110", 1e-9)
approx(angle(f["X"], f["O"], f["T"]), "140", 1e-9)
calc("30 + 50", "80"); calc("50 + 60", "110"); calc("30 + 50 + 60", "140")
vrai("aigus / obtus", [nature(v) for v in (30, 50, 60, 80, 110, 140)] ==
     ["aigu", "aigu", "aigu", "aigu", "obtus", "obtus"])
verifier_arcs(9, "enonce")

# ---------------------------------------------------------------- exercice 10
ex(10)
f = figures(10)[0]
approx(angle(f["A"], f["O"], f["C"]), "125", 1e-9); approx(angle(f["C"], f["O"], f["D"]), "90", 1e-9)
approx(angle(f["C"], f["O"], f["B"]), "55", 1e-9); approx(angle(f["B"], f["O"], f["D"]), "35", 1e-9)
approx(angle(f["A"], f["O"], f["D"]), "145", 1e-9)
vrai("A, O, B alignés", alignes(f["A"], f["O"], f["B"]))
calc("180 − 125", "55"); calc("90 − 55", "35"); calc("180 − 35", "145")
calc("55 + 35", "90"); calc("125 + 55", "180"); calc("145 + 35", "180")
verifier_arcs(10, "enonce")

# ---------------------------------------------------------------- exercice 11
ex(11)
f = figures(11)[0]
approx(angle(f["B"], f["A"], f["C"]), "40", 1e-9)
approx(angle(f["A"], f["B"], f["C"]), "70", 1e-9); approx(angle(f["A"], f["C"], f["B"]), "70", 1e-9)
vrai("AB = AC sur la figure", abs(dist(f["A"], f["B"]) - dist(f["A"], f["C"])) < 1e-9)
calc("180 − 40", "140"); calc("140 ÷ 2", "70")
calc("180 − (52 + 52)", "76"); calc("180 − 104", "76"); calc("(180 − 90) ÷ 2", "45")
verifier_arcs(11, "enonce")

# ---------------------------------------------------------------- exercice 12
ex(12)
calc("90 − 34", "56"); calc("180 − 90 − 34", "56"); calc("90 ÷ 2", "45"); calc("90 + 90", "180")

# ---------------------------------------------------------------- exercice 13
ex(13)
calc("4 + 5", "9"); vrai("6 < 9", constructible(6, 4, 5))
f = figures(13, "sol")[0]
approx(dist(f["A"], f["B"]), "6", 1e-9); approx(dist(f["A"], f["C"]), "4", 1e-9)
approx(dist(f["B"], f["C"]), "5", 1e-9)
aC = math.degrees(math.atan2(f["C"][1], f["C"][0]))
bC = math.degrees(math.atan2(f["C"][1] - f["B"][1], f["C"][0] - f["B"][0]))
vrai("C sur l'arc de centre A (46° à 66°)", 46 < aC < 66)
vrai("C sur l'arc de centre B (128° à 148°)", 128 < bC < 148)

# ---------------------------------------------------------------- exercice 14
ex(14)
f = figures(14, "sol")[0]
approx(dist(f["I"], f["J"]), "4,5", 1e-9); approx(dist(f["I"], f["K"]), "4,5", 1e-9)
approx(angle(f["J"], f["I"], f["K"]), "40", 1e-9)
approx(angle(f["I"], f["J"], f["K"]), "70", 1e-9); approx(angle(f["I"], f["K"], f["J"]), "70", 1e-9)
calc("(180 − 40) ÷ 2", "70"); calc("140 ÷ 2", "70")
verifier_arcs(14)

# ---------------------------------------------------------------- exercice 15
ex(15)
f = figures(15, "sol")[0]
approx(dist(f["E"], f["F"]), "6", 1e-9)
approx(angle(f["F"], f["E"], f["G"]), "50", 1e-9); approx(angle(f["E"], f["F"], f["G"]), "60", 1e-9)
approx(angle(f["E"], f["G"], f["F"]), "70", 1e-9)
calc("180 − (50 + 60)", "70"); calc("100 + 85", "185"); vrai("185 > 180", 185 > 180)
verifier_arcs(15)

# ---------------------------------------------------------------- exercice 16
ex(16)
vrai("3, 4, 8 non constructible", not constructible(3, 4, 8)); calc("3 + 4", "7")
vrai("5, 6, 10 constructible", constructible(5, 6, 10)); calc("5 + 6", "11")
vrai("4, 7, 11 non constructible (aplati)", not constructible(4, 7, 11) and 4 + 7 == 11)
vrai("6, 6, 6 constructible", constructible(6, 6, 6)); calc("6 + 6", "12")
vrai("2,5 ; 5 ; 3,5 constructible", constructible(nb("2,5"), 5, nb("3,5"))); calc("2,5 + 3,5", "6")

# ---------------------------------------------------------------- exercice 17
ex(17)
f = figures(17)[0]
approx(angle(f["A"], f["O"], f["B"]), "40", 1e-9); approx(angle(f["B"], f["O"], f["C"]), "75", 1e-9)
approx(angle(f["C"], f["O"], f["Ap"]), "65", 1e-9); approx(angle(f["Ap"], f["O"], f["Bp"]), "40", 1e-9)
approx(angle(f["Bp"], f["O"], f["Cp"]), "75", 1e-9); approx(angle(f["Cp"], f["O"], f["A"]), "65", 1e-9)
calc("180 − (40 + 75)", "65"); calc("40 + 75 + 65 + 40 + 75 + 65", "360")
vrai("droites passant par O", all(alignes(f[p], f["O"], f[p + "p"]) for p in "ABC"))
verifier_arcs(17, "enonce")

# ---------------------------------------------------------------- exercice 18
ex(18)
f = figures(18)[0]
A, B, C, D = (f[k] for k in "ABCD")
vrai("ABC équilatéral", abs(dist(A, B) - dist(B, C)) < 1e-9 and abs(dist(B, C) - dist(C, A)) < 1e-9)
vrai("CD = CA, D sur [BC) au-delà de C", abs(dist(C, D) - dist(C, A)) < 1e-9 and alignes(B, C, D) and D[0] > C[0])
approx(angle(A, C, B), "60", 1e-9); approx(angle(A, C, D), "120", 1e-9)
approx(angle(C, A, D), "30", 1e-9); approx(angle(C, D, A), "30", 1e-9); approx(angle(B, A, D), "90", 1e-9)
calc("180 − 60", "120"); calc("(180 − 120) ÷ 2", "30"); calc("60 + 30", "90"); calc("60 + 30 + 90", "180")

# ---------------------------------------------------------------- exercice 19
ex(19)
calc("1 + 1 + 2", "4"); calc("180 ÷ 4", "45"); calc("2 × 45", "90")
calc("180 − 30", "150"); calc("150 ÷ 3", "50"); calc("50 + 30", "80"); calc("50 + 50 + 80", "180")
calc("95 + 95", "190")
# vérification par recherche exhaustive (angles entiers)
vrai("unique solution x+x+2x = 180", [x for x in range(1, 180) if 4 * x == 180] == [45])
vrai("unique solution x+x+(x+30) = 180", [x for x in range(1, 180) if 3 * x + 30 == 180] == [50])

# ---------------------------------------------------------------- exercice 20
ex(20)
vrai("5 non", not constructible(4, 9, 5)); vrai("13 non", not constructible(4, 9, 13))
vrai("10 oui", constructible(4, 9, 10))
possibles = [c for c in range(1, 30) if constructible(4, 9, c)]
vrai("valeurs entières : 6 à 12", possibles == list(range(6, 13)))
egal("nombre de valeurs", len(possibles), "7")
vrai("isocèle 4, 4, 9 impossible", not constructible(4, 4, 9)); calc("4 + 4", "8")
vrai("isocèle 4, 9, 9 possible", constructible(4, 9, 9)); calc("4 + 9 + 9", "22")

# ---------------------------------------------------------------- exercice 21
ex(21)
f = figures(21)[0]
approx(angle(f["C"], f["B"], f["A"]), "48", 1e-9); approx(angle(f["B"], f["A"], f["C"]), "67", 1e-9)
approx(angle(f["A"], f["C"], f["B"]), "65", 1e-9); approx(angle(f["A"], f["C"], f["D"]), "115", 1e-9)
calc("180 − (48 + 67)", "65"); calc("180 − 65", "115"); calc("48 + 67", "115")
verifier_arcs(21, "enonce")

# ---------------------------------------------------------------- exercice 22
ex(22)
f = figures(22, "sol")[0]
P, Q, R = f["P"], f["Q"], f["R"]
approx(dist(P, Q), "8", 1e-9)
approx(angle(Q, P, R), "35", 1e-9); approx(angle(P, Q, R), "35", 1e-9); approx(angle(P, R, Q), "110", 1e-9)
calc("180 − (35 + 35)", "110")
approx(dist(P, R), "4,9", 0.05)
vrai("RP = RQ", abs(dist(R, P) - dist(R, Q)) < 1e-9)
verifier_arcs(22)

# ---------------------------------------------------------------- exercice 23
ex(23)
f = figures(23)[0]
A, B, C, D = (f[k] for k in "ABCD")
approx(angle(D, A, B), "75", 0.01); approx(angle(A, B, C), "110", 0.01)
approx(angle(B, C, D), "95", 0.01); approx(angle(C, D, A), "80", 0.01)
calc("180 + 180", "360"); calc("360 − (75 + 110 + 95)", "80"); calc("75 + 110 + 95", "280")
calc("4 × 90", "360")
tot = angle(D, A, B) + angle(A, B, C) + angle(B, C, D) + angle(C, D, A)
approx(tot, "360", 1e-6)

if __name__ == "__main__":
    sys.exit(fin("ch09"))
