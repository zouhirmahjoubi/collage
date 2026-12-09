# -*- coding: utf-8 -*-
"""Vérification du chapitre 16 : deux droites parallèles et une sécante.

Chaque figure est refaite avec les coordonnées du TikZ : les angles marqués (sens direct
des « pic angle », comme TikZ les trace), les positions alternes-internes / correspondants
et toutes les mesures calculées sont contrôlés.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403


def pol(r, deg, O=(0.0, 0.0)):
    return (O[0] + r * math.cos(math.radians(deg)), O[1] + r * math.sin(math.radians(deg)))


def add(P, Q):
    return (P[0] + Q[0], P[1] + Q[1])


def angle(P, V, Q):
    """Mesure (0 à 180) de l'angle PVQ."""
    a = math.atan2(P[1] - V[1], P[0] - V[0])
    b = math.atan2(Q[1] - V[1], Q[0] - V[0])
    d = abs(math.degrees(a - b)) % 360
    return 360 - d if d > 180 else d


def ccw(P, V, Q):
    """Angle tracé par TikZ pour {angle=P--V--Q} : de [VP) à [VQ) dans le sens direct."""
    a = math.degrees(math.atan2(P[1] - V[1], P[0] - V[0]))
    b = math.degrees(math.atan2(Q[1] - V[1], Q[0] - V[0]))
    return (b - a) % 360


def proche(a, b, tol=1e-6):
    return abs(a - b) <= tol


def pic(desc, P, V, Q, mesure):
    vrai(f"pic {desc} = {mesure}° (tracé : {ccw(P, V, Q):.4f})", proche(ccw(P, V, Q), mesure))


def lieu(A, B, V, X, Y):
    """Position d'un angle de sommet V (A sur (d1), B sur (d2)), côté X sur la droite, Y sur la sécante.
    Renvoie (sommet, côté de la sécante, sens sur la sécante, interne ?)."""
    s = (A[0] - B[0], A[1] - B[1])                     # sécante orientée vers (d1)
    cote = math.copysign(1, s[0] * (X[1] - V[1]) - s[1] * (X[0] - V[0]))
    haut = math.copysign(1, s[0] * (Y[0] - V[0]) + s[1] * (Y[1] - V[1]))
    interne = (haut < 0) if V == A else (haut > 0)
    return (V, cote, haut, interne)


def alt_int(l1, l2):
    return l1[0] != l2[0] and l1[3] and l2[3] and l1[1] != l2[1]


def corresp(l1, l2):
    return l1[0] != l2[0] and l1[1] == l2[1] and l1[2] == l2[2]


def numeros(A, B, dir1, dir2, sec):
    """Angles numérotés 1 à 4 en A (droite de direction dir1), 5 à 8 en B (direction dir2)."""
    u = pol(1, sec)
    mu = pol(1, sec + 180)
    res = {}
    for k, (V, d) in enumerate([(A, dir1), (B, dir2)]):
        v, mv = pol(1, d), pol(1, d + 180)
        for j, (x, y) in enumerate([(v, u), (mv, u), (mv, mu), (v, mu)]):
            res[4 * k + j + 1] = (V, add(V, x), add(V, y))
    return res


def bissectrice(P, V, Q):
    a = math.atan2(P[1] - V[1], P[0] - V[0])
    b = math.atan2(Q[1] - V[1], Q[0] - V[0])
    x = math.cos(a) + math.cos(b)
    y = math.sin(a) + math.sin(b)
    return math.degrees(math.atan2(y, x)) % 360


def etiquettes(nums, A, B, angles_A, angles_B):
    """Les numéros sont placés sur la bissectrice de leur angle (à 1° près)."""
    for n, b in zip(range(1, 9), list(angles_A) + list(angles_B)):
        V, X, Y = nums[n]
        vrai(f"numéro {n} dans son angle", abs((bissectrice(X, V, Y) - b + 180) % 360 - 180) < 1)


def mesures(nums):
    return {n: angle(X, V, Y) for n, (V, X, Y) in nums.items()}


