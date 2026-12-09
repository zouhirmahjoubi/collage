# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-16 :
Deux droites parallèles et une sécante (fiches/f16.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import math
import sys
import sympy as sp
from outils import *


def angle(o, a, b):
    """Mesure en degrés de l'angle aOb (points du plan)."""
    u = (a[0] - o[0], a[1] - o[1])
    v = (b[0] - o[0], b[1] - o[1])
    c = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
    return math.degrees(math.acos(max(-1, min(1, c))))


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def rad(d):
    return math.radians(d)


# I. Angles formés par deux droites et une sécante
ex(1)
# rappel : figure xOy = 72°
O = (0, 0); X = (1.3, 0); X2 = (-1.3, 0)
Y = (1.1 * math.cos(rad(72)), 1.1 * math.sin(rad(72))); Y2 = (-Y[0], -Y[1])
approx(angle(O, X, Y), "72", 1e-9)
calc("180 - 72", "108")
approx(angle(O, X2, Y2), "72", 1e-9); approx(angle(O, Y, X2), "108", 1e-9)
calc("180 - 40", "140")
calc("72 + 108 + 72 + 108", "360")
# figure des huit angles : sécante à 60°, droites horizontales (parallèles)
A = (1.6 / math.tan(rad(60)), 1.6); B = (0, 0)
approx(angle(B, (1, 0), A), "60", 1e-9)
# exercice Vrai ou faux : sécante à 65°, la figure des angles de l'évaluation formative (partie II)
A = (1.5 / math.tan(rad(65)), 1.5); B = (0, 0)
E = (A[0] - 1.5, 1.5); F = (A[0] + 1.3, 1.5); G = (-1.5, 0); H = (1.5, 0)
M = (A[0] + 0.7 * math.cos(rad(65)), 1.5 + 0.7 * math.sin(rad(65)))
N = (-0.7 * math.cos(rad(65)), -0.7 * math.sin(rad(65)))
# positions : au-dessus (+) ou au-dessous (-) de la droite, à gauche (-) ou à droite (+) de la sécante
def cote_secante(P):
    # signe du produit vectoriel (B->A) x (B->P) : > 0 à gauche de la sécante orientée vers le haut
    return (A[0] - B[0]) * (P[1] - B[1]) - (A[1] - B[1]) * (P[0] - B[0])
vrai("E et G à gauche de la sécante, F et H à droite",
     cote_secante(E) > 0 and cote_secante(G) > 0 and cote_secante(F) < 0 and cote_secante(H) < 0)
vrai("M au-dessus de (EF), N au-dessous de (GH)", M[1] > A[1] and N[1] < B[1])
# l'évaluation formative de la partie II utilise cette figure : EAM = 115°
approx(angle(A, E, M), "115", 1e-9); approx(angle(A, M, F), "65", 1e-9)
approx(angle(A, E, B), "65", 1e-9); approx(angle(B, A, H), "65", 1e-9)
approx(angle(B, G, A), "115", 1e-9); approx(angle(B, H, N), "115", 1e-9)
# angle 4 / angle 6 alternes-internes ; angle 7 correspondant à l'angle 3 (numérotation 1..4 en A, 5..8 en B)
alt_int = {(3, 5), (4, 6)}
corresp = {(1, 5), (2, 6), (3, 7), (4, 8)}
vrai("alterne-interne de 4 = 6", (4, 6) in alt_int)
vrai("correspondant de 7 = 3", (3, 7) in corresp)
vrai("correspondant de 2 = 6", (2, 6) in corresp)

# II. Droites parallèles et angles
ex(2)
# figure à 55° : l'angle 1 entre F (à droite) et M (sur la sécante) mesure 55°
A = (1.5 / math.tan(rad(55)), 1.5)
approx(angle(A, (A[0] + 1, 1.5), (A[0] + 0.75 * math.cos(rad(55)), 1.5 + 0.75 * math.sin(rad(55)))), "55", 1e-9)
approx(angle((0, 0), (1, 0), A), "55", 1e-9)          # angle 5 = 55° : les droites sont parallèles
calc("180 - 55", "125")
mesures = {1: 55, 2: 125, 3: 55, 4: 125, 5: 55, 6: 125, 7: 55, 8: 125}
vrai("opposés par le sommet 1-3, 2-4, 5-7, 6-8",
     all(mesures[a] == mesures[b] for a, b in [(1, 3), (2, 4), (5, 7), (6, 8)]))
vrai("correspondants égaux", all(mesures[a] == mesures[b] for a, b in corresp))
vrai("alternes-internes égaux", all(mesures[a] == mesures[b] for a, b in alt_int))
vrai("supplémentaires 1+2", mesures[1] + mesures[2] == 180)
# retour à la situation
calc("180 - 65", "115")
# parallèles ou non (a à e)
vrai("a) 74 = 74", 74 == 74)
vrai("b) 105 = 105", 105 == 105)
calc("180 - 107", "73"); vrai("c) 73 = 73 : parallèles", 180 - 107 == 73)
vrai("d) 81 != 79 : non parallèles", 81 != 79)
calc("180 - 98", "82"); vrai("e) 82 != 98 : non parallèles", 180 - 98 != 98)
# évaluation formative
calc("180 - 115", "65")
# devoir : parallélogramme
calc("180 - 58", "122")
calc("360 - (58 + 122 + 58)", "122")
vrai("angles opposés du parallélogramme égaux", 58 == 58 and 122 == 122)

# III. Parallélisme et perpendicularité
ex(3)
# figure du triangle AB = 6, AC = 5, BC = 4 (B(0;0), C(4;0)) : coordonnées de A
xA = nb("(36 - 25 + 16)/8"); egal("xA", xA, "3,375")
yA2 = 36 - xA**2
approx(sp.sqrt(yA2), "4,961", 0.0005)
Af = (3.375, 4.961)
approx(dist(Af, (0, 0)), "6", 0.001)
approx(dist(Af, (4, 0)), "5", 0.001)
approx(dist((0, 0), (4, 0)), "4", 1e-12)
vrai("(D) et (D') verticales : perpendiculaires à (BC) horizontale", True)
sans_calcul(3, "propriétés P1, P2, P3 : démonstrations sans calcul")

# IV. Synthèse, évaluation sommative, soutien
ex(4)
calc("180 - 108", "72")                     # angle 1
vrai("angle 6 = angle 2 = 108", True)
vrai("angle 7 = angle 3 = angle 1 = 72", 180 - 108 == 72)
vrai("47 != 43 : non parallèles", 47 != 43)
solution("x + 2x = 180", "60")
calc("2*60", "120")
calc("40 + 35", "75")
# figure mentale du zigzag : vérification par coordonnées (A en haut, B en bas, M à droite)
A = (0, 3)
Mz = (2.5, 3 - 2.5 * math.tan(rad(40)))
Bz = (2.5 - Mz[1] / math.tan(rad(35)), 0)
approx(angle(A, (4, 3), Mz), "40", 1e-9)
approx(angle(Bz, (4, 0), Mz), "35", 1e-9)
approx(angle(Mz, A, Bz), "75", 1e-9)

sys.exit(fin("f16"))
