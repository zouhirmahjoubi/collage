# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-3 : Le repère dans le plan (fiches/f12.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *


def R(v):
    return sp.nsimplify(v, rational=True)


def mil(A, B):
    return (R(A[0] + B[0]) / 2, R(A[1] + B[1]) / 2)


def vec(A, B):
    return (R(B[0] - A[0]), R(B[1] - A[1]))


def dist(A, B):
    u = vec(A, B)
    return sp.sqrt(u[0]**2 + u[1]**2)


def egal_couple(desc, calcule, attendu):
    vrai(f"{desc} = {attendu}", tuple(sp.simplify(R(a) - nb(b)) for a, b in zip(calcule, attendu)) == (0, 0))


# I. Coordonnées d'un point, milieu
ex(1)
S, P = (-1, 2), (5, -6)
egal_couple("milieu de [SP]", mil(S, P), ("2", "-2"))
egal("SP", dist(S, P), "10")
calc("10*100", "1000")
vrai("milieu de [SP] sur un nœud", all(c == int(c) for c in mil(S, P)))
# figure : points dans le cadre -4..5 x -3..4
for M in ((2, 3), (-3, 1), (0, -2), (4, 0)):
    vrai(f"figure : {M} dans le quadrillage", -4 <= M[0] <= 5 and -3 <= M[1] <= 4)
vrai("largeur figure repère <= 45 mm", 9.4 * 3.2 <= 45)
egal_couple("milieu A(2;5) B(-4;1)", mil((2, 5), (-4, 1)), ("-1", "3"))
calc("(2-4)/2", "-1"); calc("(5+1)/2", "3"); calc("(-1+5)/2", "2"); calc("(2-6)/2", "-2")
egal_couple("milieu de [OA], A(6;-4)", mil((0, 0), (6, -4)), ("3", "-2"))
# application
egal_couple("K milieu de A(3;-1) B(-5;7)", mil((3, -1), (-5, 7)), ("-1", "3"))
solution("(1 + x)/2 = 3", "5"); solution("(4 + x)/2 = 1", "-2")
egal_couple("milieu de [EF], F(5;-2)", mil((1, 4), (5, -2)), ("3", "1"))
# évaluation
egal_couple("milieu M(-2;4) N(6;0)", mil((-2, 4), (6, 0)), ("2", "2"))

# II. Coordonnées d'un vecteur
ex(2)
egal_couple("AB, A(1;2) B(4;-3)", vec((1, 2), (4, -3)), ("3", "-5"))
egal_couple("BA", vec((4, -3), (1, 2)), ("-3", "5"))
calc("4-1", "3"); calc("-3-2", "-5")
# parallélogramme ABCD
A, B, C, D = (-1, 2), (3, 4), (5, 1), (1, -1)
egal_couple("AB", vec(A, B), ("4", "2"))
egal_couple("DC", vec(D, C), ("4", "2"))
solution("5 - x = 4", "1"); solution("1 - y = 2", "-1", "y")
egal_couple("milieu [AC]", mil(A, C), ("2", "1,5"))
egal_couple("milieu [BD]", mil(B, D), ("2", "1,5"))
# devoir
egal_couple("EF", vec((2, -3), (-1, 5)), ("-3", "8"))
egal_couple("EG(4;1) => G", vec((2, -3), (6, -2)), ("4", "1"))
# figure vecteur : A(1;2), B(4;-3) dans 0..5 x -4..3
vrai("figure vecteur dans le quadrillage", 0 <= 1 <= 5 and -4 <= -3 <= 3)

# III. Somme et produit
ex(3)
A, B, C = (1, 2), (4, 3), (6, -1)
egal_couple("AB", vec(A, B), ("3", "1")); egal_couple("BC", vec(B, C), ("2", "-4")); egal_couple("AC", vec(A, C), ("5", "-3"))
vrai("AB + BC = AC", tuple(a + b for a, b in zip(vec(A, B), vec(B, C))) == vec(A, C))
u, v = (2, -3), (-1, 5)
egal_couple("u + v", (u[0] + v[0], u[1] + v[1]), ("1", "2"))
egal_couple("u - v", (u[0] - v[0], u[1] - v[1]), ("3", "-8"))
egal_couple("v - u", (v[0] - u[0], v[1] - u[1]), ("-3", "8"))
egal_couple("3u", (3 * u[0], 3 * u[1]), ("6", "-9"))
egal_couple("-2v", (-2 * v[0], -2 * v[1]), ("2", "-10"))
egal_couple("2u - 3v", (2 * u[0] - 3 * v[0], 2 * u[1] - 3 * v[1]), ("7", "-21"))
calc("4+3", "7"); calc("-6-15", "-21")
# application
A, B, C = (1, 1), (3, -2), (-1, 4)
AB, AC = vec(A, B), vec(A, C)
egal_couple("AB", AB, ("2", "-3")); egal_couple("AC", AC, ("-2", "3"))
egal_couple("AB + AC", (AB[0] + AC[0], AB[1] + AC[1]), ("0", "0"))
egal_couple("A milieu de [BC]", mil(B, C), ("1", "1"))
egal_couple("2AB - AC", (2 * AB[0] - AC[0], 2 * AB[1] - AC[1]), ("6", "-9"))
egal_couple("M : AM = 2AB", (A[0] + 2 * AB[0], A[1] + 2 * AB[1]), ("5", "-5"))