# ---------------------------------------------------------------- essentiel
A = (2 / math.tan(math.radians(60)), 2.0); B = (0.0, 0.0)
nE = numeros(A, B, 0, 0, 60)
etiquettes(nE, A, B, [30, 120, 210, 300], [30, 120, 210, 300])
L = {n: lieu(A, B, *nE[n]) for n in nE}
vrai("essentiel : 3-5 et 4-6 alternes-internes", alt_int(L[3], L[5]) and alt_int(L[4], L[6]))
vrai("essentiel : correspondants 1-5 2-6 3-7 4-8", all(corresp(L[i], L[i + 4]) for i in range(1, 5)))

# ---------------------------------------------------------------- niveau 1
ex(1)
B = (0.0, 0.0); A = pol(2.6, 62)
n1 = numeros(A, B, 12, 0, 62)
etiquettes(n1, A, B, [37, 127, 217, 307], [31, 121, 211, 301])
L = {n: lieu(A, B, *n1[n]) for n in n1}
paires_ai = [(i, j) for i in range(1, 5) for j in range(5, 9) if alt_int(L[i], L[j])]
paires_co = [(i, j) for i in range(1, 5) for j in range(5, 9) if corresp(L[i], L[j])]
vrai(f"alternes-internes = 3-5, 4-6 (calcul {paires_ai})", paires_ai == [(3, 5), (4, 6)])
vrai(f"correspondants = 1-5 2-6 3-7 4-8 (calcul {paires_co})", paires_co == [(1, 5), (2, 6), (3, 7), (4, 8)])
m = mesures(n1)
egal("angle 3", round(m[3], 9), "50"); egal("angle 5", round(m[5], 9), "62")

ex(2)
B = (0.0, 0.0); A = (2.2 / math.tan(math.radians(65)), 2.2)
E, F, G, H = add(A, (-2.4, 0)), add(A, (2.2, 0)), (-2.4, 0.0), (2.4, 0.0)
M, N = add(A, pol(1, 65)), pol(1, 245)
lp = lambda V, X, Y: lieu(A, B, V, X, Y)  # noqa: E731
EAB, ABH, MAF = lp(A, E, B), lp(B, H, A), lp(A, F, M)
FAB, ABG, EAM, GBN, HBN, GBA = lp(A, F, B), lp(B, G, A), lp(A, E, M), lp(B, G, N), lp(B, H, N), lp(B, G, A)
vrai("a) vrai", alt_int(EAB, ABH))
vrai("b) vrai", corresp(MAF, ABH))
vrai("c) vrai", alt_int(FAB, ABG))
vrai("d) faux", not corresp(EAM, GBN)); vrai("d) correspondant de EAM = GBA", corresp(EAM, GBA))
vrai("e) vrai", corresp(FAB, HBN))
vrai("f) faux", not alt_int(EAB, ABG)); vrai("f) alterne-interne de EAB = ABH", alt_int(EAB, ABH))

ex(3)
O, x, x2 = (0.0, 0.0), (2.6, 0.0), (-2.6, 0.0)
y, y2 = pol(2.2, 72), pol(2.2, 252)
pic("xOy", x, O, y, 72)
calc("180 − 72", "108")
egal("x'Oy'", round(angle(x2, O, y2), 9), "72"); egal("yOx'", round(angle(y, O, x2), 9), "108")
egal("y'Ox", round(angle(y2, O, x), 9), "108"); calc("72 + 108 + 72 + 108", "360")

ex(4)
B = (0.0, 0.0); A = (2.2 / math.tan(math.radians(55)), 2.2)
n4 = numeros(A, B, 0, 0, 55)
etiquettes(n4, A, B, [27.5, 117.5, 207.5, 297.5], [27.5, 117.5, 207.5, 297.5])
m = mesures(n4)
calc("180 − 55", "125")
attendu = {1: 55, 2: 125, 3: 55, 4: 125, 5: 55, 6: 125, 7: 55, 8: 125}
for k, v in attendu.items():
    vrai(f"angle {k} = {v}", proche(m[k], v))
L = {n: lieu(A, B, *n4[n]) for n in n4}
vrai("5,6,7,8 correspondants de 1,2,3,4", all(corresp(L[i], L[i + 4]) for i in range(1, 5)))
vrai("remarque : 3-5 et 4-6 alternes-internes", alt_int(L[3], L[5]) and alt_int(L[4], L[6]))

