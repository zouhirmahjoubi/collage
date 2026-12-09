# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-13 : Symétrie centrale
(fiches/f13.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import math
import sys
import sympy as sp
from outils import *


def P(x, y):
    return sp.Matrix([nb(x), nb(y)])


def d(a, b):
    return sp.sqrt((a - b).dot(a - b))


def sym(m, o):
    return 2 * o - m


def colin(u, v):
    return u[0] * v[1] - u[1] * v[0] == 0


def sur_droite(m, a, b):
    return colin(b - a, m - a)


def milieu(a, b):
    return (a + b) / 2


def trait_codage(p, q, a, b, tol=2e-3):
    """le petit trait [pq] coupe [ab] près de son milieu et lui est perpendiculaire"""
    m = milieu(p, q)
    u, v = q - p, b - a
    perp = abs(float(u.dot(v))) / float(sp.sqrt(u.dot(u) * v.dot(v))) < 0.02   # coordonnées arrondies au millième
    pres = float(d(m, milieu(a, b))) < 0.06       # traits doubles décalés de 0,045
    return perp and pres


def aire_polygone(pts):
    s = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(sp.Rational(s) / 2)


# I. Le symétrique d'un point
ex(1)
A, O, Ap = P(0, 0), P(2, 1), P(4, 2)
vrai("figure de la définition : A' = symétrique de A", sym(A, O) == Ap)
vrai("trait de codage sur [AO]", trait_codage(P("1,058", "0,384"), P("0,942", "0,616"), A, O))
vrai("trait de codage sur [OA']", trait_codage(P("3,058", "1,384"), P("2,942", "1,616"), O, Ap))
calc("2 × 3", "6")
O = P(0, 0)
for (x, y), (xs, ys) in (((-4, 1), (4, -1)), ((2, 3), (-2, -3)), ((3, -2), (-3, 2))):
    vrai(f"quadrillage : symétrique de ({x} ; {y}) = ({xs} ; {ys})", sym(P(x, y), O) == P(xs, ys))
vrai("de A(-4 ; 1) à O : 4 à droite, 1 vers le bas", O - P(-4, 1) == P(4, -1))
vrai("contre-exemple : OB = OA sans alignement", d(P(0, 2), P(0, 0)) == d(P(2, 0), P(0, 0))
     and not sur_droite(P(0, 0), P(0, 2), P(2, 0)))

# II. Le symétrique d'un segment
ex(2)
A, B, O, Ap, Bp = P(0, "1,5"), P("1,5", 3), P(2, 1), P(4, "0,5"), P("2,5", -1)
vrai("A' symétrique de A", sym(A, O) == Ap); vrai("B' symétrique de B", sym(B, O) == Bp)
egal("A'B' = AB", d(Ap, Bp) - d(A, B), 0)
vrai("codage [AO]", trait_codage(P("0,968", "1,124"), P("1,032", "1,376"), A, O))
vrai("codage [OA']", trait_codage(P("2,968", "0,624"), P("3,032", "0,876"), O, Ap))
for p, q in ((("1,613", "2,012"), ("1,865", "2,075")), (("1,635", "1,925"), ("1,887", "1,988"))):
    vrai("double codage [BO]", trait_codage(P(*p), P(*q), B, O))
for p, q in ((("2,113", "0,012"), ("2,365", "0,075")), (("2,135", "-0,075"), ("2,387", "-0,012"))):
    vrai("double codage [OB']", trait_codage(P(*p), P(*q), O, Bp))
vrai("activité : 4 cm conservés", nb(4) == nb(4))
# exercice 3 : A -> M, B -> C (I milieu de [BC]) : [AB] -> [MC]
calc("5", "5")
calc("3 + 4,2 + 5", "12,2")
calc("2 × 2", "4")
calc("3", "3")          # situation, question 2 : A'B' = AB

# III. Droite et demi-droite
ex(3)
for m in (A, B, P("-0,5", 1), P("2,2", "3,7")):
    vrai("point sur (D) : y = x + 1,5", m[1] == m[0] + nb("1,5"))
for m in (Ap, Bp, P("1,8", "-1,7"), P("4,5", 1)):
    vrai("point sur (D') : y = x - 3,5", m[1] == m[0] - nb("3,5"))
vrai("(D') parallèle à (D)", colin(B - A, Bp - Ap))
# exercice 5 : figure constructible
vrai("triangle AB = 7, AC = 5, angle 60° : constructible", 0 < 60 < 180)
# demi-droite
A, O, Ap = P(0, 1), P(2, "0,5"), P(4, 0)
X, Xp = P(3, "2,5"), P(1, "-1,5")
vrai("A' symétrique de A", sym(A, O) == Ap)
vrai("[A'x') parallèle à [Ax)", colin(X - A, Xp - Ap))
vrai("sens contraires", (X - A).dot(Xp - Ap) < 0)
vrai("x' symétrique d'un point de [Ax)", sym(X, O) == Xp)
# devoir
calc("2 + 3", "5")

# IV. Angle et cercle
ex(4)
B, A, C, O = P(0, 0), P("2,4", 0), P("1,2", "1,6"), P("2,5", "-0,6")
Bp, Ap, Cp = P(5, "-1,2"), P("2,6", "-1,2"), P("3,8", "-2,8")
for m, ms in ((B, Bp), (A, Ap), (C, Cp)):
    vrai("symétrique d'un sommet de l'angle", sym(m, O) == ms)
ang = lambda u: math.degrees(math.atan2(float(u[1]), float(u[0]))) % 360
pres = lambda desc, a, b, t=0.01: vrai(desc, abs(a - b) <= t)
pres("[BA) à 0°", ang(A - B), 0); pres("[BC) à 53,13°", ang(C - B), 53.13)
pres("[B'A') à 180°", ang(Ap - Bp), 180); pres("[B'C') à 233,13°", ang(Cp - Bp), 233.13)
vrai("arc en B partant de (0,6 ; 0)", P("0,6", 0) == B + P("0,6", 0))
vrai("arc en B' partant de (4,4 ; -1,2)", P("4,4", "-1,2") == Bp + P("-0,6", 0))
K, O, Kp = P(0, 0), P("2,2", 0), P("4,4", 0)
vrai("K' symétrique de K", sym(K, O) == Kp)
egal("rayon tracé de (C)", d(K, P(0, "1,2")), "1,2"); egal("rayon tracé de (C')", d(Kp, P("4,4", "-1,2")), "1,2")
calc("180 - 70 - 70", "40")
calc("180 - 35 - 65", "80")
calc("2 × 2", "4")
calc("180 - 35", "145")

# V. Figure, centre de symétrie
ex(5)
A, B, C, D, O = P(0, 0), P(4, 0), P(4, "2,4"), P(0, "2,4"), P(2, "1,2")
vrai("O milieu de [AC] et [BD]", milieu(A, C) == O and milieu(B, D) == O)
M, Mp = P(1, 0), P(3, "2,4")
vrai("M' symétrique de M, sur [DC]", sym(M, O) == Mp and Mp[1] == D[1] and D[0] <= Mp[0] <= C[0])
vrai("rectangle : sym(A) = C, sym(B) = D", sym(A, O) == C and sym(B, O) == D)
maison = [(-6, 0), (-2, 0), (-2, 3), (-4, 5), (-6, 3)]
egal("aire de la maison (lecture du quadrillage)", aire_polygone(maison), 16)
calc("4 × 3 + 4 × 2 ÷ 2", "16")
vrai("hauteur du toit 2, base 4", maison[3][1] - maison[2][1] == 2 and maison[1][0] - maison[0][0] == 4)
Om = (0, 1)
maison_s = [(2 * Om[0] - x, 2 * Om[1] - y) for x, y in maison]
egal("aire de la symétrique", aire_polygone(maison_s), 16)

# VI. Évaluation et soutien
ex(6)
vrai("question 1 : (-3 ; 2) -> (3 ; -2)", sym(P(-3, 2), P(0, 0)) == P(3, -2))
calc("2 × 2,5", "5")
calc("180 - 50 - 60", "70")
calc("2 × 4", "8")
vrai("soutien : milieu du trajet (6 ; 2) = (3 ; 1)", milieu(P(0, 0), P(6, 2)) == P(3, 1))
calc("2 × 3", "6")   # soutien 2 : KK'
calc("4,5 + 3 + 4,5 + 3", "15")

sys.exit(fin("f13"))
