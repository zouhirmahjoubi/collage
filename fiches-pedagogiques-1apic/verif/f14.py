# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-14 : Parallélogramme
(fiches/f14.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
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
    """ABCD parallélogramme : vecteur AB = vecteur DC"""
    return (b - a) == (c - dd)


def trait_codage(p, q, a, b):
    """le petit trait [pq] coupe [ab] près de son milieu et lui est perpendiculaire"""
    m = milieu(p, q)
    u, v = q - p, b - a
    perp = abs(float(u.dot(v))) / float(sp.sqrt(u.dot(u) * v.dot(v))) < 0.02   # coordonnées arrondies au millième
    pres = float(d(m, milieu(a, b))) < 0.06       # traits doubles décalés de 0,045
    return perp and pres


def angle_deg(sommet, p, q):
    u, v = p - sommet, q - sommet
    c = float(u.dot(v)) / math.sqrt(float(u.dot(u)) * float(v.dot(v)))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def direction(sommet, p):
    return math.degrees(math.atan2(float(p[1] - sommet[1]), float(p[0] - sommet[0]))) % 360


def dans_angle(sommet, p, q, m):
    """m est à l'intérieur de l'angle (p, sommet, q), angle saillant"""
    a1, a2, am = direction(sommet, p), direction(sommet, q), direction(sommet, m)
    ouv = (a2 - a1) % 360
    if ouv > 180:
        a1, a2, ouv = a2, a1, 360 - ouv
    return (am - a1) % 360 < ouv


# Figures communes : A(0;0), B(4;0), C(5,2;2), D(1,2;2), O(2,6;1), H(1,2;0)
A, B, C, D = P(0, 0), P(4, 0), P("5,2", 2), P("1,2", 2)
O, H = P("2,6", 1), P("1,2", 0)

# I. Définition
ex(1)
vrai("figure : ABCD parallélogramme (AB = DC en vecteurs)", est_pg(A, B, C, D))
vrai("(AB) // (DC)", colin(B - A, C - D))
vrai("(AD) // (BC)", colin(D - A, C - B))
vrai("(Δ) : (0,2 ; 2)-(6,2 ; 2) passe par D et C, parallèle à (AB)",
     colin(P("6,2", 2) - P("0,2", 2), B - A) and colin(D - P("0,2", 2), B - A) and colin(C - P("0,2", 2), B - A))
vrai("(Δ') : (3,4 ; -1)-(5,8 ; 3) passe par B et C, parallèle à (AD)",
     colin(P("5,8", 3) - P("3,4", -1), D - A) and colin(B - P("3,4", -1), D - A) and colin(C - P("3,4", -1), D - A))
# exercice 2 sur quadrillage
E2, F2 = P(0, 0), P(4, 0)
G2 = F2 + P(1, 2)
H2 = G2 + P(-4, 0)
vrai("ex 2 : de H à E = (-1 ; -2), comme de G à F", (E2 - H2) == P(-1, -2) and (F2 - G2) == P(-1, -2))
vrai("ex 2 : EFGH parallélogramme", est_pg(E2, F2, G2, H2))
vrai("ACBD n'est pas le contour de ABCD (côtés [AC] et [BD] se croisent)", not est_pg(A, C, B, D))
vrai("ABDC n'est pas un parallélogramme", not est_pg(A, B, D, C))

# II. Diagonales
ex(2)
vrai("O milieu de [AC]", milieu(A, C) == O)
vrai("O milieu de [BD]", milieu(B, D) == O)
vrai("codage [AO]", trait_codage(P("1,347", "0,379"), P("1,253", "0,621"), A, O))
vrai("codage [OC]", trait_codage(P("3,947", "1,379"), P("3,853", "1,621"), O, C))
for p, q in ((("3,412", "0,58"), ("3,261", "0,368")), (("3,339", "0,632"), ("3,188", "0,42"))):
    vrai("double codage [BO]", trait_codage(P(*p), P(*q), B, O))
for p, q in ((("2,012", "1,58"), ("1,861", "1,368")), (("1,939", "1,632"), ("1,788", "1,42"))):
    vrai("double codage [OD]", trait_codage(P(*p), P(*q), O, D))
vrai("les diagonales n'ont pas la même longueur", d(A, C) != d(B, D))
calc("8 ÷ 2", "4")
calc("7 ÷ 2", "3,5")
calc("4 ÷ 2", "2")
# exercice 3 : la figure du livre (EF = 4,5 ; FG = 3,5 ; EG = 7 ; FH = 4) existe
vrai("EFGH du livre existe : EG² + FH² = 2(EF² + FG²)", nb("7") ** 2 + 4 ** 2 == 2 * (nb("4,5") ** 2 + nb("3,5") ** 2))
# exercice 4 : D symétrique de B par rapport à I milieu de [AC]
Ae, Be, Ce = P(0, 0), P(5, 1), P(2, 4)
I = milieu(Ae, Ce)
De = 2 * I - Be
vrai("ex 4 : ABCD parallélogramme", est_pg(Ae, Be, Ce, De))
# évaluation
vrai("éval : IE = 2,5 ≠ IG = 2,6", nb("2,5") != nb("2,6"))

# III. Côtés
ex(3)
vrai("AB = DC", d(A, B) == d(D, C))
vrai("AD = BC", d(A, D) == d(B, C))
vrai("codage [AB]", trait_codage(P("2,0", "-0,13"), P("2,0", "0,13"), A, B))
vrai("codage [DC]", trait_codage(P("3,2", "1,87"), P("3,2", "2,13"), D, C))
for p, q in ((("0,688", "0,895"), ("0,465", "1,028")), (("0,735", "0,972"), ("0,512", "1,105"))):
    vrai("double codage [AD]", trait_codage(P(*p), P(*q), A, D))
for p, q in ((("4,688", "0,895"), ("4,465", "1,028")), (("4,735", "0,972"), ("4,512", "1,105"))):
    vrai("double codage [BC]", trait_codage(P(*p), P(*q), B, C))
calc("2 × (4,5 + 3,5)", "16")
vrai("ex 7 : EF = 4 ≠ GH = 6", 4 != 6)
# exercice 8 : BOUE et BRUT parallélogrammes => TORE parallélogramme, TE = RO
Bb, Ub = P(0, 0), P(6, 2)
S = milieu(Bb, Ub)
Ob, Rb = P(4, -1), P(5, 4)
Eb, Tb = 2 * S - Ob, 2 * S - Rb
vrai("ex 8 : BOUE parallélogramme", est_pg(Bb, Ob, Ub, Eb))
vrai("ex 8 : BRUT parallélogramme", est_pg(Bb, Rb, Ub, Tb))
vrai("ex 8 : TORE parallélogramme", est_pg(Tb, Ob, Rb, Eb))
vrai("ex 8 : TE = RO", d(Tb, Eb) == d(Rb, Ob))
calc("2 × (5 + 3)", "16")

# IV. Angles
ex(4)
A4, B4 = P(0, 0), P(4, 0)
D4 = P("0,855", "2,349")
C4 = B4 + D4
vrai("figure des angles : C = (4,855 ; 2,349)", C4 == P("4,855", "2,349"))
pres = lambda desc, v, cible, tol=0.05: vrai(f"{desc} ≈ {cible}", abs(v - cible) < tol)
pres("angle DAB", angle_deg(A4, B4, D4), 70)
pres("angle BCD", angle_deg(C4, B4, D4), 70)
pres("angle ABC", angle_deg(B4, A4, C4), 110)
pres("angle CDA", angle_deg(D4, C4, A4), 110)
vrai("AD = 2,5 (à 0,001 près)", abs(float(d(A4, D4)) - 2.5) < 1e-3)
# arcs : points de départ
vrai("arc en B part de (4,137 ; 0,376) à 70°",
     abs(4 + 0.4 * math.cos(math.radians(70)) - 4.137) < 1e-3 and abs(0.4 * math.sin(math.radians(70)) - 0.376) < 1e-3)
vrai("arc en D part de (0,718 ; 1,973) à 250°",
     abs(0.855 + 0.4 * math.cos(math.radians(250)) - 0.718) < 1e-3 and abs(2.349 + 0.4 * math.sin(math.radians(250)) - 1.973) < 1e-3)
vrai("arc en C part de (4,255 ; 2,349) à 180°", nb("4,855") - nb("0,6") == nb("4,255"))
# étiquettes des angles à l'intérieur des angles
vrai("étiquette 70° en A dans l'angle A", dans_angle(A4, B4, D4, P("1,25", "0,45")))
vrai("étiquette 70° en C dans l'angle C", dans_angle(C4, B4, D4, P("3,65", "1,9")))
vrai("étiquette 110° en B dans l'angle B", dans_angle(B4, A4, C4, P("3,35", "0,55")))
vrai("étiquette 110° en D dans l'angle D", dans_angle(D4, A4, C4, P("1,55", "1,8")))
calc("70 + 110", "180")
calc("180 - 65", "115")
calc("65 + 115 + 65 + 115", "360")
calc("180 - 55 - 25", "100")
# exercice 10 : une figure réalisant ABD = 25°, BCD = 55°
# triangle BCD : angles 55° en C, 25° en D, 100° en B ; A = B + D - C
Cx, Dx = P(0, 0), P(5, 0)
k = 5 * math.sin(math.radians(25)) / math.sin(math.radians(100))     # BC (loi des sinus)
Bx = sp.Matrix([k * math.cos(math.radians(55)), k * math.sin(math.radians(55))])
Ax = Bx + Dx - Cx
pres("ex 10 : angle BCD", angle_deg(Cx, Bx, Dx), 55, 1e-6)
pres("ex 10 : angle ABD", angle_deg(Bx, Ax, Dx), 25, 1e-6)
pres("ex 10 : angle DBC", angle_deg(Bx, Dx, Cx), 100, 1e-6)
solution("3x + 10 = 5x - 30", "20")
calc("3 × 20 + 10", "70")
solution("x + 2x = 180", "60")
calc("2 × 60", "120")

# V. Hauteur et aire
ex(5)
vrai("H pied de la hauteur : (DH) ⟂ (AB)", (D - H).dot(B - A) == 0)
vrai("H sur [AB]", colin(H - A, B - A) and 0 <= H[0] <= 4)
egal("aire ABCD = AB × DH (formule de l'aire du polygone)",
     abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in ((A, B), (B, C), (C, D), (D, A))) / 2), d(A, B) * d(D, H))
calc("3 × 5", "15")
calc("6 × 3,5", "21")
calc("2 × (6 + 4)", "20")
solution("4x = 21", "5,25")
vrai("ex 12 : la hauteur 3,5 est plus courte que le côté oblique 4", nb("3,5") < 4)
calc("45 × 28", "1260")
calc("1260 × 350", "441000")
calc("2 × (45 + 32)", "154")
calc("154 × 60", "9240")
vrai("ex 13 : hauteur 28 < côté oblique 32", 28 < 32)
solution("2(x + 3 + x) = 30", "6")
calc("6 + 3", "9")

# VI. Évaluation et soutien
ex(6)
calc("8 ÷ 2", "4")
calc("5 ÷ 2", "2,5")
calc("2 × (6 + 4)", "20")
calc("180 - 72", "108")
calc("7 × 3", "21")
calc("180 - 50", "130")
# approfondissement : E, F milieux de [OA] et [OC] => EBFD parallélogramme
Ea, Fa = milieu(O, A), milieu(O, C)
vrai("approfondissement : EBFD parallélogramme", est_pg(Ea, B, Fa, D))

sys.exit(fin("f14"))