# IV. Distance
ex(4)
egal("AB, A(1;2) B(4;6)", dist((1, 2), (4, 6)), "5")
calc("3^2 + 4^2", "25")
vrai("H(4;2) : AH = 3, HB = 4", dist((1, 2), (4, 2)) == 3 and dist((4, 2), (4, 6)) == 4)
egal("EF, E(-2;3) F(2;-1)", dist((-2, 3), (2, -1)), "4sqrt(2)")
calc("sqrt(4^2 + (-4)^2)", "sqrt(32)"); calc("sqrt(32)", "4sqrt(2)")
egal_couple("vecteur EF", vec((-2, 3), (2, -1)), ("4", "-4"))
egal("OA, A(3;-4)", dist((0, 0), (3, -4)), "5")
A, B, C = (1, 1), (5, 3), (-1, 5)
egal("AB", dist(A, B), "2sqrt(5)"); egal("AC", dist(A, C), "2sqrt(5)"); egal("BC", dist(B, C), "2sqrt(10)")
calc("sqrt(20)", "2sqrt(5)"); calc("sqrt(40)", "2sqrt(10)")
vrai("AB^2 + AC^2 = BC^2 = 40", dist(A, B)**2 + dist(A, C)**2 == dist(B, C)**2 == 40)
calc("(-6)^2", "36")
egal("MN, M(2;-1) N(-1;3)", dist((2, -1), (-1, 3)), "5")
calc("sqrt((-3)^2 + 4^2)", "5")
calc("sqrt(6^2 + (-8)^2)", "10")
calc("sqrt(3^2+4^2)", "5"); vrai("5 != 7", 5 != 3 + 4)

# V. Synthèse, évaluation, soutien
ex(5)
A, B, C = (-2, 1), (4, 3), (2, -3)
egal_couple("I milieu [AB]", mil(A, B), ("1", "2"))
egal_couple("AB", vec(A, B), ("6", "2")); egal_couple("AC", vec(A, C), ("4", "-4"))
D = (-4, -5)
vrai("ABCD : AB = DC", vec(A, B) == vec(D, C))
vrai("ABCD : milieux de [AC] et [BD]", mil(A, C) == mil(B, D))
egal("AB", dist(A, B), "2sqrt(10)"); egal("AC", dist(A, C), "4sqrt(2)"); egal("BC", dist(B, C), "2sqrt(10)")
vrai("ABC non rectangle", all(x**2 + y**2 != z**2 for x, y, z in (
    (dist(A, B), dist(B, C), dist(A, C)), (dist(A, B), dist(A, C), dist(B, C)), (dist(A, C), dist(B, C), dist(A, B)))))
u, v = (2, -1), (-3, 4)
egal_couple("u + v", (u[0] + v[0], u[1] + v[1]), ("-1", "3"))
egal_couple("2u - v", (2 * u[0] - v[0], 2 * u[1] - v[1]), ("7", "-6"))
# soutien
egal_couple("milieu A(-3;2) B(1;-4)", mil((-3, 2), (1, -4)), ("-1", "-1"))
egal_couple("AB", vec((-3, 2), (1, -4)), ("4", "-6"))
# approfondissement : carré
A, B, C, D = (1, 1), (5, 3), (3, 7), (-1, 5)
vrai("AB = DC", vec(A, B) == vec(D, C))
egal("AB", dist(A, B), "2sqrt(5)"); egal("AD", dist(A, D), "2sqrt(5)")
egal("BD^2", dist(B, D)**2, "40")
vrai("BD^2 = AB^2 + AD^2", dist(B, D)**2 == dist(A, B)**2 + dist(A, D)**2)

sys.exit(fin("f12"))
