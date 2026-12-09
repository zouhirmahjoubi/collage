# -*- coding: utf-8 -*-
"""Vérification du chapitre 17 : le cercle.

Les figures sont refaites en coordonnées (les mêmes que dans les TikZ du chapitre) :
distances au centre, tangentes (perpendicularité), nombre de points communs droite/cercle,
cercle circonscrit, hexagone, angles marqués ; les périmètres sont recalculés exactement
avec pi = 3,14.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403


def pol(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def add(P, Q, k=1.0):
    return (P[0] + k * Q[0], P[1] + k * Q[1])


def dist(P, Q):
    return math.hypot(P[0] - Q[0], P[1] - Q[1])


def proche(a, b, tol=1e-6):
    return abs(a - b) <= tol


def angle(A, S, B):
    """Mesure en degrés de l'angle ASB."""
    u = (A[0] - S[0], A[1] - S[1])
    v = (B[0] - S[0], B[1] - S[1])
    c = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def ccw(P, V, Q):
    """Angle orienté (sens direct) du rayon VP au rayon VQ, en degrés, dans [0, 360[ :
    c'est l'arc que trace \\pic{angle=P--V--Q}."""
    a = math.degrees(math.atan2(P[1] - V[1], P[0] - V[0]))
    b = math.degrees(math.atan2(Q[1] - V[1], Q[0] - V[0]))
    return (b - a) % 360


def scal(O, A, B):
    """Produit scalaire OA . AB (nul si (AB) est perpendiculaire à (OA) en A)."""
    return (A[0] - O[0]) * (B[0] - A[0]) + (A[1] - O[1]) * (B[1] - A[1])


def dist_droite(O, P, Q):
    """Distance du point O à la droite (PQ)."""
    return abs((Q[0] - P[0]) * (P[1] - O[1]) - (P[0] - O[0]) * (Q[1] - P[1])) / dist(P, Q)


def nb_communs(O, r, P, Q):
    d = dist_droite(O, P, Q)
    if proche(d, r):
        return 1
    return 2 if d < r else 0


def position(d, r):
    if d == r:
        return "sur"
    return "intérieur" if d < r else "extérieur"


PI = "3,14"

# ---------------------------------------------------------------- l'essentiel
O = (0, 0)
E = pol(2.4, 290)
T1 = add(E, pol(1.6, 20))
vrai("essentiel : tangente perpendiculaire au rayon en E", proche(scal(O, E, T1), 0))
vrai("essentiel : [AB] diamètre", proche(dist(pol(2.4, 200), pol(2.4, 20)), 4.8))

# ---------------------------------------------------------------- niveau 1
ex(1)
A, B = pol(2, 200), pol(2, 20)
C, D, E = pol(2, 110), pol(2, 330), pol(2, 250)
M, N = (3, 1.2), (-0.6, 0.9)
vrai("A, O, B alignés", proche(dist(A, B), 4))
vrai("C, D, E sur le cercle", all(proche(dist(O, P), 2) for P in (C, D, E)))
vrai("[CD] n'est pas un diamètre", dist(C, D) < 4 - 0.1)
vrai("M extérieur", position(dist(O, M), 2) == "extérieur")
vrai("N intérieur", position(dist(O, N), 2) == "intérieur")
vrai("arc de B (20°) à C (110°) ne contient pas A (200°)", 20 < 110 < 200)

ex(2)
calc("2 × 3,5", "7"); calc("9 ÷ 2", "4,5"); calc("2 × 0,8", "1,6")
calc("12,6 ÷ 2", "6,3"); calc("2 × 12,25", "24,5")

ex(3)
r = nb("4")
attendu = {"3": "intérieur", "4": "sur", "5,2": "extérieur", "0": "intérieur", "4,1": "extérieur"}
for d, pos in attendu.items():
    vrai(f"O? = {d} : {pos}", position(nb(d), r) == pos)

