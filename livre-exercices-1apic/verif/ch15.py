# -*- coding: utf-8 -*-
"""Vérification du chapitre 15 : quadrilatères particuliers.

Les figures sont refaites en coordonnées (les mêmes que dans les TikZ du chapitre) :
nature des quadrilatères, angles, longueurs, aires et symétries sont recalculés.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403

EPS = 1e-9


def d2(P, Q):
    return (P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2


def dist(P, Q):
    return math.sqrt(d2(P, Q))


def milieu(P, Q):
    return ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)


def angle(A, S, B):
    """Mesure en degrés de l'angle ASB."""
    u = (A[0] - S[0], A[1] - S[1])
    v = (B[0] - S[0], B[1] - S[1])
    c = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def proche(a, b, tol=1e-6):
    return abs(a - b) <= tol


def nature(A, B, C, D):
    """Nature du quadrilatère ABCD (sommets dans l'ordre)."""
    para = proche(milieu(A, C)[0], milieu(B, D)[0]) and proche(milieu(A, C)[1], milieu(B, D)[1])
    if not para:
        return "quelconque"
    rect = proche(d2(A, C), d2(B, D))
    los = proche(d2(A, B), d2(B, C))
    if rect and los:
        return "carré"
    if rect:
        return "rectangle"
    if los:
        return "losange"
    return "parallélogramme"


def sym_point(P, O):
    return (2 * O[0] - P[0], 2 * O[1] - P[1])


def sym_droite(P, U, V):
    """Symétrique de P par rapport à la droite (UV)."""
    dx, dy = V[0] - U[0], V[1] - U[1]
    t = ((P[0] - U[0]) * dx + (P[1] - U[1]) * dy) / (dx * dx + dy * dy)
    H = (U[0] + t * dx, U[1] + t * dy)
    return (2 * H[0] - P[0], 2 * H[1] - P[1])


def meme(P, Q):
    return proche(P[0], Q[0]) and proche(P[1], Q[1])


def nb_axes(poly):
    """Nombre d'axes de symétrie d'un polygone (candidats : droites par deux sommets, médiatrices)."""
    cands = []
    n = len(poly)
    for i in range(n):
        for j in range(i + 1, n):
            P, Q = poly[i], poly[j]
            cands.append((P, Q))
            M = milieu(P, Q)
            cands.append((M, (M[0] - (Q[1] - P[1]), M[1] + (Q[0] - P[0]))))
    axes = []
    for U, V in cands:
        images = [sym_droite(P, U, V) for P in poly]
        if all(any(meme(I, P) for P in poly) for I in images):
            # droite déjà comptée ?
            nouveau = True
            for U2, V2 in axes:
                if meme(sym_droite(U, U2, V2), U) and meme(sym_droite(V, U2, V2), V):
                    nouveau = False
            if nouveau:
                axes.append((U, V))
    return len(axes)


