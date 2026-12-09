# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-9 :
Angles d'un triangle et triangles particuliers (fiches/f09.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, ..., VI = 6).
Les figures TikZ sont vérifiées avec les mêmes formules (cos, sin, tan en degrés)."""
import math
import sys
import sympy as sp
from outils import *

deg = sp.pi / 180


def P(r, a):
    """Point (r cos a ; r sin a), a en degrés (comme dans la figure)."""
    return (r * sp.cos(a * deg), r * sp.sin(a * deg))


def angle(A, S, B):
    """Mesure en degrés de l'angle ASB (valeur numérique)."""
    u = sp.Matrix([A[0] - S[0], A[1] - S[1]])
    v = sp.Matrix([B[0] - S[0], B[1] - S[1]])
    c = u.dot(v) / (u.norm() * v.norm())
    c = max(-1.0, min(1.0, float(sp.N(c, 50))))
    return math.degrees(math.acos(c))


def d(A, B):
    return sp.sqrt((A[0] - B[0])**2 + (A[1] - B[1])**2)


def nature(m):
    m = nb(m)
    if m == 0: return "nul"
    if m < 90: return "aigu"
    if m == 90: return "droit"
    if m < 180: return "obtus"
    if m == 180: return "plat"
    if m == 360: return "plein"
    return "?"


def _bilan_angle(desc, valeur, attendu):
    vrai(f"{desc} = {attendu}°", abs(valeur - float(nb(attendu))) < 1e-9)


# I. Angles : définition, angles particuliers
ex(1)
calc("50 + 60 + 70", "180")                # situation : troisième angle mesuré environ 70°
vrai("lecture fausse 128 = 180 - 52", 180 - 52 == 128)
# figure de la définition : A(19;0), B = P(17;50) : angle aigu
O = (0, 0)
_bilan_angle("figure définition : AOB", angle((19, 0), O, P(17, 50)), "50")
vrai("figure définition : AOB aigu", nature(50) == "aigu")
for m, n in [("45", "aigu"), ("13,5", "aigu"), ("180", "plat"), ("100,4", "obtus"), ("89,9", "aigu"),
             ("179,9", "obtus"), ("65", "aigu"), ("130", "obtus"), ("90", "droit"), ("147", "obtus"),
             ("0", "nul"), ("360", "plein"), ("91", "obtus")]:
    vrai(f"{m}° est {n}", nature(m) == n)
vrai("90,5° n'est pas droit", nature("90,5") == "obtus")

# II. Angles adjacents, complémentaires, supplémentaires, opposés par le sommet
ex(2)
calc("34 + 56", "90"); calc("108 + 72", "180")
vrai("aucune autre paire de somme 90 ou 180",
     sorted((a, b) for a in [34, 108, 82, 72, 56] for b in [34, 108, 82, 72, 56] if a < b and a + b in (90, 180))
     == [(34, 56), (72, 108)])
# figure des angles adjacents : A(18;0), B = P(18;35), C = P(16;85)
_bilan_angle("figure adjacents : AOB", angle((18, 0), O, P(18, 35)), "35")
_bilan_angle("figure adjacents : BOC", angle(P(18, 35), O, P(16, 85)), "50")
calc("50 + 40", "90"); calc("130 + 50", "180")
# figure des angles opposés : A = P(9;10), C = -A, B = P(8,5;48), D = -B
A, B = P(9, 10), P(sp.Rational(17, 2), 48)
C, D = (-A[0], -A[1]), (-B[0], -B[1])
_bilan_angle("figure opposés : AOB", angle(A, O, B), "38")
_bilan_angle("figure opposés : COD", angle(C, O, D), "38")
vrai("figure opposés : A, O, C alignés", sp.simplify(A[0]*C[1] - A[1]*C[0]) == 0)
# application : A(-16;0), B(16;0), C = P(14;55), D = (14cos35 ; -14sin35)
A, B, C, D = (-16, 0), (16, 0), P(14, 55), (14*sp.cos(35*deg), -14*sp.sin(35*deg))
_bilan_angle("figure application : AOC", angle(A, O, C), "125")
_bilan_angle("figure application : COD", angle(C, O, D), "90")
_bilan_angle("figure application : COB", angle(C, O, B), "55")
_bilan_angle("figure application : BOD", angle(B, O, D), "35")
_bilan_angle("figure application : AOD", angle(A, O, D), "145")
calc("180 - 125", "55"); calc("90 - 55", "35"); calc("180 - 35", "145"); calc("55 + 35", "90")
vrai("erreur citée : 125 - 90 = 35 ≠ 55", 125 - 90 != 55)
# devoir
calc("90 - 35", "55"); calc("90 - 72", "18"); calc("180 - 35", "145"); calc("180 - 110", "70"); calc("180 - 90", "90")
calc("48 + 42", "90"); calc("125 + 65", "190"); vrai("190 ≠ 180", 190 != 180)