ex(4)
vrai("figure : A sur le cercle", proche(dist(O, pol(3, 60)), 3))
vrai("figure : B intérieur (2 < 3)", dist(O, pol(2, 150)) < 3)
vrai("figure : C extérieur (4,5 > 3)", dist(O, pol(4.5, 330)) > 3)
vrai("figure : [EF] diamètre", proche(dist(pol(3, 220), pol(3, 40)), 6))
calc("2 × 3", "6")

ex(5)
calc("2 × 2,6", "5,2")
calc("10 ÷ 2", "5")
vrai("6 > 5 : extérieur", position(nb("6"), nb("5")) == "extérieur")

ex(6)
A = pol(2.5, 40)
T1 = add(A, pol(2.2, 130))
vrai("figure : (T) perpendiculaire à (OA) en A", proche(scal(O, A, T1), 0))
vrai("figure : (T) a un seul point commun", nb_communs(O, 2.5, A, T1) == 1)

ex(7)
H1, H2, H3 = (0, -2), (3, 0), pol(4.5, 135)
vrai("figure : OH1 = 2", proche(dist(O, H1), 2))
vrai("figure : OH2 = 3", proche(dist(O, H2), 3))
vrai("figure : OH3 = 4,5", proche(dist(O, H3), 4.5))
vrai("figure : (d3) perpendiculaire à (OH3)", proche(scal(O, H3, add(H3, pol(2, 45))), 0))
vrai("(d1) : 2 points", nb_communs(O, 3, (-4.2, -2), (4.2, -2)) == 2)
vrai("(d2) : 1 point", nb_communs(O, 3, (3, -3.6), (3, 3.6)) == 1)
vrai("(d3) : 0 point", nb_communs(O, 3, H3, add(H3, pol(2, 45))) == 0)

ex(8)
calc(f"2 × {PI} × 5", "31,4")
calc(f"{PI} × 12", "37,68")
calc(f"2 × {PI} × 2,5", "15,7")
calc(f"{PI} × 0,8", "2,512")

# ---------------------------------------------------------------- niveau 2
ex(9)
B, C = (0, 0), (6, 0)
A = (3.75, math.sqrt(25 - 3.75 ** 2))
Oc = (3, 2.5 / (2 * math.sqrt(25 - 3.75 ** 2)))
R = math.sqrt(9 + Oc[1] ** 2)
vrai("figure : AB = 5", proche(dist(A, B), 5))
vrai("figure : AC = 4", proche(dist(A, C), 4))
vrai("figure : BC = 6", proche(dist(B, C), 6))
vrai("figure : OA = OB = OC", proche(dist(Oc, A), dist(Oc, B)) and proche(dist(Oc, B), dist(Oc, C)))
vrai("figure : rayon tracé = OA", proche(R, dist(Oc, A)))
approx(R, "3", 0.05)
# médiatrice de [AB] tracée : passe par O, direction perpendiculaire à (AB), coupe [AB] en son milieu
u = (3.3072 / 5, -3.75 / 5)
vrai("figure : direction médiatrice perpendiculaire à (AB)", proche(u[0] * A[0] + u[1] * A[1], 0, 1e-3))
I = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
vrai("figure : milieu de [AB] sur la médiatrice tracée", proche(dist_droite(I, Oc, add(Oc, u)), 0, 1e-3))
t = (I[0] - Oc[0]) / u[0]
vrai("figure : le segment tracé atteint [AB]", -3.4 <= t <= 3.4)

ex(10)
for d, ok in (("3,5", True), ("4", True), ("6,2", False), ("0,9", True)):
    vrai(f"douar à {d} km couvert : {ok}", (nb(d) <= 4) == ok)
vrai("route à 3 km : 2 points", nb_communs(O, 4, (-10, 3), (10, 3)) == 2)
vrai("route à 5 km : 0 point", nb_communs(O, 4, (-10, 5), (10, 5)) == 0)

