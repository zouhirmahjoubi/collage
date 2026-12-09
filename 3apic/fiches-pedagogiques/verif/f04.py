# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-4 : Théorème de Thalès (fiches/f04.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *


def pt(x, y):
    return sp.Matrix([nb(x), nb(y)])


def dist(P, Q):
    return sp.sqrt((P - Q).dot(P - Q))


def paralleles(P, Q, R, S):
    """(PQ) // (RS) : déterminant nul."""
    u, v = Q - P, S - R
    return sp.simplify(u[0] * v[1] - u[1] * v[0]) == 0


def alignes(P, Q, R):
    return paralleles(P, Q, P, R)


def thales(AB, AC, ApBp):
    """quatrième proportionnelle : AB/A'B' = AC/A'C' -> A'C'."""
    return nb(AC) * nb(ApBp) / nb(AB)


# I. Théorème de Thalès (parallèles et sécantes)
ex(1)
# situation : S(0;0), E(2;0), M(9;0), P(2;1,6), H(9;7,2)
S, E, M, P, H = pt(0, 0), pt(2, 0), pt(9, 0), pt(2, "1,6"), pt(9, "7,2")
vrai("figure mât : S, P, H alignés", alignes(S, P, H))
vrai("figure mât : (EP) // (MH)", paralleles(E, P, M, H))
# activité / figure du théorème : (d1) y=0, (d2) y=2,4, (d3) y=6
A, B, C = pt(0, 0), pt("1,8", "2,4"), pt("4,5", 6)
A1, B1, C1 = pt(3, 0), pt("6,2", "2,4"), pt(11, 6)
egal("AB", dist(A, B), "3"); egal("BC", dist(B, C), "4,5"); egal("AC", dist(A, C), "7,5")
egal("A'B'", dist(A1, B1), "4"); egal("B'C'", dist(B1, C1), "6"); egal("A'C'", dist(A1, C1), "10")
vrai("A, B, C alignés", alignes(A, B, C)); vrai("A', B', C' alignés", alignes(A1, B1, C1))
calc("3/4", "0,75"); calc("4,5/6", "0,75"); calc("7,5/10", "0,75")
# extrémités tracées des sécantes
vrai("(Δ) passe par (-0,45;-0,6) et (4,95;6,6)", alignes(A, C, pt("-0,45", "-0,6")) and alignes(A, C, pt("4,95", "6,6")))
vrai("(Δ') passe par (2,2;-0,6) et (11,8;6,6)", alignes(A1, C1, pt("2,2", "-0,6")) and alignes(A1, C1, pt("11,8", "6,6")))
egal("exemple B'C'", thales(2, 3, "2,4"), "3,6")
calc("4 + 6", "10"); egal("exercice A'B'", nb("4*12,5/10"), "5"); calc("12,5 - 5", "7,5"); calc("6/7,5", "0,8")
calc("4/5", "10/12,5")
egal("flash A'C'", thales(5, 8, "7,5"), "12")

# II. Propriété 1
ex(2)
# figure de la propriété 1 = exemple : AB = 5, AC = 7, BC = 6 ; A(1;√24), M et N au rapport 0,6
Bf, Cf = pt(0, 0), pt(6, 0)
Af = sp.Matrix([1, sp.sqrt(24)])
egal("figure : AB", dist(Af, Bf), "5"); egal("figure : AC", dist(Af, Cf), "7")
approx(Af[1], "4,899", 0.0005)
Mf, Nf = Af + nb("0,6") * (Bf - Af), Af + nb("0,6") * (Cf - Af)
approx(Mf[0], "0,4", 1e-9); approx(Mf[1], "1,96", 0.001); approx(Nf[0], "4", 1e-9); approx(Nf[1], "1,96", 0.001)
egal("figure : AM", dist(Af, Mf), "3")
calc("3*7/5", "4,2"); calc("3*6/5", "3,6")
egal("figure : AN", dist(Af, Nf), "4,2"); egal("figure : MN", dist(Mf, Nf), "3,6")
# configurations (figures sans mesures) : parallélisme et alignements
A, B, C, M, N = pt(1, 3), pt("0,4", "1,8"), pt(2, "1,8"), pt("-0,5", 0), pt("3,5", 0)
vrai("agrandissement : A, B, M alignés", alignes(A, B, M)); vrai("agrandissement : A, C, N alignés", alignes(A, C, N))
vrai("agrandissement : (BC) // (MN)", paralleles(B, C, M, N))
A, B, C, M, N = pt(1, "1,5"), pt("0,2", 0), pt("2,4", 0), pt("1,48", "2,4"), pt("0,16", "2,4")
vrai("papillon : A, B, M alignés", alignes(A, B, M)); vrai("papillon : A, C, N alignés", alignes(A, C, N))
vrai("papillon : (BC) // (MN)", paralleles(B, C, M, N))
# exercice papillon
calc("2,4*5/2", "6"); calc("3*5/2", "7,5"); calc("2/5", "2,4/6")
# devoir
calc("4,5*8/6", "6"); calc("6*10/8", "7,5")

