# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-10 : Théorème de Pythagore
(fiches/f10.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *


def P(x, y):
    return sp.Matrix([nb(x), nb(y)])


def d(a, b):
    return sp.sqrt((a - b).dot(a - b))


def perp(a, s, b):
    return sp.simplify((a - s).dot(b - s)) == 0


def aire(pts):
    s = 0
    for i in range(len(pts)):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(sp.Rational(s) / 2)


def rectangle_par_cotes(a, b, c):
    """réciproque : le carré du plus grand côté est la somme des deux autres carrés"""
    x, y, z = sorted([nb(a), nb(b), nb(c)])
    return x**2 + y**2 == z**2


# I. Théorème de Pythagore
ex(1)
# situation : terrain 40 m x 30 m, dessin au 1/1000 (4 cm x 3 cm)
calc("40 + 30", "70")
A, B, C, D = P(0, 0), P(4, 0), P(4, 3), P(0, 3)
egal("dessin : diagonale (cm)", d(A, C), "5"); calc("5*1000/100", "50"); calc("70 - 50", "20")
vrai("dessin : angle droit en B", perp(A, B, C))
calc("40^2 + 30^2", "2500"); calc("1600 + 900", "2500"); calc("50^2", "2500")
# rappels
calc("3^2", "9"); calc("1,5^2", "2,25"); calc("0,6^2", "0,36"); calc("2,5^2", "6,25"); calc("7^2", "49")
# activité 1 : triangles construits (côtés de l'angle droit b, c ; hypoténuse a)
for b, c, a, s in ((3, 4, 5, "9+16"), (6, 8, 10, "36+64"), (5, 12, 13, "25+144")):
    Tb, Tc = P(0, b), P(c, 0)
    egal(f"activité 1 : hypoténuse mesurée {b}-{c}", d(Tb, Tc), a)
    calc(f"{a}^2", str(a * a)); calc(s, str(a * a)); calc(f"{b}^2 + {c}^2", str(a * a))
vrai("activité 1 : 5 != 3 + 4", 5 != 3 + 4)
# activité 2 : puzzle dans un carré de côté 7
calc("3*4/2", "6"); calc("7^2", "49"); calc("49 - 4*6", "25"); calc("49 - 24", "25"); calc("9 + 16", "25")
carre_int = [(3, 0), (7, 3), (4, 7), (0, 4)]
vrai("figure 1 : quadrilatère intérieur = carré d'aire 25", aire(carre_int) == 25
     and all(d(P(*carre_int[i]), P(*carre_int[(i + 1) % 4])) == 5 for i in range(4))
     and perp(P(0, 4), P(3, 0), P(7, 3)))
for tri in (((0, 0), (3, 0), (0, 4)), ((7, 0), (7, 3), (3, 0)), ((7, 7), (4, 7), (7, 3)), ((0, 7), (0, 4), (4, 7))):
    vrai(f"figure 1 : triangle {tri} d'aire 6", aire(tri) == 6)
vrai("figure 2 : deux carrés 9 et 16", aire(((0, 0), (3, 0), (3, 3), (0, 3))) == 9
     and aire(((3, 3), (7, 3), (7, 7), (3, 7))) == 16)
for tri in (((3, 0), (7, 0), (7, 3)), ((3, 0), (7, 3), (3, 3)), ((0, 3), (3, 7), (0, 7)), ((0, 3), (3, 3), (3, 7))):
    vrai(f"figure 2 : triangle {tri} d'aire 6", aire(tri) == 6)
# figure du théorème : A(0;0), B(3,2;2,4), C(-1,8;2,4)
A, B, C = P(0, 0), P("3,2", "2,4"), P("-1,8", "2,4")
vrai("figure théorème : angle droit en A", perp(B, A, C))
vrai("figure théorème : BC² = AB² + AC²", d(B, C)**2 == d(A, B)**2 + d(A, C)**2)
# exemple, exercices
calc("9^2 + 12^2", "225"); calc("81 + 144", "225"); calc("15^2", "225")
calc("48^2", "2304"); calc("36^2", "1296"); calc("2304 + 1296", "3600"); calc("60^2", "3600")
vrai("erreur fréquente 9 + 12 = 21 != 15", 9 + 12 == 21)
# devoir
calc("2,4^2 + 0,7^2", "6,25"); calc("5,76 + 0,49", "6,25"); calc("2,5^2", "6,25")
calc("1,2^2 + 0,5^2", "1,69"); calc("1,44 + 0,25", "1,69"); calc("1,3^2", "1,69")

# II. Racine carrée et calcul d'un côté
ex(2)
calc("1,4^2", "1,96"); calc("1,5^2", "2,25"); calc("1,41^2", "1,9881"); calc("1,42^2", "2,0164")
vrai("1,41 < sqrt(2) < 1,42", nb("1,41") < sp.sqrt(2) < nb("1,42"))
approx("sqrt(2)", "1,414", 0.0005); approx("sqrt(2)", "1,41", 0.005)
calc("sqrt(49)", "7"); calc("sqrt(0,36)", "0,6"); calc("sqrt(1)", "1"); calc("sqrt(0)", "0")
calc("sqrt(5)^2", "5"); approx("sqrt(52)", "7,2", 0.05)
calc("sqrt(64)", "8"); calc("sqrt(0,25)", "0,5")
# méthode
calc("10^2 - 6^2", "64"); calc("100 - 36", "64"); calc("sqrt(64)", "8")
calc("4^2 + 6^2", "52"); calc("16 + 36", "52"); approx("sqrt(52)", "7,21", 0.005)
# exercice 1 : échelle de 4 m, pied à 1,2 m
calc("4^2 - 1,2^2", "14,56"); calc("16 - 1,44", "14,56"); approx("sqrt(14,56)", "3,82", 0.005)
O, Pp, H = P(0, 0), P("1,2", 0), P(0, "3,816")
approx(d(Pp, H), "4", 0.001)
vrai("figure échelle : angle droit au pied du mur", perp(Pp, O, H))
# exercice 2 : feuille A4
calc("21^2", "441"); calc("29,7^2", "882,09"); calc("441 + 882,09", "1323,09"); approx("sqrt(1323,09)", "36,4", 0.05)
# exercice 3
calc("6,5^2 - 2,5^2", "36"); calc("42,25 - 6,25", "36"); calc("sqrt(36)", "6")
# évaluation formative
calc("sqrt(81)", "9"); calc("5^2 + 7^2", "74"); calc("25 + 49", "74"); approx("sqrt(74)", "8,6", 0.05)
calc("13^2 - 5^2", "144"); calc("169 - 25", "144"); calc("sqrt(144)", "12")
# devoir : arbre brisé
calc("2,4^2", "5,76"); calc("3,2^2", "10,24"); calc("5,76 + 10,24", "16"); calc("sqrt(16)", "4"); calc("2,4 + 4", "6,4")

# III. Réciproque
ex(3)
calc("6^2 + 8^2", "100"); calc("36 + 64", "100"); calc("10^2", "100")
calc("4^2 + 6^2", "52"); calc("16 + 36", "52"); calc("7^2", "49"); vrai("52 != 49", 52 != 49)
vrai("T2 (4 ; 6 ; 7) non rectangle", not rectangle_par_cotes(4, 6, 7))
calc("3^2 + 4^2", "25"); calc("9 + 16", "25"); calc("5^2", "25")
R, S, T = P(0, 0), P(12, 0), P(0, 5)
egal("figure réciproque : ST", d(S, T), "13"); vrai("figure réciproque : angle droit en R", perp(S, R, T))
calc("5^2 + 12^2", "13^2")
# exercice 1
calc("9^2 + 12^2", "225"); calc("81 + 144", "225"); calc("15^2", "225")
calc("7^2 + 8^2", "113"); calc("49 + 64", "113"); calc("11^2", "121"); vrai("b) non rectangle", not rectangle_par_cotes(7, 11, 8))
calc("2,5^2 + 6^2", "42,25"); calc("6,25 + 36", "42,25"); calc("6,5^2", "42,25")
vrai("c) plus grand côté HK, angle droit en G", nb("6,5") > 6 > nb("2,5"))
# exercice 2 : cadre
calc("0,9^2 + 1,2^2", "2,25"); calc("0,81 + 1,44", "2,25"); calc("1,5^2", "2,25")
# évaluation formative
calc("29^2", "841"); calc("20^2 + 21^2", "841"); calc("400 + 441", "841")

# IV. Synthèse, évaluation, soutien
ex(4)
calc("9^2 + 12^2", "225"); calc("sqrt(225)", "15")
calc("10^2 - 7^2", "51"); calc("100 - 49", "51"); approx("sqrt(51)", "7,1", 0.05)
calc("8^2 + 15^2", "289"); calc("64 + 225", "289"); calc("17^2", "289")
calc("6^2 + 9^2", "117"); calc("36 + 81", "117"); calc("11^2", "121"); vrai("117 != 121", 117 != 121)
calc("5^2 + 5^2", "50"); calc("25 + 25", "50"); approx("sqrt(50)", "7,07", 0.005)
calc("20^2 + 48^2", "2704"); calc("400 + 2304", "2704"); calc("52^2", "2704")
calc("6^2 - 3^2", "27"); approx("sqrt(27)", "5,2", 0.05)

sys.exit(fin("f10"))
