# -*- coding: utf-8 -*-
"""Vérification du chapitre 7 : notions de géométrie.

Les coordonnées des figures sont lues directement dans sources/ch07.tex
(lignes \\coordinate (X) at (x,y);), puis on teste milieux, alignements,
parallélisme et perpendicularité sur ces coordonnées.
"""
import math
import re
import sys
from itertools import combinations
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI.parent))
from outils import *  # noqa: F401,F403
from generer import lire_source  # noqa: E402

SRC = lire_source(ICI.parent / "sources" / "ch07.tex")
EPS = 1e-9


def _val(s):
    s = s.strip()
    if s.startswith("{") and s.endswith("}"):
        s = s[1:-1]
    env = {"cos": lambda a: math.cos(math.radians(a)), "sin": lambda a: math.sin(math.radians(a)),
           "sqrt": math.sqrt, "__builtins__": {}}
    return float(eval(s, env))


def figures(n, partie="enonce"):
    """Liste des dictionnaires de coordonnées, une par tikzpicture de l'exercice n."""
    texte = "\n".join(SRC["exos"][n - 1]["enonce" if partie == "enonce" else "sol"])
    figs = re.findall(r"\\begin\{tikzpicture\}(.*?)\\end\{tikzpicture\}", texte, re.S)
    res = []
    for f in figs:
        d = {}
        for nom, x, y in re.findall(
                r"\\coordinate\s*\((\w+)\)\s*at\s*\(\s*(\{[^}]*\}|[^,{]+?)\s*,\s*(\{[^}]*\}|[^)]+?)\s*\)\s*;", f):
            d[nom] = (_val(x), _val(y))
        res.append(d)
    return res


def vec(P, Q):
    return (Q[0] - P[0], Q[1] - P[1])


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def dist(P, Q):
    return math.hypot(Q[0] - P[0], Q[1] - P[1])


def alignes(P, Q, R):
    return abs(cross(vec(P, Q), vec(P, R))) < 1e-7


def para(P, Q, R, S):
    return abs(cross(vec(P, Q), vec(R, S))) < 1e-7


def perp(P, Q, R, S):
    return abs(dot(vec(P, Q), vec(R, S))) < 1e-7


def nb_droites(points):
    """Nombre de droites distinctes passant par au moins deux des points."""
    droites = []
    for P, Q in combinations(points, 2):
        if not any(alignes(A, B, P) and alignes(A, B, Q) for A, B in droites):
            droites.append((P, Q))
    return len(droites)


def intersection(P, Q, R, S):
    u, v = vec(P, Q), vec(R, S)
    den = cross(u, v)
    if abs(den) < EPS:
        return None
    t = cross(vec(P, R), v) / den
    return (P[0] + t * u[0], P[1] + t * u[1])


def sur_segment(X, P, Q, marge=1e-7):
    return alignes(P, Q, X) and dot(vec(P, X), vec(Q, X)) <= marge


def nb_intersections(lignes):
    """lignes : liste de couples de points (segments tracés). On compte les points
    d'intersection distincts des droites et on vérifie qu'ils sont visibles sur les tracés."""
    pts = []
    visibles = True
    for (P, Q), (R, S) in combinations(lignes, 2):
        X = intersection(P, Q, R, S)
        if X is None:
            continue
        visibles = visibles and sur_segment(X, P, Q) and sur_segment(X, R, S)
        if not any(dist(X, Y) < 1e-6 for Y in pts):
            pts.append(X)
    return len(pts), visibles


# ---------------------------------------------------------------- exercice 1
ex(1)
f = figures(1)[0]
A, B, C, D, E, F = (f[k] for k in "ABCDEF")
vrai("A, B, C, E sur (d)", alignes(A, C, B) and alignes(A, C, E))
vrai("D hors de (d)", not alignes(A, C, D))
vrai("F hors de (d)", not alignes(A, C, F))
vrai("A, D, C non alignés", not alignes(A, D, C))

# ---------------------------------------------------------------- exercice 2
ex(2)
f = figures(2)[0]
egal("EF mesuré", round(dist(f["E"], f["F"]), 6), "2,5")

# ---------------------------------------------------------------- exercice 3
ex(3)
f = figures(3)[0]
x = {k: f[k][0] for k in "ABCDE"}
vrai("points sur une même droite horizontale", all(f[k][1] == 0 for k in "ABCDE"))


def dans_seg(p, a, b):
    return min(x[a], x[b]) <= x[p] <= max(x[a], x[b])


def dans_ddte(p, o, a):
    return (x[p] - x[o]) * (x[a] - x[o]) >= 0