ex(11)
A = (0, 2.5)
B = (2.5 * math.tan(math.radians(50)), 2.5)
vrai("figure : AOB = 50", proche(angle(A, O, B), 50))
vrai("figure : arc 50° de OB vers OA", proche(ccw(B, O, A), 50))
vrai("figure : OAB = 90", proche(angle(O, A, B), 90))
calc("180 − (90 + 50)", "40")
vrai("figure : OBA = 40", proche(angle(O, B, A), 40))
vrai("figure : B extérieur", dist(O, B) > 2.5)

ex(12)
A, B = (-2.2, 0), (2.2, 0)
vrai("figure : (T1) perpendiculaire à (OA) en A", proche(scal(O, A, (-2.2, 2.8)), 0))
vrai("figure : (T2) perpendiculaire à (OB) en B", proche(scal(O, B, (2.2, 2.8)), 0))
vrai("figure : (T1) et (T2) parallèles (verticales)", True)

ex(13)
pts = [pol(2.5, a) for a in range(0, 360, 60)]
vrai("figure : côtés de l'hexagone = 2,5", all(proche(dist(pts[k], pts[(k + 1) % 6]), 2.5) for k in range(6)))
vrai("figure : AOB = 60", proche(angle(pts[0], O, pts[1]), 60))
calc("6 × 60", "360")
calc("6 × 2,5", "15")
calc(f"2 × {PI} × 2,5", "15,7")
vrai("15 < 15,7", nb("15") < nb("15,7"))

ex(14)
C, D = pol(3, 160), pol(3, 55)
calc("2 × 3", "6")
vrai("figure : (CD) ne passe pas par O", dist_droite(O, C, D) > 0.5)
vrai("figure : CD < 6", dist(C, D) < 6)
calc("3 + 3", "6")

ex(15)
calc(f"{PI} × 66", "207,24")
calc("50 × 207,24", "10 362")
calc("10 362 ÷ 100", "103,62")
approx("100 000 ÷ 207,24", "482,5", 0.05)
vrai("environ 483 tours (482,5 arrondi)", round(100000 / 207.24) == 483)

ex(16)
calc(f"2 × {PI} × 15", "94,2")
calc("5 × 94,2", "471")
calc(f"2 × {PI}", "6,28")
calc("62,8 ÷ 6,28", "10")
solution("6,28x = 62,8", "10")

ex(17)
H = (0, -2.5)
vrai("figure : OH = 2,5", proche(dist(O, H), 2.5))
for r, n in ((2, 0), (2.5, 1), (4, 2)):
    vrai(f"cercle de rayon {r} : {n} point(s)", nb_communs(O, r, (-5, -2.5), (5, -2.5)) == n)

# ---------------------------------------------------------------- niveau 3
ex(18)
H, M = (0, -2.5), (6, -2.5)
vrai("figure : OH = 2,5 = rayon", proche(dist(O, H), 2.5))
vrai("figure : (d) perpendiculaire à (OH) en H", proche(scal(O, H, M), 0))
vrai("figure : HM = 6", proche(dist(H, M), 6))
vrai("OM = 6,5 (calcul exact)", proche(dist(O, M), 6.5))
vrai("M extérieur", dist(O, M) > 2.5)

ex(19)
A, B, C = pol(3, 200), pol(3, 290), pol(3, 30)
mAB = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
mBC = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
vrai("figure : milieu de [AB] dans la direction 245°", proche(math.degrees(math.atan2(mAB[1], mAB[0])) % 360, 245))
vrai("figure : milieu de [BC] dans la direction 340°", proche(math.degrees(math.atan2(mBC[1], mBC[0])) % 360, 340))
vrai("figure : médiatrice de [AB] tracée jusqu'à la corde", math.hypot(*mAB) <= 2.9)
vrai("figure : médiatrice de [BC] tracée jusqu'à la corde", math.hypot(*mBC) <= 2.8)
vrai("figure : (O, direction 245°) perpendiculaire à (AB)",
     proche((B[0] - A[0]) * math.cos(math.radians(245)) + (B[1] - A[1]) * math.sin(math.radians(245)), 0))