# III. Calculs, partage
ex(3)
solution("x/12 = 3/4", "9")
calc("5*6/4", "7,5"); calc("6*6/4", "9")
# figure agrandissement de l'exemple (non dessinée) : cohérence AB=4, AC=5, BC=6 -> rapport 1,5
calc("7,5/5", "6/4"); calc("9/6", "6/4")
calc("9*1,6/2", "7,2"); calc("2/9", "1,6/7,2")
calc("2 + 3", "5"); calc("2,4*5/2", "6"); calc("6 - 2,4", "3,6")
# partage : A(0;0), B(5;0), A_k = k(0,8;0,6), parallèle à (A5B) par A3 -> M(3;0)
A, B, A3, A5, M = pt(0, 0), pt(5, 0), pt("2,4", "1,8"), pt(4, 3), pt(3, 0)
egal("AA1 (graduation)", dist(A, pt("0,8", "0,6")), "1")
vrai("(A3M) // (A5B)", paralleles(A3, M, A5, B))
egal("AM/AB", dist(A, M) / dist(A, B), "3/5")
calc("2/3*7", "14/3"); approx("14/3", "4,67", 0.005)
# test : AB = 5, AC = 7, BC = 8
calc("2*7/5", "2,8"); calc("2*8/5", "3,2"); calc("3*7/5", "4,2"); calc("3*8/5", "4,8")

# IV. Réciproque
ex(4)
calc("2/6", "1/3"); calc("3/9", "1/3")
# figure propriété 2 = même figure que la propriété 1 (rapport 0,6)
vrai("figure P2 : (MN) // (BC)", paralleles(Mf, Nf, Bf, Cf))
calc("2/5", "0,4"); calc("2,4/6", "0,4")
calc("3/7", "27/63"); calc("4/9", "28/63"); vrai("3/7 != 4/9", nb("3/7") != nb("4/9"))
calc("2,1/3", "0,7"); calc("2,8/4", "0,7")
calc("2/5", "14/35"); calc("3/7", "15/35"); vrai("2/5 != 3/7", nb("2/5") != nb("3/7"))
calc("4/(4+2)", "2/3"); calc("5/(5+2,5)", "2/3")
# contre-exemple N' : AN' = 3 de l'autre côté -> (MN') non parallèle (vérifié sur un triangle quelconque)
A, B, C = pt(0, 0), pt(6, 0), pt(2, 8)
Cu = (C - A) / dist(A, C)
C = A + 9 * Cu                                    # AB = 6, AC = 9
Mx, Nx, Npx = A + (B - A) / 3, A + 3 * Cu, A - 3 * Cu
vrai("activité 2 : (MN) // (BC)", paralleles(Mx, Nx, B, C))
vrai("activité 2 : (MN') non parallèle à (BC)", not paralleles(Mx, Npx, B, C))

# V. Parallélisme, papillon
ex(5)
calc("4 + 2", "6"); calc("5 + 2,5", "7,5"); calc("4/6", "5/7,5")
calc("3/4,5", "2/3"); calc("2/3", "2/3")
calc("4,5/6", "0,75"); calc("6/8", "0,75"); calc("0,75*10", "7,5")
calc("3/6", "0,5"); calc("4/8", "0,5"); calc("0,5*10", "5")
calc("2,5/10", "0,25"); calc("2/8", "0,25"); calc("0,25*12", "3")
calc("4/6", "2/3"); calc("3/4,5", "2/3"); calc("5*6/4", "7,5")

# VI. Évaluation : B(0;0), C(10;0), A(6,4;4,8)
ex(6)
B, C, A = pt(0, 0), pt(10, 0), pt("6,4", "4,8")
egal("figure : AB", dist(A, B), "8"); egal("figure : AC", dist(A, C), "6"); egal("figure : BC", dist(B, C), "10")
M, N = A + nb("0,25") * (B - A), A + nb("0,25") * (C - A)
E, F = A - nb("0,5") * (B - A), A - nb("0,5") * (C - A)
vrai("figure : M(4,8;3,6)", M == pt("4,8", "3,6")); vrai("figure : N(7,3;3,6)", N == pt("7,3", "3,6"))
vrai("figure : E(9,6;7,2)", E == pt("9,6", "7,2")); vrai("figure : F(4,6;7,2)", F == pt("4,6", "7,2"))
calc("2/8", "0,25"); calc("1,5/6", "0,25"); calc("0,25*10", "2,5")
egal("AM", dist(A, M), "2"); egal("AN", dist(A, N), "1,5"); egal("MN", dist(M, N), "2,5")
calc("4/8", "0,5"); calc("0,5*6", "3"); calc("0,5*10", "5")
egal("AE", dist(A, E), "4"); egal("AF", dist(A, F), "3"); egal("EF", dist(E, F), "5")
vrai("5/8 != 4/6", nb("5/8") != nb("4/6"))
# approfondissement : milieux de [AB] et [AC] sur la figure de l'évaluation
I, J = (A + B) / 2, (A + C) / 2
vrai("milieux : (IJ) // (BC)", paralleles(I, J, B, C)); egal("milieux : IJ = BC/2", dist(I, J), "5")

sys.exit(fin("f04"))
