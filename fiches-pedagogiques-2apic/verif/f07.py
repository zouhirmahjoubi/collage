# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-7 : Droites remarquables dans un
triangle (fiches/f07.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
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


def perp(u):
    return sp.Matrix([-u[1], u[0]])


def pied(m, a, b):
    """projeté orthogonal de m sur (ab)"""
    u = b - a
    return sp.simplify(a + u * (m - a).dot(u) / u.dot(u))


def centre_circ(a, b, c):
    ma, mb = milieu(a, b), milieu(a, c)
    return inter(ma, ma + perp(b - a), mb, mb + perp(c - a))


def orthocentre(a, b, c):
    return inter(a, a + perp(c - b), b, b + perp(c - a))


def centre_insc(a, b, c):
    la, lb, lc = d(b, c), d(a, c), d(a, b)
    return sp.simplify((la * a + lb * b + lc * c) / (la + lb + lc))


def dist_droite(m, a, b):
    return d(m, pied(m, a, b))


def proche(m, x, y, tol="0,002"):
    return abs(float(m[0]) - float(nb(x))) <= float(nb(tol)) and abs(float(m[1]) - float(nb(y))) <= float(nb(tol))


def triangle_ok(a, b, c):
    a, b, c = nb(a), nb(b), nb(c)
    return a < b + c and b < a + c and c < a + b


def heron(a, b, c):
    a, b, c = nb(a), nb(b), nb(c)
    s = (a + b + c) / 2
    return sp.sqrt(s * (s - a) * (s - b) * (s - c))


def angle(a, s, b):
    """mesure en degrés de l'angle a-s-b"""
    u, v = a - s, b - s
    return sp.deg(sp.acos(u.dot(v) / (d(a, s) * d(b, s))))


# Situation : plateau 13 ; 14 ; 15 (repère B(0 ; 0), C(14 ; 0), A(5 ; 12))
A, B, C = P(5, 12), P(0, 0), P(14, 0)
egal("AB", d(A, B), 13); egal("BC", d(B, C), 14); egal("AC", d(A, C), 15)
Ap = milieu(B, C)
approx(d(A, Ap), 12, 0.2)
approx(sp.Rational(2, 3) * d(A, Ap), 8, 0.15)

# I. Médiatrices
ex(1)
calc("4,5", "4,5")
vrai("EA = 3 et EB = 3,2 : E hors de la médiatrice", nb(3) != nb("3,2"))
O = centre_circ(A, B, C)
vrai("figure : O(7 ; 4,125)", O == P(7, "4,125"))
egal("R = OA", d(O, A), "8,125"); egal("OB", d(O, B), "8,125"); egal("OC", d(O, C), "8,125")
approx(d(O, A), "8,1", 0.05)
# segments de médiatrices tracés : chacun est sur la médiatrice et contient O
for (p, q), (u, v) in (((P(7, "-1,5"), P(7, 7)), (B, C)), ((P("0,7", "6,75"), P("9,1", "3,25")), (A, B)),
                       ((P("5,9", "3,3"), P("10,7", "6,9")), (A, C))):
    vrai("segment tracé sur la médiatrice", d(p, u) == d(p, v) and d(q, u) == d(q, v))
    vrai("O sur le segment tracé", sur_droite(O, p, q) and min(p[0], q[0]) <= O[0] <= max(p[0], q[0]))
calc("6,5", "6,5")
calc("5", "5")

# II. Hauteurs
ex(2)
H = orthocentre(A, B, C)
vrai("figure : H(5 ; 3,75)", H == P(5, "3,75"))
Ha, Hb, Hc = pied(A, B, C), pied(B, A, C), pied(C, A, B)
vrai("pied issu de A : (5 ; 0)", Ha == P(5, 0))
vrai("pied issu de B : (8,96 ; 6,72)", Hb == P("8,96", "6,72"))
vrai("pied issu de C ≈ (2,071 ; 4,970)", proche(Hc, "2,071", "4,970") and Hc == sp.Matrix([sp.Rational(350, 169), sp.Rational(840, 169)]))
vrai("H sur (CHc)", sur_droite(H, C, Hc))
vrai("H sur (BHb)", sur_droite(H, B, Hb))
calc("90 - 50", "40"); calc("90 - 60", "30"); calc("40 + 30", "70"); calc("180 - 50 - 60", "70")
# exercice 4 : contrôle sur une figure aux angles 50° et 60°
b50, c60 = sp.rad(50), sp.rad(60)
Bx, Cx = P(0, 0), P(10, 0)
Ax = inter(Bx, Bx + sp.Matrix([sp.cos(b50), sp.sin(b50)]), Cx, Cx + sp.Matrix([-sp.cos(c60), sp.sin(c60)]))
E = pied(Ax, Bx, Cx)
approx(angle(Bx, Ax, E), 40, 0.001); approx(angle(E, Ax, Cx), 30, 0.001); approx(angle(Bx, Ax, Cx), 70, 0.001)
# évaluation : angle de 110° en K, orthocentre extérieur
K, L, M = P(0, 0), P(4, 0), sp.Matrix([3 * sp.cos(sp.rad(110)), 3 * sp.sin(sp.rad(110))])
Ho = orthocentre(K, L, M)
vrai("angle obtus : H hors du triangle (du côté de K)", float(Ho[1]) < 0 and float(Ho[0]) < 0)
Er, Fr, Gr = P(0, 0), P(4, 0), P(0, 3)
vrai("rectangle en E : orthocentre E", orthocentre(Er, Fr, Gr) == Er)

# III. Bissectrices
ex(3)
I = centre_insc(A, B, C)
vrai("figure : I(6 ; 4)", I == P(6, 4))
egal("r = distance de I à (BC)", dist_droite(I, B, C), 4)
egal("distance de I à (AB)", dist_droite(I, A, B), 4); egal("distance de I à (AC)", dist_droite(I, A, C), 4)
vrai("point de contact T(6 ; 0)", pied(I, B, C) == P(6, 0))
egal("aire 13 ; 14 ; 15 (Héron)", heron(13, 14, 15), 84); egal("r = aire / demi-périmètre", heron(13, 14, 15) / 21, 4)
Da = inter(A, I, B, C); Db = inter(B, I, A, C); Dc = inter(C, I, A, B)
vrai("pied de la bissectrice issue de A : (6,5 ; 0)", Da == P("6,5", 0))
vrai("pied issu de B ≈ (9,333 ; 6,222), exact (28/3 ; 56/9)", Db == sp.Matrix([sp.Rational(28, 3), sp.Rational(56, 9)]) and proche(Db, "9,333", "6,222"))
vrai("pied issu de C ≈ (2,414 ; 5,793)", proche(Dc, "2,414", "5,793") and Dc == sp.Matrix([14 - sp.Rational(336, 29), sp.Rational(168, 29)]))
approx(angle(B, A, Da) - angle(Da, A, C), 0, 1e-9)
calc("64 ÷ 2", "32"); calc("48 ÷ 2", "24"); calc("180 - 32 - 24", "124"); calc("180 - 64 - 48", "68"); calc("68 ÷ 2", "34")
calc("2", "2")
# devoir : triangle 6 ; 7 ; 8
vrai("triangle 6 ; 7 ; 8", triangle_ok(6, 7, 8))
S = heron(6, 7, 8)
approx(6 * 7 * 8 / (4 * S), "4,1", 0.05)
approx(S / nb("10,5"), "1,9", 0.05)

# IV. Médianes
ex(4)
A, B, C = P(1, "4,5"), P(0, 0), P(5, 0)
Ap, Bp, Cp = milieu(B, C), milieu(A, C), milieu(A, B)
vrai("figure : A'(2,5 ; 0), B'(3 ; 2,25), C'(0,5 ; 2,25)", Ap == P("2,5", 0) and Bp == P(3, "2,25") and Cp == P("0,5", "2,25"))
G = (A + B + C) / 3
vrai("figure : G(2 ; 1,5)", G == P(2, "1,5"))
vrai("G sur les trois médianes", sur_droite(G, A, Ap) and sur_droite(G, B, Bp) and sur_droite(G, C, Cp))
vrai("médiane issue de A non perpendiculaire à (BC) (≠ médiatrice)", (Ap - A).dot(C - B) != 0)
calc("40 × 25 ÷ 2", "500"); calc("40 ÷ 2", "20"); calc("20 × 25 ÷ 2", "250"); calc("250 + 250", "500")
# exercice 9 : parallélogramme
A9, B9, D9 = P(0, 0), P(6, 0), P(2, 4)
C9 = B9 + D9 - A9
O9, I9 = milieu(A9, C9), milieu(A9, B9)
vrai("O milieu de [BD]", O9 == milieu(B9, D9))
G9 = inter(D9, I9, A9, C9)
vrai("G centre de gravité de ABD", G9 == (A9 + B9 + D9) / 3)
vrai("(BG) passe par le milieu de [AD]", sur_droite(milieu(A9, D9), B9, G9))
vrai("triangle 7 ; 6 ; 5", triangle_ok(7, 6, 5))

# V. Position de G
ex(5)
calc("4 ÷ 6", "2/3"); calc("5 ÷ 7,5", "2/3"); calc("3 ÷ 4,5", "2/3")
# cohérence des mesures de l'activité 2 : côtés déduits des médianes 6 ; 7,5 ; 4,5
ma, mb, mc = nb(6), nb("7,5"), nb("4,5")
a2 = sp.Rational(4, 9) * (2 * mb**2 + 2 * mc**2 - ma**2)
b2 = sp.Rational(4, 9) * (2 * ma**2 + 2 * mc**2 - mb**2)
c2 = sp.Rational(4, 9) * (2 * ma**2 + 2 * mb**2 - mc**2)
egal("BC²", a2, 52); egal("AC²", b2, 25); egal("AB²", c2, 73)
vrai("ces côtés forment un triangle", triangle_ok(sp.sqrt(52), 5, sp.sqrt(73)))
xa = (73 + 52 - 25) / sp.Integer(2 * 1) / sp.sqrt(52)  # abscisse de A sur (BC), B origine
A2 = sp.Matrix([xa, sp.sqrt(73 - xa**2)]); B2 = P(0, 0); C2 = sp.Matrix([sp.sqrt(52), 0])
G2 = (A2 + B2 + C2) / 3
egal("AA'", d(A2, milieu(B2, C2)), 6); egal("BB'", d(B2, milieu(A2, C2)), "7,5"); egal("CC'", d(C2, milieu(A2, B2)), "4,5")
egal("AG", d(A2, G2), 4); egal("BG", d(B2, G2), 5); egal("CG", d(C2, G2), 3)
# figure de la propriété 2 : T et G partagent [AA'] en trois
A, B, C = P(1, "4,5"), P(0, 0), P(5, 0)
Ap, G, T = milieu(B, C), (A + B + C) / 3, P("1,5", 3)
vrai("T = A + (A' - A)/3", T == A + (Ap - A) / 3)
egal("AT = TG", d(A, T) - d(T, G), 0); egal("TG = GA'", d(T, G) - d(G, Ap), 0)
calc("2/3 × 9", "6"); calc("9 - 6", "3")
calc("3/2 × 5", "7,5"); calc("7,5 - 5", "2,5")
calc("3 × 1,6", "4,8"); calc("2 × 1,6", "3,2")
calc("2/3 × 12", "8")
# activité 3 : démonstration
Bp, Cp = milieu(A, C), milieu(A, B)
M, N = milieu(G, B), milieu(G, C)
vrai("figure : M(1 ; 0,75), N(3,5 ; 0,75)", M == P(1, "0,75") and N == P("3,5", "0,75"))
vrai("C'B'NM parallélogramme", Bp - Cp == N - M)
egal("C'B' = BC/2", d(Cp, Bp) - d(B, C) / 2, 0)
vrai("G milieu de [C'N] et de [B'M]", milieu(Cp, N) == G and milieu(Bp, M) == G)
egal("BM = MG", d(B, M) - d(M, G), 0); egal("MG = GB'", d(M, G) - d(G, Bp), 0)
calc("3 × 1,5", "4,5"); calc("4,5 - 1,5", "3")
# exercice 11 sur coordonnées
Ap11 = P(0, 0); G11 = P("0,9", "1,2")
egal("A'G", d(Ap11, G11), "1,5")
A11 = Ap11 + 3 * (G11 - Ap11)
egal("A'A", d(A11, Ap11), "4,5"); egal("AG", d(A11, G11), 3)
# exercice 12
B12, C12, A12 = P(-5, 0), P(5, 0), P("3,6", "4,8")
egal("AA'", d(A12, milieu(B12, C12)), 6)
E12 = 2 * milieu(B12, C12) - A12
G12, Gp12 = (A12 + B12 + C12) / 3, (E12 + B12 + C12) / 3
egal("AE", d(A12, E12), 12); egal("AG", d(A12, G12), 4); egal("EG'", d(E12, Gp12), 4); egal("GG'", d(G12, Gp12), 4)
calc("12 - 4 - 4", "4")
calc("2/3 × 7,2", "4,8"); calc("2 × 1,4", "2,8"); calc("3 × 1,4", "4,2"); calc("5 ÷ 2", "2,5")

# VI. Isocèle, équilatéral
ex(6)
A, B, C, Hh = P(2, "3,2"), P(0, 0), P(4, 0), P(2, 0)
egal("isocèle : AB = AC", d(A, B) - d(A, C), 0)
vrai("H milieu de [BC] et (AH) ⊥ (BC)", Hh == milieu(B, C) and (A - Hh).dot(C - B) == 0)
approx(angle(B, A, Hh) - angle(Hh, A, C), 0, 1e-9)
A = sp.Matrix([2, 2 * sp.sqrt(3)]); B, C = P(0, 0), P(4, 0)
G = (A + B + C) / 3
vrai("équilatéral", d(A, B) == 4 and d(A, C) == 4)
vrai("figure : A(2 ; 3,464), G(2 ; 1,155)", proche(A, 2, "3,464", 0.0005) and proche(G, 2, "1,155", 0.0005))
approx(d(G, A), "2,309", 0.0005); approx(dist_droite(G, B, C), "1,155", 0.0005)
vrai("O = H = I = G", centre_circ(A, B, C) == G and orthocentre(A, B, C) == G and sp.simplify(centre_insc(A, B, C) - G) == sp.zeros(2, 1))
vrai("milieux (3 ; 1,732) et (1 ; 1,732)", proche(milieu(A, C), 3, "1,732", 0.0005) and proche(milieu(A, B), 1, "1,732", 0.0005))
calc("2/3 × 6", "4"); calc("6 - 4", "2")
# exercice 13 : contrôle sur un équilatéral de hauteur 6
s13 = 12 / sp.sqrt(3)
A13, B13, C13 = sp.Matrix([0, 6]), sp.Matrix([-s13 / 2, 0]), sp.Matrix([s13 / 2, 0])
G13 = (A13 + B13 + C13) / 3
egal("AG", d(A13, G13), 4); egal("GH", d(G13, P(0, 0)), 2); egal("R = GB", d(G13, B13), 4)
calc("40 ÷ 2", "20"); calc("180 - 90 - 20", "70"); calc("(180 - 40) ÷ 2", "70")
calc("9 ÷ 3", "3")

# VII. Synthèse, évaluation, soutien
ex(7)
calc("2/3 × 7,5", "5"); calc("7,5 ÷ 3", "2,5")
calc("3/2 × 6", "9"); calc("6 ÷ 2", "3")
calc("70 ÷ 2", "35"); calc("50 ÷ 2", "25"); calc("180 - 35 - 25", "120")
calc("3/2 × 5", "7,5"); calc("7,5 - 5", "2,5")
calc("2/3 × 6", "4"); calc("6 ÷ 3", "2"); calc("2/3 × 4,5", "3")
# approfondissement : le triangle des milieux a le même centre de gravité
A, B, C = P(1, 7), P(-3, 0), P(8, 2)
Ap, Bp, Cp = milieu(B, C), milieu(A, C), milieu(A, B)
vrai("AC'A'B' parallélogramme", Cp - A == Ap - Bp)
egal("C'A' = AC/2", d(Cp, Ap) - d(A, C) / 2, 0)
vrai("même centre de gravité", (A + B + C) / 3 == (Ap + Bp + Cp) / 3)
vrai("(AA') médiane de A'B'C'", milieu(Bp, Cp) == milieu(A, Ap))

sys.exit(fin("f07"))