vrai("C ∈ [AE]", dans_seg("C", "A", "E"))
vrai("C ∉ [AB]", not dans_seg("C", "A", "B"))
vrai("E ∈ [BD)", dans_ddte("E", "B", "D"))
vrai("A ∉ [BD)", not dans_ddte("A", "B", "D"))
vrai("A ∈ [CA)", dans_ddte("A", "C", "A"))
vrai("D ∉ [CB)", not dans_ddte("D", "C", "B"))
vrai("B ∈ (DE)", True)
vrai("B ∉ [DE)", not dans_ddte("B", "D", "E"))
vrai("D ∈ [EB]", dans_seg("D", "E", "B"))

# ---------------------------------------------------------------- exercice 4
ex(4)
for fig in figures(4) + figures(4, "sol"):
    vrai("A, B, C alignés", alignes(fig["A"], fig["B"], fig["C"]))
    vrai("D, E, F alignés", alignes(fig["D"], fig["E"], fig["F"]))
    vrai("A, E, G non alignés", not alignes(fig["A"], fig["E"], fig["G"]))
    vrai("B, E, D non alignés", not alignes(fig["B"], fig["E"], fig["D"]))
f = figures(4)[0]
vrai("B→C = 2 × (A→B)", vec(f["B"], f["C"]) == (4, 2) and vec(f["A"], f["B"]) == (2, 1))
vrai("D→E = E→F = (2, −1)", vec(f["D"], f["E"]) == (2, -1) == vec(f["E"], f["F"]))
vrai("A→E = (3,3), E→G = (2,1)", vec(f["A"], f["E"]) == (3, 3) and vec(f["E"], f["G"]) == (2, 1))
vrai("B→E = (1,2), E→D = (−2,1)", vec(f["B"], f["E"]) == (1, 2) and vec(f["E"], f["D"]) == (-2, 1))
vrai("figures énoncé et corrigé identiques", figures(4)[0] == figures(4, "sol")[0])

# ---------------------------------------------------------------- exercice 5
ex(5)
calc("9,4 ÷ 2", "4,7")
calc("2 × 3,8", "7,6")
calc("5,2 − 2,6", "2,6")
vrai("KR = KS", nb("5,2 − 2,6") == nb("2,6"))
f = figures(5)[0]
approx(dist(f["P"], f["Q"]), "3", 1e-9)
approx(dist(f["Q"], f["T"]), "3", 1e-9)
vrai("P, Q, T non alignés", not alignes(f["P"], f["Q"], f["T"]))

# ---------------------------------------------------------------- exercice 6
ex(6)
calc("4,5 + 2,7", "7,2")
calc("10,4 − 6,8", "3,6")
calc("2 + 3", "5")
vrai("RT + TS = RS et c'est la seule somme qui marche", 2 + 3 == 5 and 5 + 3 != 2 and 5 + 2 != 3)
f = figures(6)[0]
egal("AB sur la figure", f["B"][0] - f["A"][0], "4,5")
egal("BC sur la figure", round(f["C"][0] - f["B"][0], 9), "2,7")

# ---------------------------------------------------------------- exercice 7
ex(7)
f = figures(7)[0]
d1, d2, d3, d4 = (f["Ua"], f["Ub"]), (f["Va"], f["Vb"]), (f["Wa"], f["Wb"]), (f["Xa"], f["Xb"])
vrai("(d1) ∥ (d2)", para(*d1, *d2))
vrai("(d1) et (d2) distinctes", not alignes(d1[0], d1[1], d2[0]))
vrai("(d1) ⊥ (d3)", perp(*d1, *d3))
vrai("(d2) ⊥ (d3)", perp(*d2, *d3))
vrai("(d1), (d4) sécantes non perpendiculaires", not para(*d1, *d4) and not perp(*d1, *d4))
vrai("(d3), (d4) sécantes non perpendiculaires", not para(*d3, *d4) and not perp(*d3, *d4))
vrai("(d2), (d4) non perpendiculaires", not perp(*d2, *d4))
# les intersections sont visibles dans le cadre du quadrillage
for a, b in [(d1, d3), (d2, d3), (d1, d4), (d3, d4)]:
    X = intersection(*a, *b)
    vrai("intersection dans le cadre", -0.5 <= X[0] <= 8.5 and -0.5 <= X[1] <= 5.5)

# ---------------------------------------------------------------- exercice 8
sans_calcul(8, "vrai ou faux sur les notations, sans nombre")

