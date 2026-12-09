# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-19 : Le repère (fiches/f19.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, III = 3)."""
import sys
from outils import *


def distance(a, b):
    a, b = nb(a), nb(b)
    return max(a, b) - min(a, b)


def milieu(a, b):
    return (nb(a) + nb(b)) / 2


def sym_x(p):
    return (p[0], -p[1])


def sym_y(p):
    return (-p[0], p[1])


def sym_o(p):
    return (-p[0], -p[1])


# I. Droite graduée
ex(1)
calc("3 - (-4)", "7")                       # situation : montée de la température
calc("3 + 4", "7")
vrai("OD = 2,3 sur [Ox) -> abscisse 2,3", nb("2,3") > 0)
vrai("OE = 3,4 sur [Ox') -> abscisse -3,4", -nb("3,4") == nb("-3,4"))
# figure : A(-4), B(-2,5), C(4) sont dessinés en x = -4 ; -2.5 ; 4 (unité du dessin = 1)
vrai("figure : graduations de -4 à 4 contiennent A, B, C", all(-4 <= x <= 4 for x in (-4, -2.5, 4)))
ordre = sorted([("A", nb(-4)), ("B", nb("-2,5")), ("C", nb(4)), ("E", nb("-1,5")), ("F", nb("2,5")), ("G", nb(-3))], key=lambda t: t[1])
vrai("ordre A, G, B, E, F, C", "".join(n for n, _ in ordre) == "AGBEFC")
calc("3 - (-2)", "5"); calc("((-2) + 3)/2", "0,5")
egal("AB", distance(-3, "2,5"), "5,5"); egal("AC", distance(-3, "-0,5"), "2,5")
egal("AD", distance(-3, 5), "8"); egal("BC", distance("2,5", "-0,5"), "3")
egal("BD", distance("2,5", 5), "2,5"); egal("CD", distance("-0,5", 5), "5,5")
calc("-0,5 - (-3)", "2,5"); calc("-3 - (-0,5)", "-2,5")      # erreur fréquente citée
egal("EF", distance(-6, -1), "5"); egal("milieu EF", milieu(-6, -1), "-3,5")

# II. Repère dans le plan
ex(2)
vrai("hôtel (3 ; 2), gare (-2 ; -1)", (3, 2) != (2, 3))
# lecture des points de la figure (coordonnées TikZ = coordonnées du repère, unité 4,4 mm)
fig = {"A": (3, 0), "B": (0, 2), "C": (2, 1), "D": (-2, -3), "E": (-3, 1.5), "F": (1, -2)}
rep = {"A": (3, 0), "B": (0, 2), "C": (2, 1), "D": (-2, -3), "E": (-3, nb("1,5")), "F": (1, -2)}
for k in fig:
    vrai(f"point {k} lu {rep[k]}", nb(fig[k][0]) == nb(rep[k][0]) and nb(fig[k][1]) == nb(rep[k][1]))
vrai("tous les points dans la grille [-4 ; 4] x [-3 ; 3]", all(-4 <= x <= 4 and -3 <= y <= 3 for x, y in fig.values()))
vrai("G, H, K dans la grille", all(-4 <= x <= 4 and -3 <= y <= 3 for x, y in [(-1, -1.5), (-3, -2), (2, -3)]))
vrai("M(3 ; 2) dans la grille de la définition", -3 <= 3 <= 4 and -3 <= 2 <= 3)
M = (2, 3)
vrai("symétriques de (2 ; 3)", (sym_x(M), sym_y(M), sym_o(M)) == ((2, -3), (-2, 3), (-2, -3)))
# rectangle ABCD
A, B, C = (-2, 1), (3, 1), (3, -2)
D = (A[0], C[1])
vrai("D(-2 ; -2)", D == (-2, -2))
vrai("ABCD rectangle (côtés horizontaux et verticaux)", A[1] == B[1] and B[0] == C[0] and C[1] == D[1] and D[0] == A[0])
egal("AB", distance(-2, 3), "5"); egal("BC", distance(1, -2), "3")
vrai("symétrique de A / origine", sym_o(A) == (2, -1))
# évaluation formative
vrai("(0 ; -3) sur l'axe des ordonnées", (0, -3)[0] == 0)
vrai("(-5 ; 2) différent de (2 ; -5)", (-5, 2) != (2, -5))
vrai("sym / axe des ordonnées de (4 ; -1)", sym_y((4, -1)) == (-4, -1))

# III. Synthèse, évaluation, soutien
ex(3)
egal("AB", distance("-3,5", 2), "5,5"); egal("milieu", milieu("-3,5", 2), "-0,75")
vrai("F(-3 ; 0) sur l'axe des abscisses, G(0 ; 2,5) sur l'axe des ordonnées", (-3, 0)[1] == 0 and (0, 2.5)[0] == 0)
vrai("E(2 ; -1) sur aucun axe", 2 != 0 and -1 != 0)
vrai("symétriques de (-4 ; 1)", sym_x((-4, 1)) == (-4, -1) and sym_o((-4, 1)) == (4, -1))
A, B, C = (-1, 2), (4, 2), (4, -1)
vrai("D(-1 ; -1)", (A[0], C[1]) == (-1, -1))
egal("AB", distance(-1, 4), "5"); egal("BC", distance(2, -1), "3")
calc("5 - (-6)", "11"); egal("milieu PQ", milieu(-6, 5), "-0,5")
vrai("opposé de 3 = -3 et double de -1,5 = -3", -3 == -3 and 2 * nb("-1,5") == -3)
vrai("symétrique / origine de (-3 ; -3)", sym_o((-3, -3)) == (3, 3))

sys.exit(fin("f19"))
