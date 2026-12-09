# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-10 :
Droites remarquables dans un triangle (fiches/f10.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import math
import sys
import sympy as sp
from outils import *

R = sp.Rational
TOL = 2e-3          # tolérance pour les coordonnées arrondies au millième des figures


def P(x, y):
    return sp.Matrix([nb(x), nb(y)])


def d(a, b):
    return sp.sqrt((a - b).dot(a - b))


def dot(u, v):
    return u.dot(v)


def sur_droite(m, a, b):
    """m est sur la droite (ab) (déterminant nul)."""
    u, v = b - a, m - a
    return u[0] * v[1] - u[1] * v[0]


def pres(desc, valeur, cible=0, tol=TOL):
    vrai(desc, abs(float(nb(valeur) if isinstance(valeur, str) else valeur) - float(nb(cible) if isinstance(cible, str) else cible)) <= tol)


def angle_deg(a, s, b):
    """mesure en degrés de l'angle de sommet s."""
    u, v = a - s, b - s
    return math.degrees(math.acos(float(dot(u, v) / (d(a, s) * d(b, s)))))


def aigus(a, b, c):
    """triangle de côtés a, b, c : vrai si ses trois angles sont aigus."""
    a, b, c = sorted((nb(a), nb(b), nb(c)))
    return c ** 2 < a ** 2 + b ** 2


def triangle_existe(a, b, c):
    a, b, c = sorted((nb(a), nb(b), nb(c)))
    return c < a + b


def rayon_circonscrit(a, b, c):
    a, b, c = nb(a), nb(b), nb(c)
    s = (a + b + c) / 2
    aire = sp.sqrt(s * (s - a) * (s - b) * (s - c))
    return a * b * c / (4 * aire)


# I. Situation de départ et médiatrice d'un segment
ex(1)
vrai("triangle 6 ; 7 ; 5 constructible", triangle_existe(6, 7, 5))
approx(rayon_circonscrit(6, 7, 5), "3,6", 0.05)          # PA mesuré sur le plan
calc("3,6 × 500", "1800")
vrai("écartements 4, 5, 6 cm > AB/2 = 3 cm", all(r > 3 for r in (4, 5, 6)))
calc("6 ÷ 2", "3")
# figure de la définition
A, B, I, M = P(0, 0), P(4, 0), P(2, 0), P(2, "2,6")
egal("I milieu de [AB]", (A + B)[0] / 2, I[0])
vrai("(IM) perpendiculaire à (AB)", dot(M - I, B - A) == 0)
egal("MA = MB", d(M, A) - d(M, B), 0)
vrai("codages au milieu de [AI] et [IB] (x = 1 et x = 3)", (A[0] + I[0]) / 2 == 1 and (I[0] + B[0]) / 2 == 3)
# figure de la construction au compas (arcs de rayon 3, A(0;0), B(4;0))
Mc, Nc = P(2, "2,236"), P(2, "-2,236")
pres("MA = 3", d(Mc, A), 3); pres("MB = 3", d(Mc, B), 3); pres("NA = 3", d(Nc, A), 3)
vrai("écartement 3 > 4/2", 3 > 2)
for cx, deb, ang, (x0, y0) in ((0, 38, 58, ("2,364", "1,847")), (0, -58, -38, ("1,590", "-2,544")),
                               (4, 122, 142, ("2,410", "2,544")), (4, -142, -122, ("1,636", "-1,847"))):
    pres(f"début d'arc ({x0} ; {y0}) sur le cercle de centre ({cx} ; 0)", d(P(x0, y0), P(cx, 0)), 3)
    pres(f"début d'arc à l'angle {deb}°", math.degrees(math.atan2(float(nb(y0)), float(nb(x0)) - cx)), deb, 0.05)
for cx, pt, a0, a1 in ((0, Mc, 38, 58), (0, Nc, -58, -38), (4, Mc, 122, 142), (4, Nc, -142, -122)):
    a = math.degrees(math.atan2(float(pt[1]), float(pt[0]) - cx))
    vrai(f"l'arc [{a0}° ; {a1}°] contient le point d'intersection ({a:.2f}°)", a0 < a < a1)
# exercices 1 et 2
calc("5,2 + 5,2 + 6", "16,4"); calc("6 ÷ 2", "3")
calc("7 - 3,5", "3,5"); calc("7 - 3", "4")
vrai("Q : 5 ≠ 5,2", nb("5") != nb("5,2")); vrai("T : 4 ≠ 3", 4 != 3)

# II. Médiatrices d'un triangle
ex(2)
vrai("triangle 6 ; 5 ; 4 constructible", triangle_existe(6, 5, 4))
A, B, C, O = P(0, 0), P(6, 0), P(2, 4), P(3, 1)
egal("OA = OB", d(O, A) - d(O, B), 0); egal("OA = OC", d(O, A) - d(O, C), 0)
egal("OA² = 10", d(O, A) ** 2, 10)
pres("rayon tracé 3,1623 = √10", sp.sqrt(10), "3,1623", 1e-4)
# segments de médiatrices dessinés
vrai("médiatrice de [AB] : x = 3, perpendiculaire à (AB)", dot(P(3, "3,6") - P(3, "-1,6"), B - A) == 0)
for p in (P(3, "-1,6"), P(3, "3,6"), O):
    vrai("point sur la médiatrice de [AB]", d(p, A) == d(p, B))
for p in (P("2,2", "0,2"), P("5,2", "3,2"), O):
    egal("point sur la médiatrice de [BC]", d(p, B) - d(p, C), 0)
for p in (P("-0,4", "2,7"), P("4,6", "0,2"), O):
    egal("point sur la médiatrice de [AC]", d(p, A) - d(p, C), 0)
vrai("triangle ABC de la figure : trois angles aigus (O à l'intérieur)",
     all(dot(q - s, r - s) > 0 for s, q, r in ((A, B, C), (B, A, C), (C, A, B))))
# situation et exercices 3, 4
calc("3,6 × 500", "1800")
egal("BC (rectangle 3 ; 4)", sp.sqrt(3 ** 2 + 4 ** 2), 5)
calc("5 ÷ 2", "2,5")
vrai("MNP : MN = 5, MP = 6, NP = 3 constructible", triangle_existe(5, 6, 3))
vrai("angle N obtus (36 > 25 + 9)", 6 ** 2 > 5 ** 2 + 3 ** 2)

# III. Hauteurs d'un triangle
ex(3)
vrai("triangle de l'activité 3 (6 ; 5 ; 4) acutangle", aigus(6, 5, 4))
A, B, C = P(0, 0), P(6, 0), P(2, 4)
Ha, Hb, Hc, H = P(3, 3), P("1,2", "2,4"), P(2, 0), P(2, 2)
vrai("Ha sur (BC)", sur_droite(Ha, B, C) == 0); vrai("(AHa) ⊥ (BC)", dot(Ha - A, C - B) == 0)
vrai("Hb sur (AC)", sur_droite(Hb, A, C) == 0); vrai("(BHb) ⊥ (AC)", dot(Hb - B, C - A) == 0)
vrai("Hc sur (AB)", sur_droite(Hc, A, B) == 0); vrai("(CHc) ⊥ (AB)", dot(Hc - C, B - A) == 0)
for s, f in ((A, Ha), (B, Hb), (C, Hc)):
    vrai("H sur la hauteur", sur_droite(H, s, f) == 0)
# triangle obtus de l'exemple
B, C, A, H = P(0, 0), P(4, 0), P(-1, 2), P(-1, "-2,5")
Ka, Kc, Kb = P(-1, 0), P("0,8", "-1,6"), P("0,5517", "1,3793")
vrai("angle ABC obtus", dot(A - B, C - B) < 0)
vrai("Ka sur (BC) prolongée, hors de [BC]", sur_droite(Ka, B, C) == 0 and Ka[0] < 0)
vrai("(AKa) ⊥ (BC)", dot(Ka - A, C - B) == 0)
vrai("Kc sur (AB) prolongée, hors de [AB]", sur_droite(Kc, A, B) == 0 and Kc[1] < 0)
vrai("(CKc) ⊥ (AB)", dot(Kc - C, B - A) == 0)
pres("Kb ≈ (16/29 ; 40/29) sur (AC)", d(Kb, P(R(16, 29), R(40, 29))), 0, 1e-4)
vrai("(B Kb) ⊥ (AC) (valeur exacte)", dot(P(R(16, 29), R(40, 29)) - B, C - A) == 0)
for s, f in ((A, Ka), (C, Kc), (B, P(R(16, 29), R(40, 29)))):
    vrai("H sur la hauteur (triangle obtus)", sur_droite(H, s, f) == 0)
vrai("H hors du triangle (sous (BC))", H[1] < 0)
vrai("prolongements dessinés : (-1,4 ; 0) sur (BC), (1 ; -2) sur (AB)",
     sur_droite(P("-1,4", 0), B, C) == 0 and sur_droite(P(1, -2), A, B) == 0)
vrai("Ka et Kc sur les prolongements tracés", -nb("1,4") < Ka[0] < 0 and 0 < Kc[0] < 1)
# exercice 5
vrai("EFG : 3² + 4² = 5² (rectangle en E)", 3 ** 2 + 4 ** 2 == 5 ** 2)
calc("4 × 3 ÷ 2", "6"); solution("5x ÷ 2 = 6", "2,4"); calc("12 ÷ 5", "2,4")
# évaluation flash
calc("180 - 50 - 65", "65")

# IV. Bissectrice d'un angle
ex(4)
calc("80 ÷ 2", "40")
O, M, H, K = P(0, 0), P(4, 2), P(4, 0), P("2,4", "3,2")
X, Y, Z = P(5, 0), P("3,3", "4,4"), P(5, "2,5")
vrai("[Oy) dirigée par (3 ; 4)", sur_droite(Y, O, P(3, 4)) == 0)
vrai("z sur la bissectrice (direction (2 ; 1))", sur_droite(Z, O, M) == 0)
pres("angle xOz = angle zOy", angle_deg(X, O, M) - angle_deg(M, O, Y), 0, 1e-9)
pres("angle xOy = 53,13°", angle_deg(X, O, Y), "53,13", 0.005)
vrai("H pied sur [Ox)", H[1] == 0 and dot(M - H, X - O) == 0)
vrai("K pied sur [Oy)", sur_droite(K, O, Y) == 0 and dot(M - K, Y - O) == 0)
egal("MH = 2", d(M, H), 2); egal("MK = 2", d(M, K), 2)
for t0, t1 in ((("0,759", "0,179"), ("0,993", "0,234")), (("0,599", "0,500"), ("0,783", "0,654"))):
    a0 = math.degrees(math.atan2(float(nb(t0[1])), float(nb(t0[0]))))
    a1 = math.degrees(math.atan2(float(nb(t1[1])), float(nb(t1[0]))))
    vrai(f"petit trait de codage radial ({a0:.1f}° ≈ {a1:.1f}°)", abs(a0 - a1) < 0.2)
pres("1er codage au milieu de xOz", math.degrees(math.atan2(0.179, 0.759)), angle_deg(X, O, M) / 2, 0.2)
pres("2e codage au milieu de zOy", math.degrees(math.atan2(0.5, 0.599)),
     angle_deg(X, O, M) + angle_deg(M, O, Y) / 2, 0.2)
# exercices 6 et 7
calc("84 ÷ 2", "42")
calc("60 ÷ 2", "30"); calc("90 - 30", "60")

# V. Bissectrices d'un triangle
ex(5)
B, C, A, I, F = P(0, 0), P(14, 0), P(5, 12), P(6, 4), P(6, 0)
a, b, c = d(B, C), d(C, A), d(A, B)
egal("BC", a, 14); egal("CA", b, 15); egal("AB", c, 13)
egal("I = centre du cercle inscrit (abscisse)", (a * A[0] + b * B[0] + c * C[0]) / (a + b + c), 6)
egal("I = centre du cercle inscrit (ordonnée)", (a * A[1] + b * B[1] + c * C[1]) / (a + b + c), 4)


def dist_droite(m, p, q):
    return abs(sur_droite(m, p, q)) / d(p, q)


for p, q in ((B, C), (C, A), (A, B)):
    egal("distance de I à un côté = rayon 4", dist_droite(I, p, q), 4)
vrai("F pied de la perpendiculaire sur [BC]", F[1] == 0 and dot(I - F, C - B) == 0)
vrai("triangle 5 ; 6 ; 3 constructible", triangle_existe(5, 6, 3))
calc("180 - 70 - 40", "70"); calc("70 ÷ 2", "35"); calc("180 - 70 - 35", "75")
calc("180 - 75", "105"); calc("180 - 35 - 40", "105")
# devoir
calc("(180 - 40) ÷ 2", "70"); calc("90 - 70", "20"); calc("40 ÷ 2", "20")

# VI. Évaluation et soutien
ex(6)
calc("7 ÷ 2", "3,5")
vrai("P sur la médiatrice, Q non", nb("3,8") == nb("3,8") and nb("4") != nb("4,2"))
vrai("triangle 6 ; 5 ; 4 constructible", triangle_existe(6, 5, 4))
calc("76 ÷ 2", "38")
calc("64 ÷ 2", "32"); calc("48 ÷ 2", "24"); calc("180 - 32 - 24", "124")
sans_calcul(7, "constructions au compas (soutien)")

sys.exit(fin("f10"))
