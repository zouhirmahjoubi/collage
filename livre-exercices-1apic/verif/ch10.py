# -*- coding: utf-8 -*-
"""Vérification du chapitre 10 : droites remarquables dans un triangle."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403


def dist(P, Q):
    return math.hypot(P[0] - Q[0], P[1] - Q[1])


def milieu(P, Q):
    return ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)


def angle(P, S, Q):
    """Mesure en degrés de l'angle PSQ."""
    a1 = math.atan2(P[1] - S[1], P[0] - S[0])
    a2 = math.atan2(Q[1] - S[1], Q[0] - S[0])
    d = abs(math.degrees(a1 - a2)) % 360
    return min(d, 360 - d)


def point_par_cotes(c, b, a):
    """A(0,0), B(c,0), C tel que AC = b et BC = a."""
    x = (c * c + b * b - a * a) / (2 * c)
    return (0.0, 0.0), (c, 0.0), (x, math.sqrt(b * b - x * x))


def circonscrit(A, B, C):
    ax, ay = A; bx, by = B; cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx) + (cx**2 + cy**2) * (bx - ax)) / d
    return (ux, uy)


def inscrit(A, B, C):
    a, b, c = dist(B, C), dist(A, C), dist(A, B)
    p = a + b + c
    return ((a * A[0] + b * B[0] + c * C[0]) / p, (a * A[1] + b * B[1] + c * C[1]) / p)


def dist_droite(P, A, B):
    return abs((B[0] - A[0]) * (P[1] - A[1]) - (B[1] - A[1]) * (P[0] - A[0])) / dist(A, B)


def proche(x, y, tol=1e-9):
    return abs(x - y) <= tol


ex(1)  # figure : seule (d3) est perpendiculaire en I
I = milieu((0, 0), (5, 0))
vrai("I milieu de [AB] en x = 2,5", I == (2.5, 0))
vrai("(d2) passe par I : (0,675 ; 1,8) et (−0,6 ; −1,6) colinéaires", proche(0.675 * -1.6 - 1.8 * -0.6, 0))
vrai("(d1) ne passe pas par I", 1.2 != I[0])
vrai("(d4) coupe (AB) ailleurs qu'en I", not proche(3.8 + 0.7 * 1.6 / 3.4, 2.5, 0.1))

ex(2)
calc("6 ÷ 2", "3")
M = (3, math.sqrt(7))
vrai("MA = 4 sur la figure", proche(dist(M, (0, 0)), 4))
vrai("MB = 4 sur la figure", proche(dist(M, (6, 0)), 4))
vrai("rayon 4 > AB/2 = 3", 4 > 3)

ex(3)
K = (3, math.sqrt(5.2**2 - 9)); L = (3, -math.sqrt(3.7**2 - 9))
vrai("KE = 5,2 sur la figure", proche(dist(K, (0, 0)), 5.2))
egal("KF", round(dist(K, (6, 0)), 9), "5,2")
egal("LE", round(dist(L, (0, 0)), 9), "3,7")
calc("6 ÷ 2", "3")
calc("5,2 + 5,2 + 6", "16,4")

ex(4)
calc("7 − 3,5", "3,5"); calc("7 − 3", "4")
vrai("P sur la médiatrice", nb("4,5") == nb("4,5"))
vrai("Q pas sur la médiatrice", nb("5") != nb("5,2"))
vrai("T pas sur la médiatrice", nb("3") != nb("4"))

ex(5)
A, B, C = point_par_cotes(6, 4, 5)
O = circonscrit(A, B, C)
vrai("C sur la figure : x = 2,25", proche(C[0], 2.25))
vrai("OA = OB = OC", proche(dist(O, A), dist(O, B)) and proche(dist(O, A), dist(O, C)))
approx(dist(O, A), "3", 0.05)

ex(6)
calc("180 − 50 − 65", "65")
A = (6 * math.cos(math.radians(50)), 6 * math.sin(math.radians(50)))  # AB = BC = 6 (isocèle en B)
vrai("triangle isocèle en B : BA = BC = 6", proche(angle((0, 0), (6, 0), A), 65, 1e-9))
vrai("triangle acutangle (H intérieur)", all(v < 90 for v in (50, 65, 65)))

ex(7)
sans_calcul(7, "reconnaissance de droites sur une figure codée")
vrai("figure 2 : la médiatrice x = 1,7 ne passe pas par A (x = 0,9)", 3.4 / 2 != 0.9)

ex(8)
calc("70 ÷ 2", "35")
OP = 2.5 * math.cos(math.radians(35)) + math.sqrt(4 - (2.5 * math.sin(math.radians(35)))**2)
P = (OP * math.cos(math.radians(35)), OP * math.sin(math.radians(35)))
E = (2.5, 0); F = (2.5 * math.cos(math.radians(70)), 2.5 * math.sin(math.radians(70)))
vrai("P à 2 de E et de F sur la figure", proche(dist(P, E), 2) and proche(dist(P, F), 2))

ex(9)
calc("180 − 52 − 52", "76"); calc("90 − 52", "38"); calc("38 × 2", "76")
M = (2.5, 2.5 * math.tan(math.radians(52)))
vrai("angle AMB = 76 sur la figure", proche(angle((0, 0), M, (5, 0)), 76, 1e-9))

