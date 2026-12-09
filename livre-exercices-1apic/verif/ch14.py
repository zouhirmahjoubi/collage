# -*- coding: utf-8 -*-
"""Vérification du chapitre 14 : parallélogramme."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403


def vec(P, Q):
    return (Q[0] - P[0], Q[1] - P[1])


def colin(u, v, tol=1e-9):
    return abs(u[0] * v[1] - u[1] * v[0]) <= tol


def dist(P, Q):
    return math.hypot(P[0] - Q[0], P[1] - Q[1])


def milieu(P, Q):
    return ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)


def est_pg(A, B, C, D):
    return vec(A, B) == vec(D, C)


def angle(P, S, Q):
    a1 = math.atan2(P[1] - S[1], P[0] - S[0])
    a2 = math.atan2(Q[1] - S[1], Q[0] - S[0])
    d = abs(math.degrees(a1 - a2)) % 360
    return min(d, 360 - d)


def proche(x, y, tol=1e-9):
    return abs(x - y) <= tol


def pol(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


ex(1)
vrai("ABCD parallélogramme", est_pg((0, 0), (4, 0), (5, 2), (1, 2)))
vrai("EFGH non", not est_pg((7, 0), (11, 0), (10, 2), (8, 2)))
vrai("EF // HG mais EH non // FG", colin(vec((7, 0), (11, 0)), vec((8, 2), (10, 2))) and not colin(vec((7, 0), (8, 2)), vec((11, 0), (10, 2))))
vrai("IJKL parallélogramme", est_pg((13, 0), (15, 1), (15, 4), (13, 3)))
vrai("MNPQ non", not est_pg((18, 1), (20, 0), (22, 1), (20, 4)))
vrai("trajets M→N (2;−1) et Q→P (2;−3)", vec((17, 1), (19, 0)) == (2, -1) and vec((19, 4), (21, 1)) == (2, -3))

ex(2)
sans_calcul(2, "vocabulaire")
vrai("figure : ABCD parallélogramme", est_pg((0, 0), (5, 0), (6.2, 2.6), (1.2, 2.6)))

ex(3)
calc("7 ÷ 2", "3,5"); calc("4 ÷ 2", "2"); calc("2 × (4,5 + 3,5)", "16")
E, F = (0, 0), (4.5, 0)
O = (28.5 / 9, math.sqrt(3.5**2 - (28.5 / 9)**2))
G = (2 * O[0] - E[0], 2 * O[1] - E[1]); H = (2 * O[0] - F[0], 2 * O[1] - F[1])
vrai("figure : FG = 3,5", proche(dist(F, G), 3.5))
vrai("figure : EG = 7 et FH = 4", proche(dist(E, G), 7) and proche(dist(F, H), 4))

ex(4)
calc("180 − 65", "115"); calc("65 + 115 + 65 + 115", "360")

ex(5)
calc("180 − 60", "120"); calc("2 × (5 + 3)", "16")
A, B, D = (0, 0), (5, 0), pol(3, 60)
C = (B[0] + D[0], B[1] + D[1])
vrai("figure : DC = 5 et BC = 3", proche(dist(D, C), 5) and proche(dist(B, C), 3))

ex(6)
calc("6 ÷ 2", "3"); calc("4 ÷ 2", "2")
E, G, F, H = pol(3, 180), pol(3, 0), pol(2, 50), pol(2, 230)
vrai("figure : EFGH parallélogramme", proche(vec(E, F)[0], vec(H, G)[0]) and proche(vec(E, F)[1], vec(H, G)[1]))
vrai("figure : angle GOF = 50", proche(angle(G, (0, 0), F), 50))

ex(7)
A, B, C = (0, 0), (4, 1), (5, 4)
D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
vrai("D = (1;3)", D == (1, 3))
vrai("trajet B→C (1;3)", vec(B, C) == (1, 3))
vrai("O milieu de [AC] et [BD]", milieu(A, C) == milieu(B, D) == (2.5, 2))

ex(8)
calc("65 + 115", "180")
vrai("diagonales 7 et 4 différentes (exercice 3)", 7 != 4)

ex(9)
vrai("2,5 ≠ 2,6", nb("2,5") != nb("2,6"))
sans_calcul(9, "application de la réciproque des diagonales")

ex(10)
vrai("MN = PQ et NP = QM", nb("5,2") == nb("5,2") and nb("3,1") == nb("3,1"))
vrai("ST ≠ UR", nb("3") != nb("3,5"))
calc("75 + 105 + 75 + 105", "360"); calc("75 + 105", "180")

ex(11)
vrai("figure : ABCD parallélogramme", est_pg((0, 0), (4, 0), (5.2, 2.5), (1.2, 2.5)))
vrai("EF ≠ GH", 4 != 6)

ex(12)
solution("x + 2x = 180", "60"); calc("2 × 60", "120")
solution("x + (x + 40) = 180", "70"); calc("70 + 40", "110"); calc("180 − 40", "140")

ex(13)
calc("6 × 3,5", "21"); calc("2 × (6 + 4)", "20"); calc("21 ÷ 4", "5,25")
D = (math.sqrt(16 - 3.5**2), 3.5)
vrai("figure : AD = 4", proche(dist((0, 0), D), 4))
t = (6 * D[0]) / 4  # projection de B sur (AD), abscisse le long de [AD)
vrai("L sur [AD]", 0 < t < 4)
vrai("BL = 5,25 (distance de B à (AD))", proche(abs(6 * D[1]) / 4, 5.25))
vrai("hauteur ≤ côté : 5,25 ≤ 6 et 3,5 ≤ 4", 5.25 <= 6 and 3.5 <= 4)

ex(14)
calc("45 × 28", "1260"); calc("1260 × 350", "441000"); calc("2 × (45 + 32)", "154"); calc("154 × 60", "9240")
vrai("hauteur 28 ≤ côté 32", 28 <= 32)

ex(15)
calc("70 − 30", "40"); calc("180 − 70", "110"); calc("30 + 110 + 40", "180")
d = 5 * math.tan(math.radians(30)) / (math.sin(math.radians(70)) - math.tan(math.radians(30)) * math.cos(math.radians(70)))
A, B, D = (0, 0), (5, 0), pol(d, 70)
C = (B[0] + D[0], B[1] + D[1])
vrai("figure : angle CAB = 30", proche(angle(B, A, C), 30))
vrai("figure : angle ACD = 30", proche(angle(A, C, D), 30))
vrai("figure : angle BCA = 40", proche(angle(B, C, A), 40))

ex(16)
calc("2 × (5 + 4)", "18")
A, C = (0, 0), (6, 0)
B = (3.75, -math.sqrt(25 - 3.75**2))
vrai("figure : AB = 5 et BC = 4", proche(dist(A, B), 5) and proche(dist(B, C), 4))
I = milieu(A, C); D = (2 * I[0] - B[0], 2 * I[1] - B[1])
vrai("figure : CD = 5 et AD = 4", proche(dist(C, D), 5) and proche(dist(A, D), 4))

ex(17)
calc("26 ÷ 2", "13"); calc("13 − 8", "5")
solution("2(x + 3 + x) = 30", "6"); calc("6 + 3", "9"); calc("2 × (9 + 6)", "30")

ex(18)
A, B, C = (0, 0), (4, 1), (1, 3)
D1 = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
D2 = (A[0] + B[0] - C[0], A[1] + B[1] - C[1])
D3 = (B[0] + C[0] - A[0], B[1] + C[1] - A[1])
vrai("D1 = (−3;2), D2 = (3;−2), D3 = (5;4)", (D1, D2, D3) == ((-3, 2), (3, -2), (5, 4)))
vrai("ABCD1 : milieux de [AC] et [BD1]", milieu(A, C) == milieu(B, D1))
vrai("ACBD2 : milieux de [AB] et [CD2]", milieu(A, B) == milieu(C, D2) == (2, 0.5))
vrai("ABD3C : milieux de [AD3] et [BC]", milieu(A, D3) == milieu(B, C))
vrai("trajets B→C (−3;2), A→B (4;1)", vec(B, C) == (-3, 2) and vec(A, B) == (4, 1))

ex(19)
vrai("figure : ABCD, ABEF et DCEF parallélogrammes",
     est_pg((0, 0), (5, 0), (6, 2.5), (1, 2.5)) and est_pg((0, 0), (5, 0), (6.5, -2.2), (1.5, -2.2))
     and est_pg((1, 2.5), (6, 2.5), (6.5, -2.2), (1.5, -2.2)))
egal("DC", 5, "5")

ex(20)
solution("3x + 10 = 5x − 30", "20"); calc("3 × 20 + 10", "70"); calc("5 × 20 − 30", "70"); calc("180 − 70", "110")

ex(21)
calc("6 − 2", "4")
A, B, D, C = (0, 0), (6, 0), (1.5, 3), (7.5, 3)
O = milieu(A, C); M = (2, 0); N = (2 * O[0] - M[0], 2 * O[1] - M[1])
vrai("N sur [CD]", N[1] == 3 and D[0] <= N[0] <= C[0])
vrai("CN = 2 et DN = 4", proche(dist(C, N), 2) and proche(dist(D, N), 4))

ex(22)
calc("8 × 5", "40"); calc("8 × 5 ÷ 2", "20"); calc("40 − 20", "20")

ex(23)
calc("180 − 64", "116"); calc("64 ÷ 2", "32"); calc("116 ÷ 2", "58"); calc("180 − 32 − 58", "90")
calc("180 ÷ 2", "90")
A, B = (0, 0), (6, 0)
D = pol(3.5, 64)
AM = 6 * math.cos(math.radians(32))
M = pol(AM, 32)
vrai("figure : M sur la bissectrice issue de B", proche(angle(A, B, M), 58, 1e-9))
vrai("figure : M à l'intérieur (y_M < hauteur)", M[1] < D[1])

if __name__ == "__main__":
    sys.exit(fin("ch14"))
