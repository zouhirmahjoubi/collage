# -*- coding: utf-8 -*-
"""Vérification des calculs et des figures de la fiche S2-11 : Cosinus d'un angle aigu
(fiches/f11.tex). Valeurs exactes avec sympy ; les cosinus d'angles non remarquables et les
angles sont comparés aux valeurs arrondies imprimées, avec la tolérance de l'arrondi annoncé
(demi-unité du dernier chiffre). Les numéros ex() suivent les parties de la fiche."""
import sys
import sympy as sp
from outils import *


def P(x, y):
    return sp.Matrix([nb(x), nb(y)])


def d(a, b):
    return sp.sqrt((a - b).dot(a - b))


def perp(a, s, b):
    return sp.simplify((a - s).dot(b - s)) == 0


def cosd(a):
    """cosinus d'un angle en degrés (valeur exacte sympy)"""
    return sp.cos(sp.rad(nb(a)))


def acosd(x):
    """angle en degrés dont le cosinus vaut x"""
    return sp.deg(sp.acos(nb(x)))


def angle(a, s, b):
    """mesure en degrés de l'angle aSb"""
    u, v = a - s, b - s
    return sp.deg(sp.acos(u.dot(v) / sp.sqrt(u.dot(u) * v.dot(v))))


# I. Cosinus d'un angle aigu
ex(1)
# situation : échelle de 6 m à 75° ; figure O(0;0), P(1,553;0), H(0;5,796)
O, Pp, H = P(0, 0), P("1,553", 0), P(0, "5,796")
approx(d(Pp, H), "6", 0.001)
approx(angle(H, Pp, O), "75", 0.02)
vrai("figure situation : angle droit en O", perp(Pp, O, H))
approx(6 * cosd(75), "1,55", 0.005)
vrai("mesure sur le dessin entre 1,5 et 1,6 cm", nb("1,5") < 6 * cosd(75) < nb("1,6"))
# activité 1 : angle de 60°, AN = AM / cos 60° = 2 AM
calc("cos(pi/3)", "0,5")
for am, an in ((2, 4), (3, 6), (4, 8)):
    egal(f"activité 1 : AN pour AM = {am}", sp.simplify(am / cosd(60)), an)
    calc(f"{am}/{an}", "0,5")
# figure : M(1,5;0), N(1,5;2,598), M2(2,5;0), N2(2,5;4,33), demi-droite [Ay) jusqu'à (2,8;4,85)
for m, n in ((P("1,5", 0), P("1,5", "2,598")), (P("2,5", 0), P("2,5", "4,33"))):
    approx(angle(m, P(0, 0), n), "60", 0.01)
    vrai("figure activité : angle droit en M", perp(P(0, 0), m, n))
approx(angle(P(1, 0), P(0, 0), P("2,8", "4,85")), "60", 0.01)
# figure de la définition : A(0;0), B(4;0), C(0;3)
A, B, C = P(0, 0), P(4, 0), P(0, 3)
vrai("figure définition : angle droit en A", perp(B, A, C))
egal("figure définition : cos B = AB/BC", d(A, B) / d(B, C), "4/5")
vrai("figure définition : 0 < cos B < 1", 0 < d(A, B) / d(B, C) < 1)
approx(cosd(45), "0,707", 0.0005)
# application
calc("6/10", "0,6"); calc("8/10", "0,8"); calc("6^2 + 8^2", "10^2")
approx(cosd(30), "0,866", 0.0005); approx(cosd(72), "0,309", 0.0005)
vrai("cos 72 < cos 30", cosd(72) < cosd(30))

# II. Calculer une longueur
ex(2)
approx(6 * cosd(75), "1,55", 0.005); vrai("OP < 6", 6 * cosd(75) < 6)
approx(8 * cosd(35), "6,55", 0.005)
approx(5 / cosd(50), "7,78", 0.005)
approx(30 * cosd(50), "19,3", 0.05)
approx(7 / cosd(28), "7,93", 0.005)
egal("exercice 3 : 12 cos 60", sp.simplify(12 * cosd(60)), "6"); calc("12*0,5", "6")
approx(5 / cosd(6), "5,03", 0.005)

# III. Calculer un angle
ex(3)
approx(acosd("0,6"), "53,1", 0.05)
calc("2/6", "1/3"); approx(acosd("1/3"), "70,5", 0.05); vrai("70,5 < 75", acosd("1/3") < 75)
calc("2,4/3,2", "0,75"); approx(acosd("0,75"), "41,4", 0.05)
calc("4,5/7,5", "0,6"); approx(acosd("0,6"), "53,1", 0.05)
calc("90 - 53,1", "36,9"); approx(acosd("0,8"), "36,9", 0.05)   # cos C = 6/7,5 avec AC = 6
calc("sqrt(7,5^2 - 4,5^2)", "6"); calc("6/7,5", "0,8")

# IV. Synthèse, évaluation, soutien
ex(4)
calc("12/15", "0,8"); calc("15^2 - 12^2", "81"); calc("225 - 144", "81"); calc("sqrt(81)", "9"); calc("9/15", "0,6")
approx(9 * cosd(40), "6,89", 0.005)
approx(4 / cosd(65), "9,46", 0.005)
approx(acosd("3/7"), "64,6", 0.05)
calc("10*0,5", "5"); egal("cos B = 0,5 donne 60°", acosd("0,5"), "60")
calc("sqrt(1^2 + 1^2)", "sqrt(2)"); egal("cos 45 = 1/sqrt(2)", sp.simplify(cosd(45) - 1 / sp.sqrt(2)), "0")
approx(1 / sp.sqrt(2), "0,707", 0.0005)
approx(2 * cosd(30), "1,73", 0.005); vrai("cos 60 != 2 cos 30", sp.simplify(cosd(60) - 2 * cosd(30)) != 0)

sys.exit(fin("f11"))
