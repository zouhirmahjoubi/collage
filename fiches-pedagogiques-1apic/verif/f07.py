# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-7 :
Notions de géométrie (fiches/f07.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, ..., VII = 7).
Les figures TikZ sont vérifiées avec les mêmes coordonnées (cos, sin en degrés)."""
import sys
import sympy as sp
from outils import *

deg = sp.pi / 180


def pt(x, y):
    return (nb(x) if isinstance(x, str) else sp.nsimplify(x) if isinstance(x, float) else x,
            nb(y) if isinstance(y, str) else sp.nsimplify(y) if isinstance(y, float) else y)


def vec(A, B):
    return (B[0] - A[0], B[1] - A[1])


def det(u, v):
    return sp.simplify(u[0] * v[1] - u[1] * v[0])


def dot(u, v):
    return sp.simplify(u[0] * v[0] + u[1] * v[1])


def alignes(A, B, C):
    return det(vec(A, B), vec(A, C)) == 0


def d(A, B):
    return sp.sqrt((A[0] - B[0])**2 + (A[1] - B[1])**2)


def P(r, a):
    return (r * sp.cos(a * deg), r * sp.sin(a * deg))


def droites(n):
    """Nombre de droites passant par deux points parmi n (trois jamais alignés)."""
    return n * (n - 1) // 2


# I. Propriétés directes
ex(1)
# figure : droite (AB) avec A(0;4), B(20;10), tracée de (-3;3,1) à (24;11,2) ; G(16;0) hors de (AB)
A, B, G = pt(0, 4), pt(20, 10), pt(16, 0)
vrai("figure I : (-3 ; 3,1) sur (AB)", alignes(A, B, pt(-3, "3,1")))
vrai("figure I : (24 ; 11,2) sur (AB)", alignes(A, B, pt(24, "11,2")))
vrai("figure I : G n'est pas sur (AB)", not alignes(A, B, G))
# droites par E(34;6) : trois directions distinctes 0°, 55°, 120°
vrai("figure I : trois droites distinctes par E", len({0, 55, 120}) == 3)
calc("2 * 800", "1600")                      # situation, question 2 (corrigée en III)

# II. Droite, demi-droite, points alignés
ex(2)
# figure (Delta) : de (0;0) à (20;5), A(8;2) dessus, B(14;9) hors
O = pt(0, 0); Q = pt(20, 5)
vrai("figure droite : A(8;2) ∈ (Δ)", alignes(O, Q, pt(8, 2)))
vrai("figure droite : B(14;9) ∉ (Δ)", not alignes(O, Q, pt(14, 9)))
# figure « Lire une figure » : (d) de (-0,6;-0,15) à (6,2;1,55)
d1, d2 = pt("-0,6", "-0,15"), pt("6,2", "1,55")
fig = {"A": pt(0, 0), "B": pt("1,6", "0,4"), "C": pt("3,6", "0,9"), "E": pt("5,6", "1,4"),
       "D": pt(2, 2), "F": pt("4,4", "-0,4")}
for nom in "ABCE":
    vrai(f"figure (d) : {nom} ∈ (d)", alignes(d1, d2, fig[nom]))
for nom in "DF":
    vrai(f"figure (d) : {nom} ∉ (d)", not alignes(d1, d2, fig[nom]))
vrai("A, D, C non alignés", not alignes(fig["A"], fig["D"], fig["C"]))
# quadrillage : A(0;0) B(2;1) C(6;3) D(1;4) E(3;3) F(5;2) G(5;4)
q = {"A": pt(0, 0), "B": pt(2, 1), "C": pt(6, 3), "D": pt(1, 4), "E": pt(3, 3), "F": pt(5, 2), "G": pt(5, 4)}
vrai("A, B, C alignés", alignes(q["A"], q["B"], q["C"]))
vrai("déplacement B→C = 2 × déplacement A→B", vec(q["B"], q["C"]) == tuple(2 * c for c in vec(q["A"], q["B"])))
vrai("D, E, F alignés", alignes(q["D"], q["E"], q["F"]))
vrai("D→E = E→F = (2 ; -1)", vec(q["D"], q["E"]) == vec(q["E"], q["F"]) == (2, -1))
vrai("A, E, G non alignés", not alignes(q["A"], q["E"], q["G"]))
vrai("A→E = (3;3), E→G = (2;1)", vec(q["A"], q["E"]) == (3, 3) and vec(q["E"], q["G"]) == (2, 1))
vrai("B, E, D non alignés", not alignes(q["B"], q["E"], q["D"]))
# nombre de droites
egal("3 points", droites(3), "3"); egal("4 points", droites(4), "6"); egal("5 points", droites(5), "10")
calc("5 * 4", "20"); calc("20 / 2", "10")
# évaluation : A0 B1,5 C3 D4,5 E6,5 sur une droite
x = {"A": nb("0"), "B": nb("1,5"), "C": nb("3"), "D": nb("4,5"), "E": nb("6,5")}


def dans_ddte(M, O, X):
    """M ∈ [OX) sur une droite graduée."""
    return (x[M] - x[O]) * (x[X] - x[O]) >= 0


vrai("E ∈ [BD)", dans_ddte("E", "B", "D")); vrai("A ∉ [BD)", not dans_ddte("A", "B", "D"))
vrai("A ∈ [CA)", dans_ddte("A", "C", "A")); vrai("D ∉ [CB)", not dans_ddte("D", "C", "B"))
vrai("B ∉ [DE)", not dans_ddte("B", "D", "E"))

# III. Segment et milieu
ex(3)
calc("2 + 4", "6"); calc("6 - 3", "3")
vrai("J existe : JA = JB = 4 > 3 = AB/2", 4 > 3)
egal("J à √7 cm de (AB)", sp.sqrt(4**2 - 3**2), sp.sqrt(7))
# application du cours : P(0) A(7) G(14) E(21) S(28) mm, 3,5 mm pour 1 cm
pos = {"P": 0, "A": 7, "G": 14, "E": 21, "S": 28}
cm = {k: sp.Rational(v * 2, 7) for k, v in pos.items()}   # 3,5 mm = 1 cm
egal("AE = 4 cm", cm["E"] - cm["A"], "4")
vrai("G milieu de [AE]", cm["G"] == (cm["A"] + cm["E"]) / 2)
vrai("A milieu de [PG]", cm["A"] == (cm["P"] + cm["G"]) / 2)
vrai("G milieu de [SP]", cm["G"] == (cm["S"] + cm["P"]) / 2)
for s, v in [("PA", "2"), ("AG", "2"), ("GE", "2"), ("ES", "2"), ("PG", "4"), ("AE", "4"), ("GS", "4"), ("PE", "6"), ("AS", "6")]:
    egal(s, abs(cm[s[1]] - cm[s[0]]), v)
calc("9,4 / 2", "4,7"); calc("2 * 3,8", "7,6"); calc("5,2 - 2,6", "2,6")
calc("4,5 + 2,7", "7,2"); calc("10,4 - 6,8", "3,6"); calc("2 * 800", "1600")
calc("7,4 / 2", "3,7"); calc("2,5 + 3,1", "5,6")
# route : AD = 42, AB = 9, CD = 15
calc("42 - 9 - 15", "18"); calc("9 + 18 / 2", "18"); calc("42 / 2", "21"); calc("21 - 18", "3")
# figure milieu : A(0) I(12) B(24)
vrai("figure milieu : IA = IB", 12 - 0 == 24 - 12)

# IV. Positions de deux droites
ex(4)
# sécantes : (0;0)-(16;8) et (0;8)-(16;0), point commun (8;4) ; étiquette A à gauche de (7;4)
vrai("figure sécantes : (8;4) sur les deux", alignes(pt(0, 0), pt(16, 8), pt(8, 4)) and alignes(pt(0, 8), pt(16, 0), pt(8, 4)))
vrai("figure sécantes : directions différentes", det((16, 8), (16, -8)) != 0)
# parallèles : (0;0)-(16;4) et (0;6)-(16;10)
vrai("figure parallèles : même direction", det(vec(pt(0, 0), pt(16, 4)), vec(pt(0, 6), pt(16, 10))) == 0)
vrai("figure parallèles : distinctes", not alignes(pt(0, 0), pt(16, 4), pt(0, 6)))
# quadrillage : d1 (0;0)-(8;4), d2 (0;2)-(6;5), d3 (5;5)-(7,5;0), d4 (0;5)-(8;1)
D1 = (pt(0, 0), pt(8, 4)); D2 = (pt(0, 2), pt(6, 5)); D3 = (pt(5, 5), pt("7,5", 0)); D4 = (pt(0, 5), pt(8, 1))
u = {i: vec(*D) for i, D in {1: D1, 2: D2, 3: D3, 4: D4}.items()}
vrai("d1 ∥ d2", det(u[1], u[2]) == 0 and not alignes(D1[0], D1[1], D2[0]))
vrai("d1, d4 sécantes", det(u[1], u[4]) != 0)
vrai("d2, d4 sécantes", det(u[2], u[4]) != 0)
vrai("direction d1 : 2 à droite, 1 en haut", u[1] == (8, 4))
# K(2;0) hors des droites ; parallèle à d1 par K : (4;1)
K = pt(2, 0)
vrai("K ∉ d1, d2, d4", all(not alignes(D[0], D[1], K) for D in (D1, D2, D4)))
vrai("parallèle par K : K + (2;1)", det(vec(K, pt(4, 1)), u[1]) == 0)

# intersections dans le cadre 8 × 5
def inter(Da, Db):
    t, s = sp.symbols("t s")
    (a0, a1), (b0, b1) = Da, Db
    sol = sp.solve([a0[0] + t * (a1[0] - a0[0]) - b0[0] - s * (b1[0] - b0[0]),
                    a0[1] + t * (a1[1] - a0[1]) - b0[1] - s * (b1[1] - b0[1])], [t, s], dict=True)[0]
    return (a0[0] + sol[t] * (a1[0] - a0[0]), a0[1] + sol[t] * (a1[1] - a0[1])), sol[t], sol[s]


for (na, Da), (nb_, Db) in [((1, D1), (4, D4)), ((2, D2), (4, D4)), ((1, D1), (3, D3)), ((2, D2), (3, D3))]:
    I, t, s = inter(Da, Db)
    vrai(f"d{na} ∩ d{nb_} = {I} dans les segments tracés", 0 <= t <= 1 and 0 <= s <= 1)

# V. Perpendiculaires, projeté orthogonal
ex(5)
# figure ⊥ : (D) (0;0)-(17;0), (Δ) (7;-4)-(7;10), A(7;0)
vrai("figure ⊥ : (D) ⊥ (Δ)", dot((17, 0), (0, 14)) == 0)
vrai("figure ⊥ : A sur les deux", alignes(pt(0, 0), pt(17, 0), pt(7, 0)) and alignes(pt(7, -4), pt(7, 10), pt(7, 0)))
# projeté : (D) (0;0)-(19;0), M(13;14), H(13;0) ; 1 mm par unité
M, H = pt(13, 14), pt(13, 0)
vrai("H ∈ (D)", alignes(pt(0, 0), pt(19, 0), H))
vrai("(MH) ⊥ (D)", dot(vec(H, M), (19, 0)) == 0)
egal("MH = 14 mm = 1,4 cm", d(M, H) / 10, "1,4")
# quadrillage de IV : d1 ⊥ d3, d2 ⊥ d3, d3 et d4 non perpendiculaires
vrai("d1 ⊥ d3", dot(u[1], u[3]) == 0)
vrai("d2 ⊥ d3", dot(u[2], u[3]) == 0)
vrai("d3, d4 sécantes non perpendiculaires", det(u[3], u[4]) != 0 and dot(u[3], u[4]) != 0)

# VI. Propriétés de parallélisme et de perpendicularité
ex(6)
# figure P1 : trois droites de direction (18;3)
vrai("P1 : (D), (D1), (D2) même direction", det((18, 3), (18, 3)) == 0)
vrai("P1 : droites distinctes", not alignes(pt(0, 0), pt(18, 3), pt(0, 6)) and not alignes(pt(0, 6), pt(18, 9), pt(0, 12)))
# figure P2 : (D) horizontale, (D1) x = 5, (D2) x = 14
vrai("P2 : (D1) ⊥ (D) et (D2) ⊥ (D)", dot((0, 16), (20, 0)) == 0)
vrai("P2 : (D1) ∥ (D2)", det((0, 16), (0, 16)) == 0 and 5 != 14)
# figure P3 : (D1) y = 0, (D2) y = 9, (Δ) x = 8
vrai("P3 : (D1) ∥ (D2)", det((20, 0), (20, 0)) == 0 and 0 != 9)
vrai("P3 : (Δ) ⊥ (D1) et (Δ) ⊥ (D2)", dot((0, 17), (20, 0)) == 0)
# application du cours : A(0;0), B(0;3), C(4;0), (D) : x = 4
A, B, C = pt(0, 0), pt(0, 3), pt(4, 0)
egal("AB = 3 cm", d(A, B), "3"); egal("AC = 4 cm", d(A, C), "4")
vrai("ABC rectangle en A", dot(vec(A, B), vec(A, C)) == 0)
vrai("(D) ⊥ (AC) en C", dot((0, sp.Rational(42, 10)), vec(A, C)) == 0)
vrai("(D) ∥ (AB) (P2)", det((0, 1), vec(A, B)) == 0)
# quadrilatère à trois angles droits (rotation de 20°)
A = pt(0, 0); B = P(5, 20); D = (-sp.Rational(28, 10) * sp.sin(20 * deg), sp.Rational(28, 10) * sp.cos(20 * deg))
C = (B[0] + D[0], B[1] + D[1])
for nom, S, X, Y in [("A", A, D, B), ("B", B, A, C), ("C", C, B, D), ("D", D, C, A)]:
    vrai(f"quadrilatère : angle droit en {nom}", dot(vec(S, X), vec(S, Y)) == 0)
vrai("(AD) ∥ (BC)", det(vec(A, D), vec(B, C)) == 0)
vrai("(AB) ∥ (DC)", det(vec(A, B), vec(D, C)) == 0)
vrai("largeur de la figure < 45 mm", float((B[0] - D[0]) * 5) < 45)
# Fès, situation et chaîne : modèle par directions (R1 horizontale)
R1 = (1, 0); R2 = (1, 0); Bv = (0, 1); V = (1, 0)
vrai("Fès 1 (P3) : (B) ⊥ (R2)", dot(Bv, R1) == 0 and det(R1, R2) == 0 and dot(Bv, R2) == 0)
vrai("Fès 2 (P2) : (V) ∥ (R1)", dot(V, Bv) == 0 and det(V, R1) == 0)
vrai("Fès 3 (P1) : (V) ∥ (R2)", det(V, R2) == 0)
vrai("situation (P2) : (R1) ⊥ (B) et (R2) ⊥ (B) ⇒ (R1) ∥ (R2)", dot(R1, Bv) == 0 and dot(R2, Bv) == 0 and det(R1, R2) == 0)
e1 = (0, 1); e2 = (1, 0); e3 = (0, 1); e4 = (0, 1); e5 = (1, 0)
vrai("chaîne : données", dot(e1, e2) == 0 and dot(e3, e2) == 0 and det(e4, e3) == 0 and dot(e5, e4) == 0)
vrai("chaîne : d1 ∥ d3, d1 ∥ d4, d5 ⊥ d1, d5 ∥ d2",
     det(e1, e3) == 0 and det(e1, e4) == 0 and dot(e5, e1) == 0 and det(e5, e2) == 0)

# VII. Synthèse, évaluation, soutien
ex(7)
calc("8,6 / 2", "4,3"); calc("2 * 2,7", "5,4"); calc("9 - 3,5", "5,5")
calc("2 + 2 + 2 + 2 + 2", "10")              # barème
calc("5 + 3", "8"); calc("8 / 2", "4"); calc("5 - 4", "1")
calc("8 / 2", "4"); calc("6 / 2", "3"); calc("4 + 3", "7"); calc("4 - 3", "1")
vrai("cas C entre A et B possible : BC = 6 < AB = 8", 6 < 8)
vrai("cas A entre B et C impossible : BC = 6 < AB = 8", not (6 >= 8))

sys.exit(fin("f07"))
