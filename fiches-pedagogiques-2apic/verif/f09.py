# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-9 : Triangle rectangle et cercle
circonscrit (fiches/f09.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *


def P(x, y):
    return sp.Matrix([nb(x), nb(y)])


def d(a, b):
    return sp.sqrt((a - b).dot(a - b))


def perp(a, s, b):
    """l'angle aSb est droit"""
    return sp.simplify((a - s).dot(b - s)) == 0


def milieu(a, b):
    return (a + b) / 2


def sur_droite(m, a, b):
    u, v = b - a, m - a
    return sp.simplify(u[0] * v[1] - u[1] * v[0]) == 0


def trait(p, q, a, b):
    """petit trait de codage [pq] : perpendiculaire à [ab], centré près du milieu de [ab]"""
    u, v = q - p, b - a
    cos = abs(float(u.dot(v))) / float(sp.sqrt(u.dot(u) * v.dot(v)))
    return cos < 0.02 and float(d(milieu(p, q), milieu(a, b))) < 0.01


# I. Cercle circonscrit à un triangle rectangle
ex(1)
# activité 1 : A(0;0), B(0;3), C(4;0), I milieu de [BC], D symétrique de A par rapport à I
A, B, C = P(0, 0), P(0, 3), P(4, 0)
I = milieu(B, C); D = 2 * I - A
vrai("activité 1 : I = (2 ; 1,5)", I == P(2, "1,5")); vrai("activité 1 : D = (4 ; 3)", D == P(4, 3))
vrai("activité 1 : angle droit en A", perp(B, A, C))
egal("activité 1 : AB", d(A, B), "3"); egal("activité 1 : AC", d(A, C), "4")
egal("activité 1 : BC mesuré", d(B, C), "5"); egal("activité 1 : IA", d(I, A), "2,5")
vrai("activité 1 : IA = IB = IC = ID", d(I, A) == d(I, B) == d(I, C) == d(I, D))
vrai("activité 1 : ABDC rectangle (angles droits en B et D)", perp(A, B, D) and perp(B, D, C))
calc("5/2", "2,5")
# figure de la propriété 1 : I(0;0), B(-2,5;0), C(2,5;0), A(-0,7;2,4)
I, B, C, A = P(0, 0), P("-2,5", 0), P("2,5", 0), P("-0,7", "2,4")
vrai("figure P1 : angle droit en A", perp(B, A, C))
vrai("figure P1 : A sur le cercle de rayon 2,5", d(I, A) == nb("2,5"))
vrai("figure P1 : I milieu de [BC]", I == milieu(B, C))
vrai("figure P1 : trait sur [IB]", trait(P("-1,25", "-0,12"), P("-1,25", "0,12"), I, B))
vrai("figure P1 : trait sur [IC]", trait(P("1,25", "-0,12"), P("1,25", "0,12"), I, C))
vrai("figure P1 : trait sur [IA]", trait(P("-0,235", "1,234"), P("-0,465", "1,166"), I, A))
# exemple et exercices
calc("9/2", "4,5"); calc("2*3,2", "6,4"); calc("40/2", "20")
# devoir
calc("2*4", "8"); calc("180 - 2*35", "110")

# II. Triangle inscrit dans un demi-cercle
ex(2)
O, B, C, M = P(0, 0), P(-2, 0), P(2, 0), P("1,2", "1,6")
vrai("figure P3 : M sur le cercle de diamètre [BC]", d(O, M) == 2 and O == milieu(B, C))
vrai("figure P3 : angle droit en M", perp(B, M, C))
# activité 2 : rectangle M1BDC (exemple numérique : diamètre 6, M1 quelconque du cercle)
O6, B6, C6, M1 = P(0, 0), P(-3, 0), P(3, 0), P("1,8", "2,4")
D6 = 2 * O6 - M1
vrai("activité 2 : M1 sur le cercle", d(O6, M1) == 3)
vrai("activité 2 : M1D = BC = 6", d(M1, D6) == d(B6, C6) == 6)
vrai("activité 2 : angle droit en M1", perp(B6, M1, C6))
# figure de la situation : cercle de rayon 2, P et Q sur le cercle
O, M, N, Pp, R, S, Q = P(0, 0), P(-2, 0), P(2, 0), P("1,2", "1,6"), P(0, 2), P(0, -2), P("-1,6", "-1,2")
vrai("figure situation : P et Q sur le cercle", d(O, Pp) == 2 and d(O, Q) == 2)
vrai("figure situation : angle droit en P", perp(M, Pp, N))
vrai("figure situation : angle droit en Q", perp(R, Q, S))
vrai("figure situation : O intersection des diamètres", O == milieu(M, N) == milieu(R, S))
# exercice des hauteurs (figure de travail) : B(-2;0), C(2;0), E(-1,6;1,2), F(1,2;1,6), A(-0,4;4,8)
B, C, E, F, A = P(-2, 0), P(2, 0), P("-1,6", "1,2"), P("1,2", "1,6"), P("-0,4", "4,8")
vrai("hauteurs : E et F sur le cercle de diamètre [BC]", d(P(0, 0), E) == 2 and d(P(0, 0), F) == 2)
vrai("hauteurs : E sur (AB), F sur (AC)", sur_droite(E, A, B) and sur_droite(F, A, C))
vrai("hauteurs : (CE) perpendiculaire à (AB)", perp(C, E, B))
vrai("hauteurs : (BF) perpendiculaire à (AC)", perp(B, F, C))
H = P("-0,4", "0,8")
vrai("hauteurs : H sur (BF) et sur (CE)", sur_droite(H, B, F) and sur_droite(H, C, E))
vrai("hauteurs : (AH) perpendiculaire à (BC)", sp.simplify((A - H).dot(C - B)) == 0)

# III. Réciproque par la médiane
ex(3)
calc("7/2", "3,5")
I, B, C, A = P(0, 0), P(-2, 0), P(2, 0), P("-1,2", "1,6")
vrai("figure P4 : IA = BC/2", d(I, A) == d(B, C) / 2)
vrai("figure P4 : angle droit en A", perp(B, A, C))
vrai("figure P4 : trait sur [IB]", trait(P(-1, "-0,12"), P(-1, "0,12"), I, B))
vrai("figure P4 : trait sur [IC]", trait(P(1, "-0,12"), P(1, "0,12"), I, C))
vrai("figure P4 : trait sur [IA]", trait(P("-0,504", "0,872"), P("-0,696", "0,728"), I, A))
calc("10/2", "5")
calc("9,6/2", "4,8")
# construction IJK : IK = 7, IJ = 3, J sur le cercle de diamètre [IK]
Ii, K = P(0, 0), P(7, 0)
x, y = sp.symbols("x y", real=True)
sol = sp.solve([x**2 + y**2 - 9, (x - sp.Rational(7, 2))**2 + y**2 - sp.Rational(49, 4)], [x, y])
J = P(sol[0][0], abs(sol[0][1]))
vrai("construction : IJ = 3", sp.simplify(d(Ii, J) - 3) == 0)
vrai("construction : angle droit en J", perp(Ii, J, K))
calc("12/2", "6"); vrai("évaluation : 5 != 6", nb(5) != nb(6))

# IV. Synthèse, évaluation, soutien
ex(4)
calc("11/2", "5,5"); calc("2*3,5", "7"); calc("9/2", "4,5"); calc("13/2", "6,5")
# approfondissement : deux diamètres -> rectangle
Aa, Bb, Cc, Dd = P(-2, 0), P(2, 0), P("1,2", "1,6"), P("-1,2", "-1,6")
vrai("approfondissement : ACBD a des angles droits en C, B, D",
     perp(Aa, Cc, Bb) and perp(Cc, Bb, Dd) and perp(Bb, Dd, Aa))

sys.exit(fin("f09"))