ex(5)
B = (0.0, 0.0); A = (2.2 / math.tan(math.radians(70)), 2.2)
E, F, G, H = add(A, (-2.4, 0)), add(A, (2.2, 0)), (-2.4, 0.0), (2.4, 0.0)
M, N = add(A, pol(1, 70)), pol(1, 250)
pic("EAM", M, A, E, 110)
calc("180 − 110", "70")
for nom, (P, V, Q), v in [("EAB", (E, A, B), 70), ("ABH", (A, B, H), 70), ("GBA", (G, B, A), 110),
                          ("HBN", (H, B, N), 110)]:
    vrai(f"{nom} = {v}", proche(angle(P, V, Q), v))
lp = lambda V, X, Y: lieu(A, B, V, X, Y)  # noqa: E731
vrai("ABH alterne-interne de EAB", alt_int(lp(A, E, B), lp(B, H, A)))
vrai("GBA correspondant de EAM", corresp(lp(A, E, M), lp(B, G, A)))

ex(6)
B1 = (0.0, 0.0); A1 = pol(2.4, 57); H1 = pol(1.6, 10); F1 = add(A1, pol(1.6, 10)); M1 = add(A1, pol(0.9, 57))
pic("a) en A", F1, A1, M1, 47); pic("a) en B", H1, B1, A1, 47)
vrai("a) correspondants", corresp(lieu(A1, B1, A1, F1, M1), lieu(A1, B1, B1, H1, A1)))
calc("57 − 10", "47")
B2 = (0.0, 0.0); A2 = pol(2.4, 60); H2 = (1.6, 0.0); E2 = add(A2, pol(1.6, 188))
pic("b) en A", E2, A2, B2, 52); pic("b) en B", H2, B2, A2, 60)
vrai("b) alternes-internes", alt_int(lieu(A2, B2, A2, E2, B2), lieu(A2, B2, B2, H2, A2)))
vrai("b) 52 ≠ 60", 52 != 60)

ex(7)
sans_calcul(7, "énoncés des propriétés de parallélisme et de perpendicularité")

ex(8)
B = (0.0, 0.0); A = pol(3, 55); H = (1.6, 0.0); F = add(A, (1.6, 0)); M = add(A, pol(0.9, 55))
pic("55 en B", H, B, A, 55); pic("55 en A", F, A, M, 55)
vrai("AB = 3", proche(math.dist(A, B), 3))
vrai("angles correspondants", corresp(lieu(A, B, A, F, M), lieu(A, B, B, H, A)))

# ---------------------------------------------------------------- niveau 2
ex(9)
A = (0.0, 3.0); B = (-3 / math.tan(math.radians(48)), 0.0); C = (3 / math.tan(math.radians(64)), 0.0)
E, F = (-3.6, 3.0), (3.2, 3.0)
pic("EAB", E, A, B, 48); pic("CAF", C, A, F, 64)
calc("180 − (48 + 64)", "68"); calc("180 − 48 − 64", "68")
vrai("ABC = 48", proche(angle(A, B, C), 48)); vrai("ACB = 64", proche(angle(A, C, B), 64))
vrai("BAC = 68", proche(angle(B, A, C), 68))

ex(10)
# a) alternes-internes égaux ; b) correspondants égaux ; c) 180 − 107 = 73 ; d) 81 ≠ 79 ; e) 180 − 98 = 82 ≠ 98
calc("180 − 107", "73"); calc("180 − 98", "82")
vrai("a) parallèles", 74 == 74); vrai("c) parallèles", 180 - 107 == 73); vrai("d) non", 81 != 79)
vrai("e) non", 180 - 98 != 98)
# positions sur la figure à main levée (même disposition que l'exercice 2)
B = (0.0, 0.0); A = (2.2 / math.tan(math.radians(65)), 2.2)
E, F, G, H = add(A, pol(2.4, 183)), add(A, pol(2.2, 3)), (-2.4, 0.0), (2.4, 0.0)
M, N = add(A, pol(1, 65)), pol(1, 245)
lp = lambda V, X, Y: lieu(A, B, V, X, Y)  # noqa: E731
vrai("a) EAB, ABH alternes-internes", alt_int(lp(A, E, B), lp(B, H, A)))
vrai("b) MAF, ABH correspondants", corresp(lp(A, F, M), lp(B, H, A)))
vrai("e) FAB, ABH ni l'un ni l'autre",
     not alt_int(lp(A, F, B), lp(B, H, A)) and not corresp(lp(A, F, B), lp(B, H, A)))

