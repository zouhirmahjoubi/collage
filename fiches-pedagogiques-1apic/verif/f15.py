# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-15 : Quadrilatères particuliers
(fiches/f15.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import math
import sys
import sympy as sp
from outils import *


def P(x, y):
    return sp.Matrix([nb(x), nb(y)])


def d(a, b):
    return sp.sqrt((a - b).dot(a - b))


def milieu(a, b):
    return (a + b) / 2


def colin(u, v):
    return sp.simplify(u[0] * v[1] - u[1] * v[0]) == 0


def est_pg(a, b, c, dd):
    return (b - a) == (c - dd)


def angle_droit(sommet, p, q):
    return (p - sommet).dot(q - sommet) == 0


def trait_sur(p, q, a, b, au_milieu=True):
    """petit trait [pq] perpendiculaire à [ab], centré sur [ab] (au milieu si demandé)"""
    m = milieu(p, q)
    u, v = q - p, b - a
    perp = abs(float(u.dot(v))) / float(sp.sqrt(u.dot(u) * v.dot(v))) < 0.02
    sur = abs(float(v[0] * (m - a)[1] - v[1] * (m - a)[0])) / float(sp.sqrt(v.dot(v))) < 0.01
    t = float((m - a).dot(v) / v.dot(v))
    if au_milieu:
        return perp and float(d(m, milieu(a, b))) < 0.01
    return perp and sur and 0 < t < 1


def angle_deg(sommet, p, q):
    u, v = p - sommet, q - sommet
    c = float(u.dot(v)) / math.sqrt(float(u.dot(u)) * float(v.dot(v)))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def sym_axe(m, a, b):
    """symétrique de m par rapport à la droite (ab)"""
    u = b - a
    h = a + u * ((m - a).dot(u) / u.dot(u))
    return 2 * h - m


# Situation : cadre 1,2 m x 0,9 m, diagonales 1,5 m
ex(0)
calc("2 × (1,2 + 0,9)", "4,2")
vrai("le cadre rectangle 1,2 x 0,9 a bien des diagonales de 1,5 m", nb("1,2") ** 2 + nb("0,9") ** 2 == nb("1,5") ** 2)

# I. Rectangle
ex(1)
A, B, C, D, O = P(0, 0), P(4, 0), P(4, "2,4"), P(0, "2,4"), P(2, "1,2")
vrai("figure : ABCD parallélogramme", est_pg(A, B, C, D))
vrai("quatre angles droits", angle_droit(A, B, D) and angle_droit(B, A, C) and angle_droit(C, B, D) and angle_droit(D, A, C))
vrai("O milieu des diagonales", milieu(A, C) == O and milieu(B, D) == O)
vrai("AC = BD", d(A, C) == d(B, D))
for p, q, s in ((("0,933", "0,711"), ("1,067", "0,489"), A), (("2,933", "0,489"), ("3,067", "0,711"), B),
                (("3,067", "1,689"), ("2,933", "1,911"), C), (("1,067", "1,911"), ("0,933", "1,689"), D)):
    vrai("codage de la demi-diagonale [O..]", trait_sur(P(*p), P(*q), O, s))
vrai("axe (D1) x = 2 : B symétrique de A, C de D", sym_axe(A, P(2, 0), P(2, 1)) == B and sym_axe(D, P(2, 0), P(2, 1)) == C)
vrai("axe (D2) y = 1,2 : D symétrique de A, C de B", sym_axe(A, P(0, "1,2"), P(1, "1,2")) == D and sym_axe(B, P(0, "1,2"), P(1, "1,2")) == C)
vrai("la diagonale (AC) n'est pas un axe (B n'a pas son symétrique sur le rectangle)",
     sym_axe(B, A, C) not in (A, B, C, D))
calc("9 ÷ 2", "4,5")
calc("2 × (7,2 + 5,4)", "25,2")
calc("7,2 × 5,4", "38,88")
vrai("rectangle 7,2 x 5,4 : diagonale 9", nb("7,2") ** 2 + nb("5,4") ** 2 == 81)
calc("180 - 32 - 32", "116")
calc("180 - 116", "64")
# figure de contrôle : rectangle 7,2 x 5,4 n'a pas OAB = 32° ; on vérifie seulement la cohérence de l'énoncé
vrai("exercice 2 : un rectangle avec OAB = 32° existe (0 < 32 < 90)", 0 < 32 < 90)
# exercice 3 : ABC rectangle en A, D symétrique de A par rapport à I milieu de [BC]
A3, B3, C3 = P(0, 0), P(5, 0), P(0, 3)
I3 = milieu(B3, C3)
D3 = 2 * I3 - A3
vrai("ex 3 : ABDC parallélogramme", est_pg(A3, B3, D3, C3))
vrai("ex 3 : ABDC a quatre angles droits", angle_droit(A3, B3, C3) and angle_droit(B3, A3, D3) and angle_droit(D3, B3, C3))
calc("2 × (24 + 15)", "78")
calc("24 × 15", "360")
calc("78 × 45", "3510")

# II. Losange
ex(2)
A, B, C, D, O = P("-2,4", 0), P(0, "-1,6"), P("2,4", 0), P(0, "1,6"), P(0, 0)
vrai("figure : quatre côtés égaux", d(A, B) == d(B, C) == d(C, D) == d(D, A))
vrai("diagonales perpendiculaires en O", angle_droit(O, C, D))
vrai("O milieu des diagonales", milieu(A, C) == O and milieu(B, D) == O)
for p, q, a, b in ((("-1,272", "-0,908"), ("-1,128", "-0,692"), A, B), (("1,272", "-0,908"), ("1,128", "-0,692"), B, C),
                   (("1,272", "0,908"), ("1,128", "0,692"), C, D), (("-1,272", "0,908"), ("-1,128", "0,692"), D, A)):
    vrai("codage d'un côté", trait_sur(P(*p), P(*q), a, b))
vrai("axe (AC) : D symétrique de B", sym_axe(B, A, C) == D)
vrai("axe (BD) : C symétrique de A", sym_axe(A, B, D) == C)
calc("8 ÷ 2", "4")
calc("6 ÷ 2", "3")
calc("4 × 5", "20")
vrai("losange EFGH : EI² + FI² = EF² (4, 3, 5)", 4 ** 2 + 3 ** 2 == 5 ** 2)
calc("8 × 6 ÷ 2", "24")
egal("aire du losange = 2 triangles de base EG et de hauteur FI", sp.Rational(1, 2) * 8 * 3 * 2, 24)
calc("4 × 15", "60")
calc("24 × 18 ÷ 2", "216")
vrai("carreau : demi-diagonales 12 et 9, côté 15", 12 ** 2 + 9 ** 2 == 15 ** 2)
calc("1,08 × 10000", "10800")
calc("10800 ÷ 216", "50")
# exercice 6 : ABC isocèle en A
A6, B6, C6 = P(0, 4), P(-3, 0), P(3, 0)
M6 = milieu(B6, C6)
E6 = 2 * M6 - A6
vrai("ex 6 : ABEC parallélogramme", est_pg(A6, B6, E6, C6))
vrai("ex 6 : ABEC losange", d(A6, B6) == d(B6, E6) == d(E6, C6) == d(C6, A6))
# exercice 7 : AHB rectangle en H
H7, A7, B7 = P(0, 0), P(-3, 0), P(0, 2)
C7, D7 = 2 * H7 - A7, 2 * H7 - B7
vrai("ex 7 : ABCD losange", est_pg(A7, B7, C7, D7) and d(A7, B7) == d(B7, C7))
# angles du losange : ABC = 70°
Bl = P(0, 0)
Al = sp.Matrix([math.cos(math.radians(35)), math.sin(math.radians(35))]) * 3
Cl = sp.Matrix([math.cos(math.radians(-35)), math.sin(math.radians(-35))]) * 3
Dl = Al + Cl - Bl
Ol = milieu(Al, Cl)
vrai("losange de contrôle : ABC = 70°", abs(angle_deg(Bl, Al, Cl) - 70) < 1e-9)
vrai("AOB = 90°", abs(angle_deg(Ol, Al, Bl) - 90) < 1e-9)
vrai("ABO = 35°", abs(angle_deg(Bl, Al, Ol) - 35) < 1e-9)
vrai("BAO = 55°", abs(angle_deg(Al, Bl, Ol) - 55) < 1e-9)
vrai("BAD = 110°", abs(angle_deg(Al, Bl, Dl) - 110) < 1e-9)
vrai("ADC = 70°", abs(angle_deg(Dl, Al, Cl) - 70) < 1e-9)
calc("70 ÷ 2", "35")
calc("180 - 90 - 35", "55")
calc("2 × 55", "110")

# III. Carré
ex(3)
A, B, C, D, O = P(0, 0), P(3, 0), P(3, 3), P(0, 3), P("1,5", "1,5")
vrai("figure : carré (côtés égaux, angle droit, parallélogramme)",
     est_pg(A, B, C, D) and d(A, B) == d(B, C) and angle_droit(A, B, D))
vrai("diagonales égales et perpendiculaires", d(A, C) == d(B, D) and (C - A).dot(D - B) == 0)
for p, q, a, b in ((("0,9", "-0,13"), ("0,9", "0,13"), A, B), (("3,13", "0,9"), ("2,87", "0,9"), B, C),
                   (("2,1", "3,13"), ("2,1", "2,87"), C, D), (("-0,13", "2,1"), ("0,13", "2,1"), D, A)):
    vrai("codage d'un côté (décalé pour ne pas toucher l'axe)", trait_sur(P(*p), P(*q), a, b, au_milieu=False))
axes = ((P("1,5", "-0,5"), P("1,5", "3,5")), (P("-0,5", "1,5"), P("3,5", "1,5")),
        (P("-0,25", "-0,25"), P("3,25", "3,25")), (P("-0,25", "3,25"), P("3,25", "-0,25")))
for a, b in axes:
    vrai("axe du carré : passe par O et échange les sommets",
         colin(b - a, O - a) and {tuple(sym_axe(s, a, b)) for s in (A, B, C, D)} == {tuple(s) for s in (A, B, C, D)})
# exercice 9 : ABC rectangle isocèle en A
A9, B9, C9 = P(0, 0), P(3, 0), P(0, 3)
I9 = milieu(B9, C9)
D9 = 2 * I9 - A9
vrai("ex 9 : ABDC carré", est_pg(A9, B9, D9, C9) and angle_droit(A9, B9, C9) and d(A9, B9) == d(A9, C9))
calc("78 ÷ 4", "19,5")
calc("19,5 × 19,5", "380,25")
vrai("380,25 > 360", nb("380,25") > 360)
calc("4 × 4,5", "18")
calc("4,5 × 4,5", "20,25")

# IV. Évaluation
ex(4)
calc("10 ÷ 2", "5")
calc("4 × 6", "24")
calc("4 × 4", "16")
calc("4 × 4", "16")

sys.exit(fin("f15"))