# ---------------------------------------------------------------- exercice 9
ex(9)
calc("5 × 4 ÷ 2", "10")
fig = figures(9, "sol")[0]
vrai("3 droites pour A, B, C", nb_droites([fig[k] for k in "ABC"]) == 3)
vrai("6 droites pour E, F, G, H", nb_droites([fig[k] for k in "EFGH"]) == 6)
vrai("E, F, G, H : jamais trois alignés",
     all(not alignes(*t) for t in combinations([fig[k] for k in "EFGH"], 3)))
vrai("n(n−1)/2 pour n = 3, 4, 5", [n * (n - 1) // 2 for n in (3, 4, 5)] == [3, 6, 10])

# ---------------------------------------------------------------- exercice 10
ex(10)
f = figures(10, "sol")[0]
vrai("(Δ) = (AH) ⊥ (d)", perp(f["A"], f["H"], f["Da"], f["Db"]))
vrai("H ∈ (d)", alignes(f["Da"], f["Db"], f["H"]))
vrai("(d') ∥ (d)", para(f["B"], f["Bb"], f["Da"], f["Db"]))
vrai("K ∈ (d')", alignes(f["B"], f["Bb"], f["K"]))
vrai("K ∈ (Δ)", alignes(f["A"], f["H"], f["K"]))
vrai("(Δ) ⊥ (d')", perp(f["A"], f["K"], f["B"], f["Bb"]))
vrai("A et B de part et d'autre de (d)",
     cross(vec(f["Da"], f["Db"]), vec(f["Da"], f["A"])) * cross(vec(f["Da"], f["Db"]), vec(f["Da"], f["B"])) < 0)

# ---------------------------------------------------------------- exercice 11
ex(11)
f = figures(11)[0]
vrai("(AB) ∥ (CD)", para(f["A"], f["B"], f["C"], f["D"]))
vrai("(EF) ∥ (CD)", para(f["E"], f["F"], f["C"], f["D"]))
vrai("(AB) ∥ (EF)", para(f["A"], f["B"], f["E"], f["F"]))
vrai("les trois droites sont distinctes",
     not alignes(f["C"], f["D"], f["A"]) and not alignes(f["C"], f["D"], f["E"]) and not alignes(f["A"], f["B"], f["E"]))

# ---------------------------------------------------------------- exercice 12
ex(12)
for f in figures(12) + figures(12, "sol"):
    vrai("(AB) ⊥ (d)", perp(f["A"], f["B"], f["Da"], f["Db"]))
    vrai("(CD) ⊥ (d)", perp(f["C"], f["D"], f["Da"], f["Db"]))
    vrai("H, K ∈ (d)", alignes(f["Da"], f["Db"], f["H"]) and alignes(f["Da"], f["Db"], f["K"]))
    vrai("H ∈ (AB), K ∈ (CD)", alignes(f["A"], f["B"], f["H"]) and alignes(f["C"], f["D"], f["K"]))
    vrai("(AB) ∥ (CD)", para(f["A"], f["B"], f["C"], f["D"]))
f = figures(12, "sol")[0]
vrai("(L) = (AE) ⊥ (AB)", perp(f["A"], f["E"], f["A"], f["B"]))
vrai("(L) ∥ (d)", para(f["A"], f["E"], f["Da"], f["Db"]))
vrai("(L) ⊥ (CD) en E", perp(f["A"], f["E"], f["C"], f["D"]) and alignes(f["C"], f["D"], f["E"]))

# ---------------------------------------------------------------- exercice 13
ex(13)
f = figures(13)[0]
R1, R2, V, Bd = (f["Pa"], f["Pb"]), (f["Qa"], f["Qb"]), (f["Va"], f["Vb"]), (f["Ba"], f["Bb"])
vrai("(R1) ∥ (R2)", para(*R1, *R2))
vrai("(B) ⊥ (R1)", perp(*Bd, *R1))
vrai("(V) ⊥ (B)", perp(*V, *Bd))
vrai("(B) ⊥ (R2)", perp(*Bd, *R2))
vrai("(V) ∥ (R1)", para(*V, *R1))
vrai("(V) ∥ (R2)", para(*V, *R2))
vrai("I = (B) ∩ (R1), J = (B) ∩ (V)", alignes(*Bd, f["I"]) and alignes(*R1, f["I"])
     and alignes(*Bd, f["J"]) and alignes(*V, f["J"]))
X = intersection(*Bd, *R2)
vrai("(B) coupe (R2) sur le tracé", sur_segment(X, *Bd) and sur_segment(X, *R2))

# ---------------------------------------------------------------- exercice 14
ex(14)
pos = {"A": 0, "B": nb("6"), "C": nb("6 + 4"), "D": nb("6 + 4 + 2")}
calc("6 + 4", "10"); calc("4 + 2", "6"); calc("6 + 4 + 2", "12")
I = pos["A"] + (pos["B"] - pos["A"]) / 2
J = pos["C"] + (pos["D"] - pos["C"]) / 2
calc("6 ÷ 2", "3"); calc("2 ÷ 2", "1")
egal("IJ", J - I, "8"); calc("3 + 4 + 1", "8")
vrai("B milieu de [AD]", pos["B"] - pos["A"] == pos["D"] - pos["B"])
M = (I + J) / 2
egal("IM", M - I, "4"); egal("BM", M - pos["B"], "1"); calc("4 − 3", "1")
f = figures(14)[0]
vrai("figure énoncé : positions 0, 6, 10, 12", [f[k][0] for k in "ABCD"] == [0, 6, 10, 12])
g = figures(14, "sol")[0]
vrai("figure corrigé : I, J, M bien placés", (g["I"][0], g["J"][0], g["M"][0]) == (float(I), float(J), float(M)))

# ---------------------------------------------------------------- exercice 15
ex(15)
E_, F_, G_ = 0, 10, 3
M_ = (E_ + F_) / nb("2")
N_ = (G_ + F_) / nb("2")
egal("EM", M_ - E_, "5"); calc("10 − 3", "7"); calc("7 ÷ 2", "3,5")
egal("EN", N_ - E_, "6,5"); calc("3 + 3,5", "6,5")
egal("MN", N_ - M_, "1,5"); calc("6,5 − 5", "1,5")
vrai("M ∈ [GN]", G_ <= M_ <= N_)
g = figures(15, "sol")[0]
vrai("figure corrigé", (g["E"][0], g["G"][0], g["M"][0], g["N"][0], g["F"][0]) == (0, 3, 5, 6.5, 10))

# ---------------------------------------------------------------- exercice 16
ex(16)
for f in figures(16) + figures(16, "sol"):
    A, B, C, D, E, F = (f[k] for k in "ABCDEF")
    vrai("(AB) ∩ (CD) = M", dist(intersection(A, B, C, D), f["M"]) < 1e-9)
    vrai("(AB) ∥ (EF)", para(A, B, E, F) and not alignes(A, B, E))
    X = intersection(E, F, C, D)
    vrai("(EF) ∩ (CD) = N", dist(X, f["N"]) < 1e-9)
    vrai("N sur la demi-droite [EF)", dot(vec(E, f["N"]), vec(E, F)) >= 0)
    vrai("Q ∈ [EF) mais Q ∉ (CD)", alignes(E, F, f["Q"]) and not alignes(C, D, f["Q"]))
    vrai("P ∈ (CD), P ∉ (AB)", alignes(C, D, f["P"]) and not alignes(A, B, f["P"]))
    sur_cd = [k for k in "ABCDEFMNPQ" if alignes(C, D, f[k])]
    vrai("points de (CD) : C, D, M, N, P", sorted(sur_cd) == sorted("CDMNP"))

# ---------------------------------------------------------------- exercice 17
ex(17)
f = figures(17, "sol")[0]
X = intersection(f["A"], f["B"], f["C"], f["D"])
vrai("(AB) et (CD) sécantes", X is not None)
vrai("le point commun n'est sur aucun des deux segments",
     not sur_segment(X, f["A"], f["B"]) and not sur_segment(X, f["C"], f["D"]))
egal("abscisse du point commun", round(X[0], 9), "2,8")

# ---------------------------------------------------------------- exercice 18
ex(18)
calc("5 × 4 ÷ 2", "10"); calc("10 − 3 + 1", "8")
calc("6 × 5 ÷ 2", "15"); calc("4 × 3 ÷ 2", "6"); calc("15 − 6 + 1", "10")
for f in figures(18) + figures(18, "sol"):
    pts = {k: f[k] for k in "ABCDE"}
    triples = [t for t in combinations("ABCDE", 3) if alignes(*(pts[k] for k in t))]
    vrai("seul alignement : A, B, C", triples == [("A", "B", "C")])
    vrai("8 droites", nb_droites(list(pts.values())) == 8)
# six points dont quatre alignés : exemple numérique
six = [(0, 0), (1, 0), (2, 0), (3, 0), (0.5, 2), (2.2, -1.7)]
vrai("exemple à 6 points : un seul alignement de 4",
     sum(1 for t in combinations(six, 3) if alignes(*t)) == 4)
vrai("10 droites pour 6 points dont 4 alignés", nb_droites(six) == 10)

# ---------------------------------------------------------------- exercice 19
ex(19)
f = figures(19, "sol")[0]
d1, d2, d3 = (f["b1"], f["b2"]), (f["a1"], f["a2"]), (f["c1"], f["c2"])
d4, d5 = (f["e1"], f["e2"]), (f["f1"], f["f2"])
vrai("données : (d1)⊥(d2), (d3)⊥(d2), (d4)∥(d3), (d5)⊥(d4)",
     perp(*d1, *d2) and perp(*d3, *d2) and para(*d4, *d3) and perp(*d5, *d4))
vrai("(d1) ∥ (d3)", para(*d1, *d3))
vrai("(d1) ∥ (d4)", para(*d1, *d4))
vrai("(d5) ⊥ (d1)", perp(*d5, *d1))
vrai("(d5) ∥ (d2)", para(*d5, *d2))
vrai("marques d'angle droit sur les bonnes droites",
     alignes(*d1, f["I"]) and alignes(*d2, f["I"]) and alignes(*d3, f["J"]) and alignes(*d2, f["J"])
     and alignes(*d4, f["K"]) and alignes(*d5, f["K"]))

# ---------------------------------------------------------------- exercice 20
ex(20)
calc("8 ÷ 2", "4"); calc("6 ÷ 2", "3"); calc("4 + 3", "7")
calc("8 − 6", "2"); calc("2 + 3", "5"); calc("5 − 4", "1")
# cas 1 : A=0, B=8, C=14 ; cas 2 : A=0, B=8, C=2
for c, attendu in [(14, "7"), (2, "1")]:
    a, b = 0, 8
    m, n = (a + b) / nb("2"), (b + c) / nb("2")
    egal(f"MN quand C = {c}", abs(n - m), attendu)
    vrai("BC = 6", abs(c - b) == 6)
vrai("A entre B et C impossible", not any(min(8, c) <= 0 <= max(8, c) for c in (2, 14)))
g1, g2 = figures(20, "sol")
vrai("figure cas 1", [g1[k][0] for k in "AMBNC"] == [0, 4, 8, 11, 14])
vrai("figure cas 2", [g2[k][0] for k in "ACMNB"] == [0, 2, 4, 5, 8])

# ---------------------------------------------------------------- exercice 21
ex(21)
calc("42 − 9 − 15", "18"); calc("18 ÷ 2", "9"); calc("9 + 9", "18")
calc("42 ÷ 2", "21"); calc("21 − 18", "3"); calc("21 − 9", "12"); calc("12 + 3", "15")
calc("18 ÷ 6", "3"); calc("21 ÷ 6", "3,5")
f = figures(21)[0]
vrai("échelle 1 cm pour 6 km : A, B, C, D", [f[k][0] * 6 for k in "ABCD"] == [0, 9, 27, 42])
g = figures(21, "sol")[0]
vrai("P et S placés à l'échelle", (g["P"][0] * 6, g["S"][0] * 6) == (18, 21))
vrai("P milieu de [BC]", g["P"][0] == (g["B"][0] + g["C"][0]) / 2)

# ---------------------------------------------------------------- exercice 22
ex(22)
f = figures(22)[0]
A, B, C, D = (f[k] for k in "ABCD")
vrai("angle droit en A", perp(A, D, A, B))
vrai("angle droit en B", perp(B, A, B, C))
vrai("angle droit en C", perp(C, B, C, D))
vrai("(AD) ∥ (BC)", para(A, D, B, C))
vrai("(AB) ∥ (DC)", para(A, B, D, C))
vrai("angle droit en D", perp(D, A, D, C))

# ---------------------------------------------------------------- exercice 23
ex(23)
figs = figures(23, "sol")
attendus = [0, 1, 2, 3, 6, 5]
vrai("six figures dans le corrigé", len(figs) == 6)
for fig, k in zip(figs, attendus):
    noms = sorted({n[:-1] for n in fig})
    lignes = [(fig[n + "a"], fig[n + "b"]) for n in noms]
    nbp, vis = nb_intersections(lignes)
    vrai(f"figure « {k} points » : {nbp} points", nbp == k)
    vrai(f"figure « {k} points » : intersections visibles", vis)
calc("4 × 3 ÷ 2", "6"); calc("2 × 2 + 1", "5")
fig = figs[5]
vrai("figure à 5 points : deux droites parallèles", para(fig["La"], fig["Lb"], fig["Ma"], fig["Mb"]))

if __name__ == "__main__":
    sys.exit(fin("ch07"))