ex(11)
A, B = (0.0, 0.0), (6.0, 0.0)
D = pol(3, 70); C = (6 + 3 * math.sin(math.radians(70)) / math.tan(math.radians(65)), D[1])
E, F = add(D, (-1.6, 0)), add(C, (1.6, 0))
pic("DAB", B, A, D, 70); pic("ABC", C, B, A, 115); pic("ADE", E, D, A, 70); pic("BCF", B, C, F, 115)
calc("180 − 70", "110"); calc("180 − 115", "65"); calc("70 + 115 + 65 + 110", "360")
vrai("ADC = 110", proche(angle(A, D, C), 110)); vrai("BCD = 65", proche(angle(B, C, D), 65))

ex(12)
A, B = (0.0, 0.0), (5.0, 0.0); D = pol(3, 58); C = add(B, D); E = (6.8, 0.0)
pic("DAB", B, A, D, 58)
calc("180 − 58", "122"); calc("360 − (58 + 122 + 58)", "122")
vrai("CBE = 58", proche(angle(C, B, E), 58)); vrai("ABC = 122", proche(angle(A, B, C), 122))
vrai("BCD = 58", proche(angle(B, C, D), 58)); vrai("CDA = 122", proche(angle(C, D, A), 122))

ex(13)
sans_calcul(13, "démonstration de perpendicularité, sans nombre")

ex(14)
D = (0.0, 0.0); A = (1.6 / math.tan(math.radians(38)), 1.6); C = (3.5, 0.0); B = (3.5 + A[0], 1.6)
pic("ADC", C, D, A, 38)
vrai("(AD) ∥ (BC)", proche((A[0] - D[0]) * (B[1] - C[1]) - (A[1] - D[1]) * (B[0] - C[0]), 0))
calc("180 − 38", "142")
vrai("DAB = 142", proche(angle(D, A, B), 142)); vrai("ABC = 38", proche(angle(A, B, C), 38))
vrai("BCD = 142", proche(angle(B, C, D), 142))
K, Lp = add(A, (-1, 0)), add(C, (1, 0))
vrai("KAD = 38", proche(angle(K, A, D), 38)); vrai("BCL = 38", proche(angle(B, C, Lp), 38))

ex(15)
solution("x + 2x = 180", "60"); calc("2 × 60", "120")
B = (0.0, 0.0); A = (2.2 / math.tan(math.radians(60)), 2.2)
n15 = numeros(A, B, 0, 0, 60)
etiquettes(n15, A, B, [30, 120, 210, 300], [30, 120, 210, 300])
m = mesures(n15)
vrai("1,3,5,7 = 60", all(proche(m[k], 60) for k in (1, 3, 5, 7)))
vrai("2,4,6,8 = 120", all(proche(m[k], 120) for k in (2, 4, 6, 8)))
vrai("angle 2 = double de l'angle 1", proche(m[2], 2 * m[1]))

ex(16)
B = (0.0, 0.0); A = (2.2 / math.tan(math.radians(55)), 2.2)
n16 = numeros(A, B, 0, 0, 55)
L = {n: lieu(A, B, *n16[n]) for n in n16}
vrai("2 et 8 ni correspondants ni alternes-internes", not corresp(L[2], L[8]) and not alt_int(L[2], L[8]))
vrai("2 et 6 correspondants", corresp(L[2], L[6]))
m = mesures(n16)
vrai("6 et 8 opposés par le sommet (égaux)", proche(m[6], m[8]) and proche(m[2], 125))

ex(17)
B, C = (0.0, 0.0), (6.0, 0.0)
AB = 6 * math.sin(math.radians(75)) / math.sin(math.radians(65))
A = pol(AB, 40)
P, Q = add(A, (-3.2, 0)), add(A, (2.6, 0))
pic("ABC", C, B, A, 40); pic("ACB", A, C, B, 75); pic("PAB", P, A, B, 40); pic("QAC", C, A, Q, 75)
calc("180 − 40 − 75", "65"); vrai("BAC = 65", proche(angle(B, A, C), 65))

