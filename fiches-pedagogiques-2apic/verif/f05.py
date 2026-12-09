# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-5 : Droites parallèles aux côtés
d'un triangle (fiches/f05.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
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


def sur_droite(m, a, b):
    return colin(b - a, m - a)


def inter(a, b, c, e):
    """intersection des droites (ab) et (ce)"""
    t, s = sp.symbols("t s")
    sol = sp.solve(list(a + t * (b - a) - c - s * (e - c)), [t, s], dict=True)[0]
    return sp.simplify(a + sol[t] * (b - a))


def triangle_ok(a, b, c):
    a, b, c = nb(a), nb(b), nb(c)
    return a < b + c and b < a + c and c < a + b


def triangle_coord(ab, ac, bc):
    """A(0 ; 0), B(ab ; 0), C tel que AC = ac et BC = bc"""
    ab, ac, bc = nb(ab), nb(ac), nb(bc)
    x = (ab**2 + ac**2 - bc**2) / (2 * ab)
    return P(0, 0), P(ab, 0), sp.Matrix([x, sp.sqrt(ac**2 - x**2)])


def decimal(q):
    q = sp.Rational(q)
    den = q.q
    for p in (2, 5):
        while den % p == 0:
            den //= p
    return den == 1


# I. Droite des milieux
ex(1)
calc("200 ÷ 20", "10"); calc("160 ÷ 20", "8"); calc("4 × 20", "80")
A, B, C = triangle_coord(10, 10, 8)
egal("escabeau à l'échelle : MN", d(milieu(A, B), milieu(A, C)), 4)
# activité 1
A, B, C = P(1, 3), P(0, 0), P(4, 0)
I, J = milieu(A, B), milieu(A, C)
K = 2 * I - J
vrai("figure : I(0,5 ; 1,5), J(2,5 ; 1,5), K(-1,5 ; 1,5)", I == P("0,5", "1,5") and J == P("2,5", "1,5") and K == P("-1,5", "1,5"))
vrai("AKBJ parallélogramme (diagonales de même milieu)", milieu(A, B) == milieu(K, J))
vrai("KBCJ parallélogramme (KB = JC en vecteurs)", B - K == C - J)
vrai("(IJ) parallèle à (BC)", colin(J - I, C - B))
egal("IJ = BC / 2", d(I, J) - d(B, C) / 2, 0)
# figure des propriétés 1 et 2
A, B, C = P("1,2", "2,8"), P(0, 0), P("4,4", 0)
M, N = P("0,6", "1,4"), P("2,8", "1,4")
vrai("M et N milieux", M == milieu(A, B) and N == milieu(A, C))
egal("MN = BC / 2", d(M, N) - d(B, C) / 2, 0)
calc("2 × 3,2", "6,4"); calc("8,5 ÷ 2", "4,25")
vrai("triangle 6 ; 8 ; 9", triangle_ok(6, 8, 9))
calc("6 ÷ 2 + 8 ÷ 2 + 9 ÷ 2", "11,5"); calc("6 + 8 + 9", "23"); calc("23 ÷ 2", "11,5")
calc("1,6 ÷ 2", "0,8")
# exercice 3 (Varignon) : exemple de coordonnées avec AC = 10 et BD = 7
A, B, C, D = P(0, 0), P(3, 3), P(10, 0), P(3, -4)
egal("AC", d(A, C), 10); egal("BD", d(B, D), 7)
M, N, Pp, Q = milieu(A, B), milieu(B, C), milieu(C, D), milieu(D, A)
vrai("MNPQ parallélogramme", N - M == Pp - Q)
egal("MN", d(M, N), 5); egal("NP", d(N, Pp), "3,5")
calc("2 × (5 + 3,5)", "17")
calc("2 × 3,7", "7,4")

# II. Milieu et parallèle
ex(2)
A, B, C = P("1,2", "2,8"), P(0, 0), P("4,4", 0)
I = milieu(A, B)
J = inter(I, I + (C - B), A, C)
vrai("activité 2 : la parallèle coupe [AC] en son milieu", J == milieu(A, C))
vrai("figure : J(2,8 ; 1,4), (d) horizontale", J == P("2,8", "1,4") and I[1] == nb("1,4"))
Kk = milieu(B, C)
vrai("IJCK parallélogramme", J - I == C - Kk)
# exercice 4 : A(0 ; 0), B(6 ; 0), C(0 ; 9)
A, B, C = P(0, 0), P(6, 0), P(0, 9)
I = milieu(B, C)
J = inter(I, I + (B - A), A, C)
egal("AJ", d(A, J), "4,5"); egal("IJ", d(I, J), 3)
calc("9 ÷ 2", "4,5"); calc("6 ÷ 2", "3")
# exercice 5 : parallélogramme ABCD, AB = 7
A, B, C, D = P(0, 0), P(7, 0), P(9, 3), P(2, 3)
O = milieu(A, C)
vrai("ABCD parallélogramme, O milieu de [BD]", B - A == C - D and O == milieu(B, D))
M = inter(O, O + (B - A), A, D)
vrai("M milieu de [AD]", M == milieu(A, D))
egal("OM", d(O, M), "3,5")
calc("5,6 ÷ 2", "2,8"); calc("7 ÷ 2", "3,5")
# devoir : trapèze
D, C, A, B = P(0, 0), P(10, 0), P(2, 4), P(6, 4)
egal("AB", d(A, B), 4); egal("CD", d(C, D), 10)
M = milieu(A, D)
I, N = inter(M, M + (C - D), A, C), inter(M, M + (C - D), B, C)
vrai("I milieu de [AC], N milieu de [BC]", I == milieu(A, C) and N == milieu(B, C))
egal("MI", d(M, I), 5); egal("IN", d(I, N), 2); egal("MN", d(M, N), 7)
calc("5 + 2", "7")

