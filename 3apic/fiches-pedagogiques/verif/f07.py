# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-7 : Calcul trigonométrique (fiches/f07.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *

deg = lambda a: sp.rad(nb(a))
cos = lambda a: sp.cos(deg(a))
sin = lambda a: sp.sin(deg(a))
tan = lambda a: sp.tan(deg(a))


def angle(P, S, Q):
    """Mesure en degrés de l'angle PSQ (coordonnées exactes)."""
    u = sp.Matrix([nb(P[0]) - nb(S[0]), nb(P[1]) - nb(S[1])])
    v = sp.Matrix([nb(Q[0]) - nb(S[0]), nb(Q[1]) - nb(S[1])])
    return sp.deg(sp.acos(u.dot(v) / (u.norm() * v.norm())))


def dist(P, Q):
    return sp.sqrt((nb(P[0]) - nb(Q[0]))**2 + (nb(P[1]) - nb(Q[1]))**2)


# I. Rapports trigonométriques
ex(1)
# situation : figure O(0;0), P(12;0), T(12;8,4) : angle TOP ≈ 35°
approx(angle((12, nb("8,4")), (0, 0), (12, 0)), "35", 0.02)
vrai("figure arbre : angle droit en P", angle((0, 0), (12, 0), (12, nb("8,4"))) == 90)
approx(12 * tan(35), "8,40", 0.005); approx(12 * tan(35) / 200 * 100, "4,2", 0.01)
# activité 1 : A(0;0), B(4;0), C(4;3), B'(8;0), C'(8;6)
A, B, C, B1, C1 = (0, 0), (4, 0), (4, 3), (8, 0), (8, 6)
egal("AC", dist(A, C), "5"); egal("AC'", dist(A, C1), "10")
calc("4/5", "8/10"); calc("4/5", "0,8"); calc("3/5", "6/10"); calc("3/5", "0,6"); calc("3/4", "6/8"); calc("3/4", "0,75")
vrai("C, C' alignés avec A", sp.simplify(nb(C[1]) * nb(C1[0]) - nb(C[0]) * nb(C1[1])) == 0)
# figure vocabulaire : A(0;0), B(4,5;0), C(0;3)
vrai("figure vocabulaire : angle droit en A", angle((nb("4,5"), 0), (0, 0), (0, 3)) == 90)
# exemple EFG : 5, 12, 13
calc("5^2 + 12^2", "13^2")
# exercice : AB = 6, BC = 10
calc("sqrt(100 - 36)", "8"); calc("6/10", "0,6"); calc("8/10", "0,8"); calc("8/6", "4/3"); calc("6/8", "3/4")
# calculatrice
approx(cos(40), "0,766", 0.0005); approx(sin(25), "0,423", 0.0005); approx(tan(70), "2,747", 0.0005)
approx(sp.deg(sp.acos(nb("0,6"))), "53,1", 0.05); approx(sp.deg(sp.atan(nb("0,75"))), "36,9", 0.05)
egal("cos 60°", cos(60), "0,5")
approx(8 * cos(40), "6,13", 0.005); approx(8 * sin(40), "5,14", 0.005)
# devoir
approx(5 * tan(28), "2,7", 0.05); calc("90 - 28", "62")

# II. Relations
ex(2)
calc("0,6^2 + 0,8^2", "1"); calc("0,36 + 0,64", "1"); calc("0,8/0,6", "4/3")
calc("(5/13)^2 + (12/13)^2", "1"); calc("(12/13)/(5/13)", "12/5")
for a in (17, 40, 70):
    vrai(f"cos²+sin² = 1 ({a}°)", sp.simplify(cos(a)**2 + sin(a)**2 - 1) == 0)
    vrai(f"tan = sin/cos ({a}°)", sp.simplify(tan(a) - sin(a) / cos(a)) == 0)
approx(tan(70), "2,747", 0.0005)
calc("1 - 0,8^2", "0,36"); calc("sqrt(0,36)", "0,6"); calc("0,6/0,8", "0,75")
calc("1 - (sqrt(5)/3)^2", "4/9"); calc("sqrt(4/9)", "2/3"); calc("(sqrt(5)/3)/(2/3)", "sqrt(5)/2")
calc("sqrt(1 - (1/3)^2)", "2sqrt(2)/3"); calc("(2sqrt(2)/3)/(1/3)", "2sqrt(2)")
x = sp.Symbol("x")
vrai("A = 2", sp.simplify((sp.cos(x) + sp.sin(x))**2 + (sp.cos(x) - sp.sin(x))**2 - 2) == 0)
vrai("B = sin x", sp.simplify(sp.cos(x) * sp.tan(x) - sp.sin(x)) == 0)
calc("1 - 0,28^2", "0,9216"); calc("sqrt(0,9216)", "0,96")
vrai("1 - sin² = cos²", sp.simplify(1 - sp.sin(x)**2 - sp.cos(x)**2) == 0)

# III. Angles complémentaires, angles particuliers
ex(3)
vrai("sin 50 = cos 40", sp.simplify(sin(50) - cos(40)) == 0)
vrai("cos 20 = sin 70", sp.simplify(cos(20) - sin(70)) == 0)
approx(tan(25) * tan(65), "1", 1e-12)
approx(cos(20)**2 + cos(70)**2, "1", 1e-12)
approx(sin(35) - cos(55) + tan(25) * tan(65), "1", 1e-12)
approx(sin(15)**2 + sin(75)**2, "1", 1e-12)
for a, c, s, t in ((30, "sqrt(3)/2", "1/2", "sqrt(3)/3"), (45, "sqrt(2)/2", "sqrt(2)/2", "1"),
                   (60, "1/2", "sqrt(3)/2", "sqrt(3)")):
    egal(f"cos {a}", cos(a), c); egal(f"sin {a}", sin(a), s); egal(f"tan {a}", tan(a), t)
calc("sqrt(1^2 + 1^2)", "sqrt(2)"); calc("sqrt(2^2 - 1^2)", "sqrt(3)")
# figure demi-triangle équilatéral : E(1,4;0), F(3,4;0), G(2,4;1,732), K(2,4;0)
approx(dist((nb("1,4"), 0), (nb("2,4"), nb("1,732"))), "2", 0.001)
approx(angle((nb("2,4"), 0), (nb("1,4"), 0), (nb("2,4"), nb("1,732"))), "60", 0.02)
egal("A", cos(60) + sin(30), "1"); egal("B", cos(45)**2 + tan(45), "3/2")
egal("C", 2 * sin(60) * cos(60), "sqrt(3)/2")
egal("AC", 8 * sin(30), "4"); egal("AB", 8 * cos(30), "4sqrt(3)"); calc("(4sqrt(3))^2 + 4^2", "64")
egal("D", tan(30) * tan(60), "1"); egal("E", sin(30)**2 + cos(60)**2, "1/2")

# IV. Évaluation et soutien
ex(4)
calc("sqrt(5^2 + 12^2)", "13")
calc("sqrt(1 - 0,6^2)", "0,8"); calc("0,6/0,8", "0,75")
approx(sin(20) - cos(70) + tan(35) * tan(55), "1", 1e-12)
egal("EF", 10 * cos(60), "5"); egal("EG", 10 * sin(60), "5sqrt(3)")
calc("sqrt(3^2 + 4^2)", "5"); calc("3/5", "0,6"); calc("4/3", "4/3")
vrai("1 + tan² = 1/cos²", sp.simplify(1 + sp.tan(x)**2 - 1 / sp.cos(x)**2) == 0)

sys.exit(fin("f07"))