# ---------------------------------------------------------------- niveau 3
ex(18)
calc("180 − 55 − 65", "60")
B, C, A = (0.0, 0.0), (5.0, 0.0), (1.8, 2.6)
P, Q = add(A, (-2.2, 0)), add(A, (2.4, 0))
vrai("PAB = ABC sur la figure", proche(angle(P, A, B), angle(A, B, C)))
vrai("QAC = ACB sur la figure", proche(angle(Q, A, C), angle(A, C, B)))
vrai("somme = 180 sur la figure", proche(angle(A, B, C) + angle(B, A, C) + angle(A, C, B), 180))

ex(19)
A, E, F = (0.0, 3.0), (4.0, 3.0), (4.0, 0.0)
M = (2.5, 3 - 2.5 * math.tan(math.radians(40)))
B = (2.5 - M[1] / math.tan(math.radians(35)), 0.0)
P = add(M, (-2.6, 0))
vrai("M entre les droites", 0 < M[1] < 3)
pic("MAE", M, A, E, 40); pic("FBM", F, B, M, 35); pic("AMB", A, M, B, 75)
pic("AMP", A, M, P, 40); pic("PMB", P, M, B, 35)
calc("40 + 35", "75")

ex(20)
B, C = (0.0, 0.0), (6.0, 0.0)
AB = 6 * math.sin(math.radians(70)) / math.sin(math.radians(46))
A = pol(AB, 64)
D = (0.55 * A[0], 0.55 * A[1]); E = (0.55 * A[0] + 2.7, 0.55 * A[1])
vrai("D sur [AB], E sur [AC]", proche(math.dist(A, D) + math.dist(D, B), AB)
     and proche(math.dist(A, E) + math.dist(E, C), math.dist(A, C)))
pic("BAC", B, A, C, 46); pic("ABC", C, B, A, 64); pic("AED", A, E, D, 70)
calc("180 − (46 + 64)", "70"); calc("46 + 64 + 70", "180")
vrai("ADE = 64", proche(angle(A, D, E), 64))

ex(21)
B, H = (0.0, 0.0), (5.0, 0.0)
A = (2.5 / math.tan(math.radians(64)), 2.5); C = (2.5 / math.tan(math.radians(32)), 2.5)
pic("ABH", H, B, A, 64)
calc("64 ÷ 2", "32")
vrai("C sur la bissectrice", proche(angle(H, B, C), 32) and proche(angle(C, B, A), 32))
vrai("ACB = 32", proche(angle(A, C, B), 32))
vrai("AB = AC", proche(math.dist(A, B), math.dist(A, C)))
vrai("étiquette 64° hors de l'arc (2,05×0,8 cm > 12 mm)", 2.05 * 0.8 > 1.2 + 0.2)

ex(22)
B, H = (0.0, 0.0), (2.6, 0.0); A = pol(2.5, 62)
I = (A[0] - A[1] / math.tan(math.radians(12)), 0.0)
vrai("I sur (d1) (direction 12°)", proche(math.degrees(math.atan2(A[1] - I[1], A[0] - I[0])), 12))
pic("IAB", I, A, B, 50); pic("ABH", H, B, A, 62)
calc("180 − 62", "118"); calc("180 − (50 + 118)", "12"); calc("62 − 50", "12")
vrai("AIB = 12 sur la figure", proche(angle(A, I, B), 12))
calc("180 − (61 + 118)", "1")

ex(23)
solution("2x + 16 = 3x - 9", "25")
calc("2 × 25 + 16", "66"); calc("3 × 25 − 9", "66"); calc("180 − 66", "114")
B = (0.0, 0.0); A = (2.2 / math.tan(math.radians(60)), 2.2)
n23 = numeros(A, B, 0, 0, 60)
L = {n: lieu(A, B, *n23[n]) for n in n23}
vrai("3 et 5 alternes-internes", alt_int(L[3], L[5]))

if __name__ == "__main__":
    sys.exit(fin("ch16"))