# III. Rapports égaux
ex(3)
vrai("triangle 10 ; 7,5 ; 8", triangle_ok(10, "7,5", 8))
A, B, C = triangle_coord(10, "7,5", 8)
for am, an, mn, k in ((4, 3, "3,2", "0,4"), (6, "4,5", "4,8", "0,6")):
    M = A + (B - A) * nb(am) / 10
    N = inter(M, M + (C - B), A, C)
    egal(f"AN pour AM = {am}", d(A, N), an); egal(f"MN pour AM = {am}", d(M, N), mn)
    calc(f"{am} ÷ 10", k)
calc("3 ÷ 7,5", "0,4"); calc("3,2 ÷ 8", "0,4"); calc("4,5 ÷ 7,5", "0,6"); calc("4,8 ÷ 8", "0,6")
# figure de la propriété 4
A, B, C = P(1, "3,5"), P(0, 0), P(5, 0)
M, N = P("0,4", "1,4"), P("3,4", "1,4")
vrai("M sur [AB], N sur [AC], (MN) // (BC)", M == A + nb("0,6") * (B - A) and N == A + nb("0,6") * (C - A) and colin(N - M, C - B))
vrai("triangle 12 ; 9 ; 15", triangle_ok(12, 9, 15))
calc("4 ÷ 12", "1/3"); calc("9 ÷ 3", "3"); calc("15 ÷ 3", "5")
A, B, C = triangle_coord(12, 9, 15)
M = A + (B - A) * nb(4) / 12
N = inter(M, M + (C - B), A, C)
egal("exemple : AN", d(A, N), 3); egal("exemple : MN", d(M, N), 5)
calc("5 ÷ 7,5", "2/3"); calc("6 × 7,5 ÷ 5", "9"); calc("4 × 7,5 ÷ 5", "6")
calc("6 ÷ 9", "2/3"); calc("4 ÷ 6", "2/3")
vrai("triangle 9 ; 7,5 ; 6", triangle_ok(9, "7,5", 6))
calc("1,5 ÷ 2", "0,75"); calc("1,5 × 1,6 ÷ 2", "1,2")
calc("10 - 3", "7"); calc("7 × 8 ÷ 10", "5,6"); calc("8 - 5,6", "2,4"); calc("7 × 6 ÷ 10", "4,2")
vrai("triangle 10 ; 8 ; 6", triangle_ok(10, 8, 6))
calc("1,5 × 12 ÷ 2", "9")
# figure du palmier : A(0 ; 0), M(2 ; 0), N(2 ; 1,5), B(12 ; 0), C(12 ; 9)
A, M, N, B, C = P(0, 0), P(2, 0), P(2, "1,5"), P(12, 0), P(12, 9)
vrai("figure : N sur (AC)", sur_droite(N, A, C))
egal("figure : MN = 1,5", d(M, N), "1,5"); egal("figure : AM = 2", d(A, M), 2)
egal("figure : AB = 12", d(A, B), 12); egal("figure : BC = 9", d(B, C), 9)
calc("2 × 6 ÷ 5", "2,4"); calc("2 × 4,5 ÷ 5", "1,8")
vrai("triangle 5 ; 6 ; 4,5", triangle_ok(5, 6, "4,5"))

# IV. Partage d'un segment
ex(4)
vrai("2/3 n'est pas décimal", not decimal(sp.Rational(2, 3)))
A, B = P(0, 0), P("4,5", 0)
u = P("1,1", "0,7")
C1, C2, C3 = u, 2 * u, 3 * u
vrai("figure : C3 = (3,3 ; 2,1)", C3 == P("3,3", "2,1"))
D1, D2 = inter(C1, C1 + (B - C3), A, B), inter(C2, C2 + (B - C3), A, B)
vrai("figure : D1(1,5 ; 0), D2(3 ; 0)", D1 == P("1,5", 0) and D2 == P(3, 0))
egal("AD1 = D1D2 = D2B", d(A, D1) - d(D1, D2) + d(D2, B) - d(A, D1), 0)
egal("AD1 = AB / 3", d(A, D1) - d(A, B) / 3, 0)
vrai("extrémité de [Ax) sur la demi-droite", P("4,07", "2,59") == nb("3,7") * u)
calc("8 ÷ 5", "1,6"); calc("2 × 9 ÷ 5", "3,6")
vrai("10/3 n'est pas décimal", not decimal(sp.Rational(10, 3)))
approx("10 ÷ 3", "3,3", 0.05)

# V. Évaluation et soutien
ex(5)
calc("9,4 ÷ 2", "4,7"); calc("7 ÷ 2", "3,5"); calc("5 ÷ 2", "2,5")
calc("3 × 6 ÷ 7,5", "2,4"); calc("3 × 5 ÷ 7,5", "2")
vrai("triangle 7,5 ; 6 ; 5", triangle_ok("7,5", 6, 5))
vrai("11/3 n'est pas décimal", not decimal(sp.Rational(11, 3)))
calc("1,2 × 20 ÷ 1,6", "15")
calc("(5 + 6 + 7) ÷ 2", "9")
A, B, C = P(0, 0), P(6, 0), P(0, 8)
M, N, Pp = milieu(A, B), milieu(A, C), milieu(B, C)
vrai("AMPN rectangle", Pp - M == N - A and (M - A).dot(N - A) == 0)
egal("périmètre de AMPN", 2 * (d(A, M) + d(A, N)), 14)
calc("2 × (3 + 4)", "14")

sys.exit(fin("f05"))