# III. Somme des angles d'un triangle
ex(3)
calc("50 + 60 + 70", "180"); calc("180 - (50 + 60)", "70")
# figure EFG : E(0;0), F(26;0), G = (26 sin60/sin70) (cos50 ; sin50)
E, F = (0, 0), (26, 0)
k = 26*sp.sin(60*deg)/sp.sin(70*deg)
G = (k*sp.cos(50*deg), k*sp.sin(50*deg))
_bilan_angle("figure EFG : E", angle(F, E, G), "50")
_bilan_angle("figure EFG : F", angle(G, F, E), "60")
_bilan_angle("figure EFG : G", angle(E, G, F), "70")
calc("180 - (72 + 22)", "86"); calc("72 + 22", "94")
calc("180 - (13,5 + 45,5)", "121"); calc("13,5 + 45,5", "59")
calc("180 - (70 + 30)", "80"); calc("180 - (40 + 75)", "65")
calc("120 + 75", "195"); vrai("195 > 180", 195 > 180)
calc("180 - (90 + 27)", "63"); calc("180 - (45 + 45)", "90")
vrai("deux angles obtus impossibles", 90 + 90 >= 180)

# IV. Triangles particuliers
ex(4)
calc("180 - (40 + 50)", "90"); calc("180 - 90", "90")
# figure rectangle : A(0;0), B(0;11), C(16;0)
_bilan_angle("figure rectangle : angle en A", angle((0, 11), (0, 0), (16, 0)), "90")
calc("90 - 34", "56"); calc("25 + 65", "90")
# figure isocèle : B(0;0), C(7;0), A(3,5 ; 3,5 tan70)
Bi, Ci, Ai = (0, 0), (7, 0), (sp.Rational(7, 2), sp.Rational(7, 2)*sp.tan(70*deg))
vrai("figure isocèle : AB = AC", sp.simplify(d(Ai, Bi) - d(Ai, Ci)) == 0)
_bilan_angle("figure isocèle : angle principal", angle(Bi, Ai, Ci), "40")
_bilan_angle("figure isocèle : angle à la base", angle(Ci, Bi, Ai), "70")
calc("(180 - 90)/2", "45")
# figure équilatérale : B(0;0), C(10;0), A(5 ; 5 sqrt3)
Be, Ce, Ae = (0, 0), (10, 0), (5, 5*sp.sqrt(3))
vrai("figure équilatérale : AB = BC = CA",
     sp.simplify(d(Ae, Be) - 10) == 0 and sp.simplify(d(Ae, Ce) - 10) == 0)
_bilan_angle("figure équilatérale : angle en B", angle(Ce, Be, Ae), "60")
calc("180/3", "60")
# application
calc("90 - 30", "60"); calc("(180 - 40)/2", "70"); calc("180 - (52 + 52)", "76"); calc("52 + 52", "104")
calc("180 - 104", "76"); calc("(180 - 90)/2", "45"); calc("15/3", "5")

# V. Inégalité triangulaire
ex(5)


def constructible(a, b, c):
    a, b, c = sorted([nb(a), nb(b), nb(c)])
    return c < a + b


vrai("3, 5, 7 : oui", constructible(3, 5, 7)); vrai("5, 7, 10 : oui", constructible(5, 7, 10))
vrai("3, 5, 12 : non", not constructible(3, 5, 12)); vrai("3, 5, 10 : non", not constructible(3, 5, 10))
vrai("12, 5, 7 : non (égalité)", not constructible(12, 5, 7) and 5 + 7 == 12)
vrai("21, 25, 42 : oui", constructible(21, 25, 42)); calc("21 + 25", "46")
vrai("7, 3, 4 : alignés", 3 + 4 == 7)
vrai("17, 5, 3 : non", not constructible(17, 5, 3)); calc("5 + 3", "8")
vrai("11, 5, 6 : non (égalité)", not constructible(11, 5, 6) and 5 + 6 == 11)
vrai("3,5 ; 4,5 ; 5,5 : oui", constructible("3,5", "4,5", "5,5")); calc("3,5 + 4,5", "8")
vrai("6, 4, 5 : oui", constructible(6, 4, 5)); calc("4 + 5", "9")
vrai("situation 4, 5, 10 : non", not constructible(4, 5, 10))
# figure : A(0;0), B(6;0), C(2,25 ; sqrt(16 - 2,25²)) ; arcs de 50° à 62° (centre A) et de 132° à 145° (centre B)
A, B = (0, 0), (6, 0)
C = (nb("2,25"), sp.sqrt(16 - nb("2,25")**2))
egal("figure : AC", d(A, C), "4"); egal("figure : BC", d(B, C), "5"); egal("figure : AB", d(A, B), "6")
aA = float(sp.atan2(C[1], C[0]) * 180 / sp.pi)
aB = float(sp.atan2(C[1], C[0] - 6) * 180 / sp.pi)
vrai("figure : C sur l'arc de centre A (50° à 62°)", 50 < aA < 62)
vrai("figure : C sur l'arc de centre B (132° à 145°)", 132 < aB < 145)

# VI. Synthèse, évaluation, soutien
ex(6)
for m, n in [("47", "aigu"), ("90", "droit"), ("135", "obtus"), ("180", "plat")]:
    vrai(f"{m}° est {n}", nature(m) == n)
calc("90 - 28", "62"); calc("180 - 28", "152")
calc("180 - (65 + 45)", "70")
calc("180 - (72 + 72)", "36")
vrai("4, 6, 11 : non", not constructible(4, 6, 11)); calc("4 + 6", "10")
vrai("5, 7, 9 : oui", constructible(5, 7, 9)); calc("5 + 7", "12")
calc("180 - (35 + 105)", "40"); calc("38 + 142", "180")
calc("180 - 60", "120"); calc("(180 - 120)/2", "30"); calc("60 + 30", "90")
calc("60 + 30 + 90", "180")   # triangle ABD : 60 + 30 + 90

sys.exit(fin("f09"))
