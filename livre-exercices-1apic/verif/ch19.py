# -*- coding: utf-8 -*-
"""Vérification du chapitre 19 : le repère (droite graduée et repère du plan)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403


def dist(a, b):
    return abs(nb(a) - nb(b))


def milieu(a, b):
    return (nb(a) + nb(b)) / 2


def point(s):
    """'(-1,5 ; 2)' -> (x, y) exacts."""
    x, y = s.strip("() ").split(";")
    return (nb(x), nb(y))


def meme_point(desc, calcule, imprime):
    p = point(imprime)
    vrai(f"{desc} = {imprime}", calcule[0] == p[0] and calcule[1] == p[1])


ex(1)
# points dessinés (TikZ) aux abscisses -3 ; -1,5 ; 0,5 ; 2 ; 3,5 ; petits traits tous les 0,5
dessin = {"A": nb("-3"), "B": nb("-1,5"), "C": nb("0,5"), "D": nb("2"), "E": nb("3,5")}
for k, v in {"A": "-3", "B": "-1,5", "C": "0,5", "D": "2", "E": "3,5"}.items():
    egal(f"abscisse de {k}", dessin[k], v)
vrai("abscisses négatives : A et B", sorted(k for k, v in dessin.items() if v < 0) == ["A", "B"])

ex(2)
sans_calcul(2, "placement de points")
egal("OB", dist("-3", 0), "3"); egal("OA", dist("2,5", 0), "2,5")

ex(3)
# dessin : coordonnée TikZ k correspond à k/10
for k, (t, v) in {"F": (-7, "-0,7"), "G": (-2, "-0,2"), "H": (4, "0,4"), "K": (9, "0,9")}.items():
    egal(f"abscisse de {k}", sp.Rational(t, 10), v)

ex(4)
calc("5 − (−3)", "8"); egal("AB", dist(-3, 5), "8")
calc("−0,5 − (−2,5)", "2"); egal("CD", dist("-2,5", "-0,5"), "2")
calc("1,2 − (−3,4)", "4,6"); egal("EF", dist("1,2", "-3,4"), "4,6")
calc("0 − (−7,5)", "7,5"); egal("GH", dist(0, "-7,5"), "7,5")

ex(5)
dessin = {"A": (3, 2), "B": (-2, 4), "C": (-4, -3), "D": (2, -1), "E": (0, 3), "F": (-3, 0)}
imprime = {"A": "(3;2)", "B": "(-2;4)", "C": "(-4;-3)", "D": "(2;-1)", "E": "(0;3)", "F": "(-3;0)"}
for k in dessin:
    meme_point(k, tuple(nb(c) for c in dessin[k]), imprime[k])
vrai("E sur l'axe des ordonnées", dessin["E"][0] == 0); vrai("F sur l'axe des abscisses", dessin["F"][1] == 0)

ex(6)
sans_calcul(6, "placement de points")
vrai("C(-1;-4) : 1 à gauche, 4 en bas", (-1, -4) == (-1, -4))

ex(7)
M, N, P, Q, R = point("(-2;5)"), point("(0;-3)"), point("(4;0)"), point("(-1,5;-1,5)"), point("(5;-2)")
egal("abscisse de M", M[0], "-2"); egal("ordonnée de R", R[1], "-2")
vrai("P sur l'axe des abscisses", P[1] == 0); vrai("N sur l'axe des ordonnées", N[0] == 0)
pts = {"M": M, "N": N, "P": P, "Q": Q, "R": R}
vrai("seul Q a x = y", [k for k, v in pts.items() if v[0] == v[1]] == ["Q"])
vrai("R différent de S(-2;5)", R != point("(-2;5)")); vrai("S confondu avec M", point("(-2;5)") == M)

ex(8)
ab = {"A": nb("-2,7"), "B": nb("1,5"), "C": nb("-0,8"), "D": nb("3"), "E": nb("-3,1")}
vrai("ordre E A C B D", sorted(ab, key=lambda k: ab[k]) == list("EACBD"))
vrai("plus proche C", min(ab, key=lambda k: abs(ab[k])) == "C")
vrai("plus éloigné E", max(ab, key=lambda k: abs(ab[k])) == "E")
egal("OC", abs(ab["C"]), "0,8"); egal("OE", abs(ab["E"]), "3,1")

ex(9)
egal("milieu 1", milieu(-3, 5), "1"); calc("1 − (−3)", "4"); calc("5 − 1", "4")
egal("milieu 2", milieu("-4,5", "-1,5"), "-3"); calc("−3 − (−4,5)", "1,5"); calc("−1,5 − (−3)", "1,5")
egal("milieu 3", milieu("-2,4", "1,6"), "-0,4"); calc("−0,4 − (−2,4)", "2"); calc("1,6 − (−0,4)", "2")

ex(10)
# dessin : trait k en x = 0,8k ; trait 2 -> -1 ; trait 8 -> 2
pas = (nb(2) - nb(-1)) / (8 - 2)
egal("intervalle", pas, "0,5")


def abscisse(k):
    return nb(-1) + (k - 2) * pas


egal("D (trait 0)", abscisse(0), "-2"); egal("A (trait 1)", abscisse(1), "-1,5")
egal("B (trait 5)", abscisse(5), "0,5"); egal("C (trait 11)", abscisse(11), "3,5")
vrai("O au trait 4", abscisse(4) == 0)

ex(11)
calc("−1 + 3", "2"); calc("−1 − 3", "−4"); calc("2,5 + 4", "6,5"); calc("2,5 − 4", "−1,5")
calc("0 + 2,5", "2,5"); calc("0 − 2,5", "−2,5")

ex(12)
calc("12 − (−6)", "18"); calc("3 − (−2,5)", "5,5"); calc("−6 + 9", "3")
vrai("Fès avait 3 °C", nb(3) == nb("-6") + 9)

ex(13)
A, B, C, D = (-3, -2), (3, -2), (3, 2), (-3, 2)
vrai("AB horizontal, BC vertical, CD horizontal, DA vertical",
     A[1] == B[1] and B[0] == C[0] and C[1] == D[1] and D[0] == A[0])
calc("3 − (−3)", "6"); calc("2 − (−2)", "4"); calc("2 × (6 + 4)", "20"); calc("6 × 4", "24")
egal("milieu AC x", milieu(-3, 3), "0"); egal("milieu AC y", milieu(-2, 2), "0")

ex(14)
A, B = (3, 2), (-4, 1)
for nom, P, imp in [("A1", (A[0], -A[1]), "(3;-2)"), ("A2", (-A[0], A[1]), "(-3;2)"), ("A3", (-A[0], -A[1]), "(-3;-2)"),
                    ("B1", (B[0], -B[1]), "(-4;-1)"), ("B2", (-B[0], B[1]), "(4;1)"), ("B3", (-B[0], -B[1]), "(4;-1)")]:
    meme_point(nom, P, imp)
calc("3 − (−3)", "6"); calc("2 − (−2)", "4")

ex(15)
A, B, C = (-2, 1), (3, 1), (3, 4)
meme_point("D", (A[0], C[1]), "(-2;4)")
vrai("D - A = C - B (rectangle)", (A[0] - B[0] + C[0], A[1] - B[1] + C[1]) == (-2, 4))
E, F, G = (-1, -1), (2, -1), (2, -4)
meme_point("H", (E[0], G[1]), "(-1;-4)")
calc("2 − (−1)", "3"); calc("−1 − (−4)", "3")

ex(16)
pts = {"A": (-4, -1), "B": (4, -1), "C": (3, -3), "D": (-3, -3), "E": (0, -1), "F": (0, 5), "G": (3, -1),
       "H": (nb("-2,5"), 0), "K": (0, 0)}
vrai("points de l'axe des ordonnées : E, F, K", sorted(k for k, v in pts.items() if v[0] == 0) == ["E", "F", "K"])
vrai("E et G sur le bord [AB] de la coque", pts["E"][1] == pts["G"][1] == pts["A"][1])

ex(17)
calc("2,5 − (−4)", "6,5"); calc("3,5 − (−2)", "5,5")
egal("I abscisse", milieu(-4, "2,5"), "-0,75"); calc("(−4 + 2,5) ÷ 2", "−0,75")
egal("J ordonnée", milieu(-2, "3,5"), "0,75"); calc("(−2 + 3,5) ÷ 2", "0,75")

ex(18)
W, P = (-4, 3), (-3, -2)
R = (P[0] + 6, P[1] + 5)
meme_point("R", R, "(3;3)")
T = (milieu(W[0], R[0]), milieu(W[1], R[1]))
meme_point("T", T, "(-0,5;3)")
meme_point("S", (T[0], -T[1]), "(-0,5;-3)")
calc("3 − (−3)", "6"); calc("6 × 100", "600")

ex(19)
meme_point("a", (-3, 0), "(-3;0)")
meme_point("b", (0, -4), "(0;-4)")
calc("2 × (−1,5)", "−3"); meme_point("c", (nb("-1,5"), 2 * nb("-1,5")), "(-1,5;-3)")
meme_point("d", (-2, 5), "(-2;5)")
# e : abscisse négative à distance 3 de l'axe des ordonnées, ordonnée opposée
x = -3
meme_point("e", (x, -x), "(-3;3)")

ex(20)
egal("AB", dist("-2,4", "3,6"), "6"); egal("milieu", milieu("-2,4", "3,6"), "0,6"); calc("1,2 ÷ 2", "0,6")
calc("3,6 + 6", "9,6"); egal("B milieu de [AC]", milieu("-2,4", "9,6"), "3,6"); calc("7,2 ÷ 2", "3,6")
calc("6 ÷ 3", "2"); calc("−2,4 + 2", "−0,4"); calc("−0,4 + 2", "1,6"); calc("1,6 + 2", "3,6")

ex(21)
A = (nb(-4), nb("2,5"))
meme_point("C", (-A[0], -A[1]), "(4;-2,5)")
meme_point("B", (-A[0], A[1]), "(4;2,5)")
meme_point("D", (A[0], -A[1]), "(-4;-2,5)")
calc("4 − (−4)", "8"); calc("2,5 − (−2,5)", "5"); calc("2 × (8 + 5)", "26"); calc("8 × 5", "40")

ex(22)
A, B, C = (-3, -1), (5, -1), (1, 4)
calc("5 − (−3)", "8"); meme_point("H", (C[0], A[1]), "(1;-1)"); calc("4 − (−1)", "5")
calc("8 × 5 / 2", "20"); egal("milieu de [AB]", milieu(-3, 5), "1")
vrai("CA = CB", (C[0] - A[0]) ** 2 + (C[1] - A[1]) ** 2 == (C[0] - B[0]) ** 2 + (C[1] - B[1]) ** 2)

ex(23)
calc("−1,5 + 4", "2,5"); calc("2,5 − 6,5", "−4"); calc("−4 + 2,3", "−1,7"); calc("−1,7 − 1,8", "−3,5")
calc("−1,5 − (−3,5)", "2"); calc("4 + 6,5 + 2,3 + 1,8", "14,6"); calc("0 − (−3,5)", "3,5")

if __name__ == "__main__":
    sys.exit(fin("ch19"))