def aire_poly(pts):
    s = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def pol(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


# ---------------------------------------------------------------- niveau 1
ex(1)
figs = {
    1: ([(0, 7), (5, 7), (5, 9), (0, 9)], "rectangle"),
    2: ([(7, 8), (9, 7), (10, 9), (8, 10)], "carré"),
    3: ([(12, 8), (14, 7), (16, 8), (14, 9)], "losange"),
    4: ([(0, 1), (4, 1), (5, 3), (1, 3)], "parallélogramme"),
    5: ([(7, 2), (9, 1), (11, 5), (9, 6)], "rectangle"),
    6: ([(13, 3), (15, 2), (17, 3), (15, 6)], "quelconque"),
}
for k, (pts, attendu) in figs.items():
    vrai(f"figure {k} : {attendu} (calcul : {nature(*pts)})", nature(*pts) == attendu)
# figure 6 : diagonales perpendiculaires, pas le même milieu
A, B, C, D = figs[6][0]
vrai("fig 6 diagonales perpendiculaires", (C[0] - A[0]) * (D[0] - B[0]) + (C[1] - A[1]) * (D[1] - B[1]) == 0)
vrai("fig 3 diagonales 4 et 2 carreaux", dist((12, 8), (16, 8)) == 4 and dist((14, 7), (14, 9)) == 2)

ex(2)
vrai("données cohérentes 7,2² + 5,4² = 9²", nb("7,2^2 + 5,4^2") == 81)
calc("9 ÷ 2", "4,5")
calc("2 × (7,2 + 5,4)", "25,2"); calc("7,2 × 5,4", "38,88")
A, B, C, D = (0, 0), (7.2, 0), (7.2, 5.4), (0, 5.4)
vrai("figure : AC = 9", proche(dist(A, C), 9)); vrai("figure : BD = 9", proche(dist(B, D), 9))

ex(3)
vrai("données cohérentes 4² + 3² = 5²", 4 ** 2 + 3 ** 2 == 5 ** 2)
calc("8 ÷ 2", "4"); calc("6 ÷ 2", "3"); calc("4 × 5", "20"); calc("8 × 6 / 2", "24")
E, F, G, H, I = (-4, 0), (0, -3), (4, 0), (0, 3), (0, 0)
vrai("figure : losange", nature(E, F, G, H) == "losange" and proche(dist(E, F), 5))
vrai("figure : EIF = 90", proche(angle(E, I, F), 90))

ex(4)
modeles = {"parallélogramme": [(0, 0), (5, 0), (6.5, 2), (1.5, 2)],
           "rectangle": [(0, 0), (5, 0), (5, 2), (0, 2)],
           "losange": [(-3, 0), (0, -1.5), (3, 0), (0, 1.5)],
           "carré": [(0, 0), (3, 0), (3, 3), (0, 3)]}
tableau = {"milieu": "oui oui oui oui", "longueur": "non oui non oui",
           "perp": "non non oui oui", "cotes": "non non oui oui", "droits": "non oui non oui"}


def props(p):
    A, B, C, D = p
    return {"milieu": meme(milieu(A, C), milieu(B, D)),
            "longueur": proche(d2(A, C), d2(B, D)),
            "perp": proche((C[0] - A[0]) * (D[0] - B[0]) + (C[1] - A[1]) * (D[1] - B[1]), 0),
            "cotes": proche(d2(A, B), d2(B, C)) and proche(d2(B, C), d2(C, D)) and proche(d2(C, D), d2(D, A)),
            "droits": all(proche(angle(p[i - 1], p[i], p[(i + 1) % 4]), 90) for i in range(4))}


for j, (nom, p) in enumerate(modeles.items()):
    pr = props(p)
    for cle, ligne in tableau.items():
        vrai(f"tableau {cle} / {nom}", (ligne.split()[j] == "oui") == pr[cle])

ex(5)
vrai("rectangle : 2 axes", nb_axes([(0, 0), (4, 0), (4, 2.4), (0, 2.4)]) == 2)
vrai("losange : 2 axes", nb_axes([(-2, 0), (0, -1.2), (2, 0), (0, 1.2)]) == 2)
vrai("carré : 4 axes", nb_axes([(0, 0), (2.4, 0), (2.4, 2.4), (0, 2.4)]) == 4)

ex(6)
approx(math.sqrt(6 ** 2 + 4 ** 2), "7,2", 0.05)
calc("2 × (6 + 4)", "20"); calc("6 × 4", "24")

ex(7)
calc("7 ÷ 2", "3,5"); calc("4 ÷ 2", "2"); calc("7 × 4 / 2", "14")
approx(math.hypot(3.5, 2), "4", 0.05)
vrai("figure : losange", nature((-3.5, 0), (0, -2), (3.5, 0), (0, 2)) == "losange")

ex(8)
calc("4 × 4,5", "18"); calc("4,5 × 4,5", "20,25")
approx(4.5 * math.sqrt(2), "6,4", 0.05)
vrai("figure : carré", nature((0, 0), (4.5, 0), (4.5, 4.5), (0, 4.5)) == "carré")

# ---------------------------------------------------------------- niveau 2
ex(10)
t = math.tan(math.radians(32))
A, B, C, D, O = (0, 0), (6, 0), (6, 6 * t), (0, 6 * t), (3, 3 * t)
vrai("figure : OAB = 32", proche(angle(B, A, C), 32))
calc("180 − (32 + 32)", "116"); calc("90 − 32", "58"); calc("180 − 116", "64")
vrai("figure : OBA = 32", proche(angle(O, B, A), 32))
vrai("figure : AOB = 116", proche(angle(A, O, B), 116))
vrai("figure : CAD = 58", proche(angle(C, A, D), 58))
vrai("figure : BOC = 64", proche(angle(B, O, C), 64))

ex(11)
h = 3 * math.tan(math.radians(35))
O, B, D, A, C = (0, 0), (-3, 0), (3, 0), (0, h), (0, -h)
vrai("figure : losange", nature(A, B, C, D) == "losange")
vrai("figure : ABC = 70", proche(angle(A, B, C), 70))
calc("70 ÷ 2", "35"); calc("180 − (90 + 35)", "55"); calc("2 × 55", "110")
vrai("figure : AOB = 90", proche(angle(A, O, B), 90))
vrai("figure : ABO = 35", proche(angle(A, B, O), 35))
vrai("figure : BAO = 55", proche(angle(B, A, O), 55))
vrai("figure : BAD = 110", proche(angle(B, A, D), 110))
vrai("figure : ADC = 70", proche(angle(A, D, C), 70))
calc("70 + 110 + 70 + 110", "360")

ex(12)
sans_calcul(12, "reconnaissance de la nature par les propriétés, sans nombre à calculer")

ex(13)
O, A, C, B, D = (0, 0), (-3, 0), (3, 0), pol(3, 130), pol(3, -50)
vrai("figure : AOB = 50", proche(angle(A, O, B), 50))
vrai("figure : rectangle", nature(A, B, C, D) == "rectangle")
calc("3 + 3", "6"); calc("(180 − 50) ÷ 2", "65")
vrai("figure : OAB = 65", proche(angle(O, A, B), 65))
approx(dist(A, B), "2,5", 0.05); approx(dist(B, C), "5,4", 0.05)

ex(9)
calc("5 × 5 / 2", "12,5"); calc("5 ÷ 2", "2,5")
approx(5 / math.sqrt(2), "3,5", 0.05); calc("3,5 × 3,5", "12,25")
vrai("côté un peu plus de 3,5", 3.5 < 5 / math.sqrt(2) < 3.6)
vrai("figure : carré", nature((-2.5, 0), (0, -2.5), (2.5, 0), (0, 2.5)) == "carré")

ex(14)
A, B, D = (0, 0), (4, 0), pol(4, 50)
C = (B[0] + D[0], B[1] + D[1])
vrai("figure : losange", nature(A, B, C, D) == "losange")
vrai("figure : arcs passent par C", proche(dist(B, C), 4) and proche(dist(D, C), 4))
calc("(180 − 50) ÷ 2", "65"); calc("2 × 65", "130")
vrai("figure : ABD = 65", proche(angle(A, B, D), 65))
vrai("figure : ABC = 130", proche(angle(A, B, C), 130))
vrai("figure : BCD = 50", proche(angle(B, C, D), 50))

ex(15)
calc("2 × (24 + 15)", "78"); calc("24 × 15", "360"); calc("78 × 45", "3 510")
calc("78 ÷ 4", "19,5"); calc("19,5 × 19,5", "380,25"); calc("380,25 − 360", "20,25")

ex(16)
vrai("données cohérentes 12² + 9² = 15²", 12 ** 2 + 9 ** 2 == 15 ** 2)
calc("4 × 15", "60"); calc("24 × 18 / 2", "216"); calc("24 × 18", "432")
calc("1,08 × 10 000", "10 800"); calc("10 800 ÷ 216", "50"); calc("50 × 12", "600")

ex(17)
A, B, C, D = (0, 0), (6, 0), (6, 4), (0, 4)
O, I, J, K, L = (3, 2), (3, 0), (6, 2), (3, 4), (0, 2)
d1 = ((3, 0), (3, 4)); d2_ = ((0, 2), (6, 2))
vrai("a) sym A / O = C", meme(sym_point(A, O), C))
vrai("b) sym B / d1 = A", meme(sym_droite(B, *d1), A))
vrai("c) sym D / d1 = C", meme(sym_droite(D, *d1), C))
vrai("d) sym A / d2 = D", meme(sym_droite(A, *d2_), D))
vrai("e) sym [AB] / d2 = [DC]", meme(sym_droite(B, *d2_), C))
vrai("f) sym I / O = K", meme(sym_point(I, O), K))
vrai("g) sym J / d1 = L", meme(sym_droite(J, *d1), L))

# ---------------------------------------------------------------- niveau 3
ex(18)
vrai("données cohérentes 6² + 8² = 10²", 6 ** 2 + 8 ** 2 == 10 ** 2)
A, B, C, M = (0, 0), (6, 0), (0, 8), (3, 4)
D = sym_point(A, M)
vrai("figure : D = (6,8)", meme(D, (6, 8)))
vrai("ABDC rectangle", nature(A, B, D, C) == "rectangle")
egal("AD", round(dist(A, D), 9), "10"); calc("10 ÷ 2", "5")
vrai("MA = MB = MC = 5", proche(dist(M, A), 5) and proche(dist(M, B), 5) and proche(dist(M, C), 5))
calc("6 × 8", "48"); calc("6 × 8 / 2", "24")

ex(19)
vrai("données cohérentes 3² + 4² = 5²", 3 ** 2 + 4 ** 2 == 5 ** 2)
A, B, C, I = (0, 4), (-3, 0), (3, 0), (0, 0)
D = sym_point(A, I)
vrai("ABDC losange", nature(A, B, D, C) == "losange")
vrai("AB = 5", proche(dist(A, B), 5))
calc("4 × 5", "20"); calc("2 × 4", "8"); calc("8 × 6 / 2", "24")
vrai("aire figure = 24", proche(aire_poly([A, B, D, C]), 24))

ex(20)
A, B, C, D, O = (0, 0), (8, 0), (8, 8), (0, 8), (4, 4)
vrai("AOB rectangle isocèle", proche(angle(A, O, B), 90) and proche(dist(O, A), dist(O, B)))
calc("(180 − 90) ÷ 2", "45"); vrai("figure : OAB = 45", proche(angle(O, A, B), 45))
calc("8 × 8 / 4", "16"); calc("64 / 4", "16")
vrai("aires des 4 triangles = 16",
     all(proche(aire_poly([P, Q, O]), 16) for P, Q in [(A, B), (B, C), (C, D), (D, A)]))

ex(21)
A, B, C, D = (0, 0), (8, 0), (8, 6), (0, 6)
I, J, K, L, O = milieu(A, B), milieu(B, C), milieu(C, D), milieu(D, A), (4, 3)
vrai("IJKL losange", nature(I, J, K, L) == "losange")
vrai("O milieu de [IK] et [JL]", meme(milieu(I, K), O) and meme(milieu(J, L), O))
vrai("IK = 6, JL = 8", proche(dist(I, K), 6) and proche(dist(J, L), 8))
calc("6 × 8 / 2", "24"); calc("8 × 6", "48")
vrai("aire IJKL = moitié de ABCD", proche(aire_poly([I, J, K, L]) * 2, aire_poly([A, B, C, D])))

ex(22)
B, D, A, C = (0, 0), (5, 0), pol(5, 60), pol(5, -60)
vrai("losange", nature(A, B, C, D) == "losange" and proche(dist(A, B), 5) and proche(dist(B, D), 5))
calc("180 ÷ 3", "60"); calc("2 × 60", "120"); calc("4 × 5", "20")
vrai("figure : BAD = 60", proche(angle(B, A, D), 60))
vrai("figure : ABC = 120", proche(angle(A, B, C), 120))
vrai("figure : BCD = 60", proche(angle(B, C, D), 60))

ex(23)
calc("30 ÷ 2", "15"); calc("15 ÷ 3", "5"); calc("2 × 5", "10"); calc("10 × 5", "50")
calc("2 × (10 + 5)", "30")
calc("9 × 6", "54"); calc("8 × 7", "56"); calc("30 ÷ 4", "7,5"); calc("7,5 × 7,5", "56,25")
vrai("50 < 54 < 56 < 56,25", nb("50") < nb("54") < nb("56") < nb("56,25"))

if __name__ == "__main__":
    sys.exit(fin("ch15"))
