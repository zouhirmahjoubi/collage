# -*- coding: utf-8 -*-
"""Vérification du chapitre 13 : symétrie centrale."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403


def sym(P, O=(0, 0)):
    """Symétrique de P par rapport à O."""
    return (2 * O[0] - P[0], 2 * O[1] - P[1])


def dist(P, Q):
    return math.hypot(P[0] - Q[0], P[1] - Q[1])


def colin(u, v):
    return u[0] * v[1] - u[1] * v[0] == 0


def vec(P, Q):
    return (Q[0] - P[0], Q[1] - P[1])


def aire(poly):
    s = 0
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def angle(P, S, Q):
    a1 = math.atan2(P[1] - S[1], P[0] - S[0])
    a2 = math.atan2(Q[1] - S[1], Q[0] - S[0])
    d = abs(math.degrees(a1 - a2)) % 360
    return min(d, 360 - d)


def proche(x, y, tol=1e-9):
    return abs(x - y) <= tol


ex(1)
vrai("A'(4;−1)", sym((-4, 1)) == (4, -1))
vrai("B'(−2;−3)", sym((2, 3)) == (-2, -3))
vrai("C'(−3;2)", sym((3, -2)) == (-3, 2))
vrai("de A à O : 4 à droite, 1 en bas", vec((-4, 1), (0, 0)) == (4, -1))

ex(2)
calc("2 × 3", "6")
vrai("contre-exemple : OB = OA sans alignement", proche(dist((0, 0), (3, 0)), dist((0, 0), (0, 3))) and sym((3, 0)) != (0, 3))

ex(3)
calc("4,5", "4,5"); calc("3 + 4,2 + 5", "12,2")

ex(4)
E, F, G, H = (-4, 2), (-1, 4), (-2, -1), (4, 2)
Ep, Fp, Gp, Hp = sym(E), sym(F), sym(G), sym(H)
vrai("E'(4;−2) et F'(1;−4)", Ep == (4, -2) and Fp == (1, -4))
vrai("G'(2;1) et H'(−4;−2)", Gp == (2, 1) and Hp == (-4, -2))
vrai("E'F' = EF", dist(Ep, Fp) == dist(E, F))
vrai("(EF) // (E'F')", colin(vec(E, F), vec(Ep, Fp)))
vrai("de E à F : 3 à droite, 2 en haut", vec(E, F) == (3, 2))
vrai("O sur [GH] : G, O, H alignés", colin(vec(G, (0, 0)), vec((0, 0), H)) and vec(G, (0, 0)) == (2, 1))
vrai("G', H' sur la droite (GH)", colin(vec(G, H), vec(G, Gp)) and colin(vec(G, H), vec(G, Hp)))

ex(5)
A, B = (-4, 1), (2, 4)
Ap, Bp = sym(A), sym(B)
vrai("A'(4;−1), B'(−2;−4)", Ap == (4, -1) and Bp == (-2, -4))
vrai("(d') // (d)", colin(vec(A, B), vec(Ap, Bp)))
vrai("tracé de (d) : (−6;0) et (4;5) sur la droite (AB)", colin(vec(A, B), vec(A, (-6, 0))) and colin(vec(A, B), vec(A, (4, 5))))
vrai("tracé de (d') : (6;0) et (−4;−5) sur (A'B')", colin(vec(Ap, Bp), vec(Ap, (6, 0))) and colin(vec(Ap, Bp), vec(Ap, (-4, -5))))

ex(6)
calc("180 − 35 − 65", "80")

ex(7)
calc("2 × 4", "8")

ex(8)
sans_calcul(8, "reconnaissance de centres de symétrie")

ex(9)
O = (0, 1)
maison = [(-6, 0), (-2, 0), (-2, 3), (-4, 5), (-6, 3)]
image = [sym(P, O) for P in maison]
vrai("K'(6;2) L'(2;2) M'(2;−1) N'(4;−3) P'(6;−1)", image == [(6, 2), (2, 2), (2, -1), (4, -3), (6, -1)])
calc("4 × 3 + 4 × 2 ÷ 2", "16")
egal("aire de la maison (carreaux)", aire(maison), "16")
egal("aire de l'image", aire(image), "16")

ex(10)
calc("2 + 3", "5")
A = (-4, 1); B = (A[0] + 1.6, A[1] + 1.2); C = (B[0] + 2.4, B[1] + 1.8); O = (0.5, 0.5)
vrai("figure : AB = 2 et BC = 3", proche(dist(A, B), 2) and proche(dist(B, C), 3))
vrai("O n'est pas sur (AC)", not proche((C[0] - A[0]) * (O[1] - A[1]) - (C[1] - A[1]) * (O[0] - A[0]), 0))

ex(11)
O = (1, 0); A, B = (-3, 0), (-1, 2)
vrai("A'(5;0) et B'(3;−2)", sym(A, O) == (5, 0) and sym(B, O) == (3, -2))
u, v = vec(A, B), vec(sym(A, O), sym(B, O))
vrai("sens contraires : vecteur A'B' = − vecteur AB", v == (-u[0], -u[1]))

ex(12)
calc("180 − 40 − 60", "80")
A = (0, 0); B = (5, 0)
# C : intersection des demi-droites d'angle 40° (depuis A) et 120° (depuis B)
t = 5 * math.sin(math.radians(60)) / math.sin(math.radians(80))   # AC (loi des sinus, contrôle de la figure)
C = (t * math.cos(math.radians(40)), t * math.sin(math.radians(40)))
O = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
Ap = sym(A, O)
vrai("A'C = AB = 5 sur la figure", proche(dist(Ap, C), 5))
vrai("angle A'CB = 60 sur la figure", proche(angle(Ap, C, B), 60, 1e-6))
vrai("angle CBA' = 80 sur la figure", proche(angle(C, B, Ap), 80, 1e-6))
vrai("angle BA'C = 40 sur la figure", proche(angle(B, Ap, C), 40, 1e-6))

ex(13)
calc("2 × 2,5", "5"); calc("5 + 5", "10")
vrai("OA' = OA = rayon", proche(dist((0, 0), (2.5, 0)), 2.5))

ex(14)
A, Ap, B = (-4, 1), (2, 3), (0, -1)
O = ((A[0] + Ap[0]) / 2, (A[1] + Ap[1]) / 2)
vrai("O = A + (3 ; 1)", O == (A[0] + 3, A[1] + 1))
vrai("de A à A' : 6 à droite, 2 en haut", vec(A, Ap) == (6, 2))
vrai("B' = (−2;5)", sym(B, O) == (-2, 5))
vrai("de B à O : 1 à gauche, 3 en haut", vec(B, O) == (-1, 3))

ex(15)
calc("180 − 35", "145")
OB = 2.6 * math.cos(math.radians(35)) + math.sqrt(1.5**2 - (2.6 * math.sin(math.radians(35)))**2)
A = (2.6 * math.cos(math.radians(190)), 2.6 * math.sin(math.radians(190)))
B = (OB * math.cos(math.radians(225)), OB * math.sin(math.radians(225)))
vrai("figure : AB = 1,5", proche(dist(A, B), 1.5))
vrai("figure : angle AOB = 35", proche(angle(A, (0, 0), B), 35, 1e-9))

ex(16)
A, B, C = (-6, -1), (-2, -1), (-2, 2)
vrai("A'B'C' = (6;1) (2;1) (2;−2)", [sym(P) for P in (A, B, C)] == [(6, 1), (2, 1), (2, -2)])
egal("AB", dist(A, B), "4"); egal("BC", dist(B, C), "3"); egal("AC", dist(A, C), "5")
calc("4 + 3 + 5", "12"); calc("4 × 3 ÷ 2", "6")
egal("aire A'B'C'", aire([sym(P) for P in (A, B, C)]), "6")

ex(17)
A, B, M = (0, 0), (4, 1), (1, 3)
O = ((A[0] + M[0]) / 2, (A[1] + M[1]) / 2)
Bp = sym(B, O)
vrai("le symétrique de A est M", sym(A, O) == M)
vrai("(MB') // (d)", colin(vec(M, Bp), vec(A, B)))

ex(18)
O = (1, 1)
vrai("A'(0;−1)", sym((2, 3), O) == (0, -1))
vrai("B'(3;−2) = C", sym((-1, 4), O) == (3, -2))
vrai("C'(−1;4) = B", sym((3, -2), O) == (-1, 4))
vrai("E(4;−3)", sym((-2, 5), O) == (4, -3))
vrai("de A à O : 1 à gauche, 2 en bas", vec((2, 3), O) == (-1, -2))
vrai("de E' à O : 3 à droite, 4 en bas", vec((-2, 5), O) == (3, -4))

ex(19)
ligne = [(-4, -1), (-4, 2), (-1, 3), (1, 1), (4, 1)]
image = [sym(P) for P in ligne]
vrai("symétrique de K = P", image[0] == ligne[-1])
vrai("L'(4;−2) M'(1;−3) N'(−1;−1)", image[1:4] == [(4, -2), (1, -3), (-1, -1)])
vrai("de K à O : 4 à droite, 1 en haut", vec(ligne[0], (0, 0)) == (4, 1))

ex(20)
calc("4,5 + 3 + 4,5 + 3", "15")
D = (3 * math.cos(math.radians(65)), 3 * math.sin(math.radians(65)))
C = (4.5 + D[0], D[1])
vrai("figure : BC = 3", proche(dist((4.5, 0), C), 3))
vrai("figure : milieux de [AC] et [BD] confondus", proche(C[0] / 2, (4.5 + D[0]) / 2) and proche(C[1] / 2, D[1] / 2))

ex(21)
calc("180 − 50 − 70", "60"); calc("60 + 70", "130"); calc("50 + 130", "180")
B, C = (0, 0), (5, 0)
ab = 5 * math.sin(math.radians(70)) / math.sin(math.radians(60))
A = (ab * math.cos(math.radians(50)), ab * math.sin(math.radians(50)))
O = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
Bp = sym(B, O)
vrai("figure : angle AB'C = 50", proche(angle(A, Bp, C), 50, 1e-6))
vrai("figure : angle B'AC = 70", proche(angle(Bp, A, C), 70, 1e-6))
vrai("figure : angle ACB' = 60", proche(angle(A, C, Bp), 60, 1e-6))
vrai("figure : angle BAB' = 130", proche(angle(B, A, Bp), 130, 1e-6))

ex(22)
calc("6 ÷ 2", "3"); calc("4 ÷ 2", "2")
vrai("O sur (Δ) : symétrique de (−1,5 ; 2) = (1,5 ; −2) sur (d2)", sym((-1.5, 2)) == (1.5, -2))

ex(23)
O, Op = (0, 0), (3, 1)
A, B = (-2, 2), (1, -1)
A1, B1 = sym(A, O), sym(B, O)
A2, B2 = sym(A1, Op), sym(B1, Op)
vrai("A'(2;−2), A''(4;4)", A1 == (2, -2) and A2 == (4, 4))
vrai("B'(−1;1), B''(7;1)", B1 == (-1, 1) and B2 == (7, 1))
vrai("A→A'' = (6;2) = B→B''", vec(A, A2) == (6, 2) and vec(B, B2) == (6, 2))
vrai("double de O→O'", vec(A, A2) == (2 * Op[0], 2 * Op[1]))
vrai("de A' à O' : 1 à droite, 3 en haut", vec(A1, Op) == (1, 3))

if __name__ == "__main__":
    sys.exit(fin("ch13"))