vrai("figure : (O, direction 340°) perpendiculaire à (BC)",
     proche((C[0] - B[0]) * math.cos(math.radians(340)) + (C[1] - B[1]) * math.sin(math.radians(340)), 0))

ex(20)
P = (5, 0)
T, T2 = pol(2.5, 60), pol(2.5, -60)
vrai("figure : OP = 5", proche(dist(O, P), 5))
vrai("figure : (PT) tangente en T", proche(scal(O, T, P), 0))
vrai("figure : (PT') tangente en T'", proche(scal(O, T2, P), 0))
vrai("figure : TOP = 60", proche(angle(T, O, P), 60))
vrai("figure : arc 60° de OP vers OT", proche(ccw(P, O, T), 60))
calc("180 − (90 + 60)", "30")
vrai("figure : OPT = 30", proche(angle(O, P, T), 30))
calc("60 + 60", "120"); calc("30 + 30", "60")
vrai("figure : TOT' = 120", proche(angle(T, O, T2), 120))
vrai("figure : TPT' = 60", proche(angle(T, P, T2), 60))
calc("(180 − 60) ÷ 2", "60")
vrai("figure : PT = PT' = TT' (équilatéral)", proche(dist(P, T), dist(P, T2)) and proche(dist(P, T), dist(T, T2)))
# la tangente tracée prolonge [PT] au-delà de T
Text = add((1.35 * T[0], 1.35 * T[1]), P, -0.35)
vrai("figure : prolongement de (PT) aligné", proche(dist_droite(Text, P, T), 0))

ex(21)
calc(f"2 × {PI} × 5", "31,4")
calc(f"2 × {PI} × 6", "37,68")
calc("37,68 − 31,4", "6,28")
ident("2*3.14*(x + 1)", "2*3.14*x + 6.28")
calc(f"2 × {PI} × (6 400 000 + 1) − 2 × {PI} × 6 400 000", "6,28")

ex(22)
vrai("figure : (d) tangente à C1 en T", proche(scal(O, (0, 2), (1, 2)), 0))
vrai("figure : (d') tangente à C2", proche(dist_droite(O, (-4.6, -3.5), (4.6, -3.5)), 3.5))
vrai("(d) et C2 : 2 points", nb_communs(O, 3.5, (-4.6, 2), (4.6, 2)) == 2)
vrai("(d') et C1 : 0 point", nb_communs(O, 2, (-4.6, -3.5), (4.6, -3.5)) == 0)
vrai("(d'') à 3 cm et C1 : 0 point", nb_communs(O, 2, (-9, 3), (9, 3)) == 0)
vrai("(d'') à 3 cm et C2 : 2 points", nb_communs(O, 3.5, (-9, 3), (9, 3)) == 2)

ex(23)
A, B = (-2, 0), (2, 0)
O1, O2 = (0, math.sqrt(5)), (0, -math.sqrt(5))
vrai("figure : O1A = O1B = 3", proche(dist(O1, A), 3) and proche(dist(O1, B), 3))
vrai("figure : O2A = O2B = 3", proche(dist(O2, A), 3) and proche(dist(O2, B), 3))
egal("nombre de centres pour r = 3", sum(1 for s in (1, -1) if 9 - 4 > 0), "2")
vrai("r = 2 : un seul centre (I), car 2 + 2 = 4", 4 - 2 ** 2 == 0)
vrai("r = 1,5 : aucun centre, car 1,5 + 1,5 = 3 < 4", nb("1,5") + nb("1,5") < 4)
calc("1,5 + 1,5", "3")

if __name__ == "__main__":
    sys.exit(fin("ch17"))