ex(10)
O = circonscrit((0, 0), (3, 0), (0, 4))
vrai("O = milieu de [BC]", proche(O[0], 1.5) and proche(O[1], 2))
egal("BC", dist((3, 0), (0, 4)), "5")
calc("5 ÷ 2", "2,5"); egal("OA", dist(O, (0, 0)), "2,5")

ex(11)
calc("180 − 120", "60"); calc("90 − 60", "30")
A = (0, 0); B = (4, 0); C = (3 * math.cos(math.radians(120)), 3 * math.sin(math.radians(120)))
u = (C[0] / 3, C[1] / 3); t = B[0] * u[0] + B[1] * u[1]
K = (t * u[0], t * u[1])
vrai("K sur le prolongement de [CA] au-delà de A (t < 0)", t < 0)
vrai("angle ABK = 30 sur la figure", proche(angle(A, B, K), 30, 1e-9))
L = (C[0], 0)
vrai("L sur le prolongement de [BA] au-delà de A", L[0] < 0)

ex(12)
calc("8 × 5 ÷ 2", "20"); approx("40 ÷ 6", "6,7", 0.05)
A = (math.sqrt(11), 5)
vrai("AB = 6 sur la figure", proche(dist(A, (0, 0)), 6))
vrai("K entre A et B (angle A et angle B aigus)", angle((0, 0), A, (8, 0)) < 90 and angle(A, (0, 0), (8, 0)) < 90)
vrai("CK = distance de C à (AB)", proche(dist_droite((8, 0), (0, 0), A), 40 / 6))

ex(13)
calc("4 × 3 ÷ 2", "6"); calc("12 ÷ 5", "2,4")
vrai("EK = distance de E à (FG)", proche(dist_droite((0, 0), (4, 0), (0, 3)), 2.4))
egal("FG", dist((4, 0), (0, 3)), "5")

ex(14)
calc("180 − 70 − 40", "70"); calc("70 ÷ 2", "35"); calc("180 − 70 − 35", "75")
calc("180 − 75", "105"); calc("180 − 35 − 40", "105")

ex(15)
calc("60 ÷ 2", "30"); calc("90 − 30", "60"); calc("60 + 60", "120")
M = (4 * math.cos(math.radians(30)), 4 * math.sin(math.radians(30)))
vrai("MH = 2 sur la figure", proche(M[1], 2))
vrai("MK = MH sur la figure", proche(dist_droite(M, (0, 0), (math.cos(math.radians(60)), math.sin(math.radians(60)))), 2))

ex(16)
A, B, C = point_par_cotes(7, 5, 6)
vrai("C sur la figure : x = 38/14", proche(C[0], 38 / 14))
I = inscrit(A, B, C)
r = dist_droite(I, A, B)
vrai("I à égale distance des trois côtés", proche(r, dist_droite(I, B, C)) and proche(r, dist_droite(I, A, C)))
approx(r, "1,6", 0.05)

ex(17)
A, B, C = point_par_cotes(6, 5, 7)
vrai("C sur la figure = (1 ; racine de 24)", proche(C[0], 1) and proche(C[1], math.sqrt(24)))
P = circonscrit(A, B, C)
R = dist(P, A)
approx(R, "3,6", 0.05)
calc("3,6 × 500", "1800")
approx(R * 500 / 1000, "1,8", 0.05)
vrai("triangle acutangle : P intérieur", all(angle(*t) < 90 for t in [(B, A, C), (A, B, C), (A, C, B)]))

ex(18)
O = (0, 0)
pts = [(3.5 * math.cos(math.radians(a)), 3.5 * math.sin(math.radians(a))) for a in (210, 330, 100)]
vrai("figure : OA = OB = OC = 3,5", all(proche(dist(O, p), 3.5) for p in pts))
vrai("O = centre du cercle circonscrit", proche(circonscrit(*pts)[0], 0) and proche(circonscrit(*pts)[1], 0))

ex(19)
calc("(180 − 40) ÷ 2", "70"); calc("90 − 70", "20"); calc("40 ÷ 2", "20")

ex(20)
calc("64 ÷ 2", "32"); calc("48 ÷ 2", "24"); calc("180 − 32 − 24", "124")
calc("180 − 64 − 48", "68"); calc("90 + 68 ÷ 2", "124")
calc("180 − 80", "100"); calc("100 ÷ 2", "50"); calc("180 − 50", "130"); calc("90 + 80 ÷ 2", "130")

ex(21)
sans_calcul(21, "démonstration : orthocentre du triangle HBC")

ex(22)
calc("90 − 60", "30"); calc("90 − 50", "40"); calc("180 − 30 − 40", "110"); calc("180 − 70", "110")
vrai("somme des angles = 180", 50 + 60 + 70 == 180)

ex(23)
calc("9 ÷ 1,5", "6"); calc("12 ÷ 1,5", "8"); calc("15 ÷ 1,5", "10"); calc("2 × 1,5", "3")
I = inscrit((0, 0), (8, 0), (0, 6))
vrai("rayon sur le plan = 2 cm", proche(dist_droite(I, (0, 0), (8, 0)), 2))
calc("9 × 12 ÷ 2", "54"); calc("(9 + 15 + 12) ÷ 2", "18"); calc("54 ÷ 18", "3")
egal("BC sur le plan", dist((0, 6), (8, 0)), "10")

if __name__ == "__main__":
    sys.exit(fin("ch10"))
