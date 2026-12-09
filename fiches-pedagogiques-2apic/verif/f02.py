# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-2 : Symétrie axiale
(fiches/f02.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
from itertools import combinations
import sympy as sp
from outils import *


def P(x, y):
    return sp.Matrix([nb(x), nb(y)])


def d(a, b):
    return sp.sqrt((a - b).dot(a - b))


def milieu(a, b):
    return (a + b) / 2


def sym_droite(m, a, b):
    """symétrique de m par rapport à la droite (ab)"""
    u = b - a
    h = a + u * (m - a).dot(u) / u.dot(u)
    return sp.simplify(2 * h - m)


def sur_droite(m, a, b):
    u, v = b - a, m - a
    return sp.simplify(u[0] * v[1] - u[1] * v[0]) == 0


def est_mediatrice(a, b, p, q):
    """(pq) est la médiatrice de [ab]"""
    return sp.simplify((b - a).dot(q - p)) == 0 and sur_droite(milieu(a, b), p, q)


def nb_axes(poly):
    """nombre d'axes de symétrie d'un polygone : droites candidates passant par deux points
    parmi les sommets, les milieux des côtés et le centre ; on garde celles qui conservent
    l'ensemble des sommets."""
    n = len(poly)
    cand = list(poly) + [milieu(poly[i], poly[(i + 1) % n]) for i in range(n)]
    cand.append(sum(poly, sp.zeros(2, 1)) / n)
    sommets = {tuple(sp.nsimplify(c) for c in p) for p in poly}
    axes = []
    for a, b in combinations(cand, 2):
        if sp.simplify(d(a, b)) == 0:
            continue
        images = {tuple(sp.simplify(c) for c in sym_droite(p, a, b)) for p in poly}
        if images == sommets and not any(sur_droite(a, p, q) and sur_droite(b, p, q) for p, q in axes):
            axes.append((a, b))
    return len(axes)


# I. Le symétrique d'un point
ex(1)
A, B, H, K = P(0, 2), P(6, 4), P(0, 0), P(6, 0)
for x, val in ((0, "9,2"), (4, "8,9"), (6, "10,3")):
    Pp = P(x, 0)
    approx(d(Pp, A) + d(Pp, B), val, 0.05)
egal("AH", d(A, H), 2); egal("BK", d(B, K), 4); egal("HK", d(H, K), 6)
# figure de la définition : axe y = 2x
A, Ap, I, D = P(3, 1), P(-1, 3), P(1, 2), P("1,8", "3,6")
O1 = P("-0,3", "-0,6")
vrai("extrémités de (d) sur y = 2x", O1[1] == 2 * O1[0] and D[1] == 2 * D[0])
vrai("A' symétrique de A par rapport à (d)", sym_droite(A, O1, D) == Ap)
vrai("I milieu de [AA'] et sur (d)", milieu(A, Ap) == I and sur_droite(I, O1, D))
vrai("angle droit codé en I", (A - I).dot(D - I) == 0)
calc("6 ÷ 2", "3")
# exercice 1 : axe = diagonale y = x
O, E = P(0, 0), P(5, 5)
for (x, y), (xs, ys), dep in (((0, 3), (3, 0), 3), ((1, 5), (5, 1), 4), ((2, 4), (4, 2), 2)):
    vrai(f"quadrillage : ({x} ; {y}) -> ({xs} ; {ys})", sym_droite(P(x, y), O, E) == P(xs, ys))
    vrai(f"déplacement de {dep} à droite et {dep} vers le bas", P(xs, ys) - P(x, y) == P(dep, -dep))
calc("7 ÷ 2", "3,5")
calc("2 × 2,5", "5")

# II. Conservation
ex(2)
calc("4 ÷ 2", "2")
a1, a2 = P(2, 0), P(2, "3,4")
pts = [(P("0,2", "0,5"), P("3,8", "0,5")), (P("0,8", "1,7"), P("3,2", "1,7")), (P("1,4", "2,9"), P("2,6", "2,9"))]
for m, ms in pts:
    vrai("figure : symétrique par rapport à x = 2", sym_droite(m, a1, a2) == ms)
vrai("M milieu de [AB]", milieu(pts[0][0], pts[2][0]) == pts[1][0])
vrai("M' milieu de [A'B']", milieu(pts[0][1], pts[2][1]) == pts[1][1])
egal("A'B' = AB", d(pts[0][1], pts[2][1]) - d(pts[0][0], pts[2][0]), 0)
calc("3 + 2,5 + 4 + 3,2 + 2,8", "15,5")
calc("7 ÷ 2", "3,5")
# figure de l'angle : axe x = 2,2
a1, a2 = P("2,2", 0), P("2,2", 1)
for m, ms in ((P("0,3", "1,2"), P("4,1", "1,2")), (P("1,6", "2,4"), P("2,8", "2,4")), (P("1,5", "0,2"), P("2,9", "0,2"))):
    vrai("figure de l'angle : symétrique par rapport à x = 2,2", sym_droite(m, a1, a2) == ms)
calc("180 - 75 - 45", "60")
calc("6 × 8 ÷ 2", "24")
calc("58", "58")

# III. Droite, demi-droite, cercle
ex(3)
a1, a2 = P(2, 0), P(2, 1)
D1, D2, I, Pp = P(0, "0,2"), P("3,2", "1,8"), P(2, "1,2"), P("0,4", "0,4")
E1, E2, Ps = P("0,8", "1,8"), P(4, "0,2"), P("3,6", "0,4")
vrai("I et P sur (Δ)", sur_droite(I, D1, D2) and sur_droite(Pp, D1, D2))
vrai("I et P' sur (Δ')", sur_droite(I, E1, E2) and sur_droite(Ps, E1, E2))
vrai("P' symétrique de P", sym_droite(Pp, a1, a2) == Ps)
vrai("(Δ') image de (Δ)", sur_droite(sym_droite(D1, a1, a2), E1, E2) and sur_droite(sym_droite(D2, a1, a2), E1, E2))
vrai("I sur l'axe", I[0] == 2)
Oc, Ocs = P("0,9", 1), P("3,1", 1)
vrai("O' symétrique de O", sym_droite(Oc, a1, a2) == Ocs)
egal("rayon tracé de (C)", d(Oc, P("0,9", "1,75")), "0,75"); egal("rayon tracé de (C')", d(Ocs, P("3,1", "1,75")), "0,75")
calc("70 ÷ 2", "35")
calc("2 × 3", "6")
vrai("exercice 8 : 3 < 4, le cercle coupe (d)", nb(3) < nb(4))
calc("3", "3")

# IV. Axes de symétrie
ex(4)
sans_calcul(4, "lettres bâton A H M N T X Z et étoile à cinq branches : observation par pliage")
s3 = sp.sqrt(3)
carre = [P(0, 0), P(4, 0), P(4, 4), P(0, 4)]
rect = [P(0, 0), P(5, 0), P(5, 3), P(0, 3)]
los = [P(0, 0), P(3, 2), P(6, 0), P(3, -2)]
equi = [P(0, 0), P(2, 0), sp.Matrix([1, s3])]
para = [P(0, 0), P(5, 0), P(6, 3), P(1, 3)]
iso = [P("1,5", "2,6"), P(0, 0), P(3, 0)]
for nom, poly, n in (("carré", carre, 4), ("rectangle", rect, 2), ("losange", los, 2),
                     ("triangle équilatéral", equi, 3), ("parallélogramme", para, 0),
                     ("triangle isocèle", iso, 1)):
    egal(f"axes du {nom}", nb_axes(poly), n)
A, B, C, Hh = iso[0], iso[1], iso[2], P("1,5", 0)
egal("figure : AB = AC", d(A, B) - d(A, C), 0)
vrai("figure : H milieu de [BC], angle droit en H", milieu(B, C) == Hh and (C - Hh).dot(A - Hh) == 0)
sans_calcul(4, "exercice 9 : A et C équidistants de B et D, donc sur la médiatrice de [BD]")
calc("180 - 2 × 50", "80")

# V. Problèmes
ex(5)
B, C, A, D, I = P(0, 0), P(6, 0), P(3, 4), P(3, -4), P(3, 0)
egal("AB", d(A, B), 5); egal("AC", d(A, C), 5); egal("BC", d(B, C), 6); egal("AI", d(A, I), 4)
vrai("D symétrique de A par rapport à (BC)", sym_droite(A, B, C) == D)
vrai("I milieu de [AD] et de [BC]", milieu(A, D) == I and milieu(B, C) == I)
egal("AD", d(A, D), 8)
vrai("ABDC losange", d(A, B) == d(B, D) == d(D, C) == d(C, A))
calc("4 × 5", "20")
calc("2 × 6 × 4 ÷ 2", "24")
egal("aire du losange (diagonales)", d(A, D) * d(B, C) / 2, 24)
# retour à la situation
A, B, Ap, Pp, H = P(0, 2), P(6, 4), P(0, -2), P(2, 0), P(0, 0)
vrai("A' symétrique de A par rapport à la rive", sym_droite(A, P(0, 0), P(1, 0)) == Ap)
vrai("P sur (A'B) et sur la rive", sur_droite(Pp, Ap, B) and Pp[1] == 0)
egal("HP", d(H, Pp), 2)
egal("PA = PA'", d(Pp, A) - d(Pp, Ap), 0)
approx(d(Pp, A) + d(Pp, B), "8,5", 0.05)
xs = [sp.Rational(k, 100) for k in range(0, 601)]
xmin = min(xs, key=lambda x: float(d(P(x, 0), A) + d(P(x, 0), B)))
egal("minimum de PA + PB atteint en x = 2", xmin, 2)
# évaluation : A(0 ; 0), B(3 ; 0), C(0 ; 4)
A, B, C = P(0, 0), P(3, 0), P(0, 4)
D, E = sym_droite(B, A, C), 2 * A - C
egal("BC", d(B, C), 5)
vrai("A milieu de [BD] et de [CE]", milieu(B, D) == A and milieu(C, E) == A)
vrai("BCDE losange", d(B, C) == d(C, D) == d(D, E) == d(E, B))
calc("4 × 5", "20")

# VI. Évaluation et soutien
ex(6)
calc("2 × 3,2", "6,4")
calc("4,5 + 6 + 5", "15,5")
calc("180 - 80 - 55", "45")
vrai("triangle 4,5 ; 6 ; 5 constructible", nb("4,5") + 5 > 6)
egal("axes du segment", 2, 2)
calc("(180 - 40) ÷ 2", "70")
calc("2 × 70", "140")
a1, a2 = P(0, 0), P(0, 1)
vrai("soutien : A(-3 ; 0) -> (3 ; 0)", sym_droite(P(-3, 0), a1, a2) == P(3, 0))
vrai("soutien : B(1 ; 2) -> (-1 ; 2)", sym_droite(P(1, 2), a1, a2) == P(-1, 2))
A = P(1, 3)
A1 = sym_droite(A, P(0, 0), P(0, 1))
A2 = sym_droite(A1, P(0, 0), P(1, 0))
vrai("approfondissement : A1 = (-1 ; 3), A2 = (-1 ; -3)", A1 == P(-1, 3) and A2 == P(-1, -3))
vrai("O milieu de [AA2]", milieu(A, A2) == P(0, 0))

sys.exit(fin("f02"))
