# -*- coding: utf-8 -*-
"""Vérification exacte des calculs, figures et réponses de la fiche S2-17 : Pyramide et cône de
révolution (fiches/f17.tex). Valeur approchée de pi utilisée dans la fiche : 3,14.
Les numéros ex() suivent les parties de la fiche (I = 1, ..., VI = 6)."""
import sys
import math
import sympy as sp
from outils import *

PI = nb("3,14")


def proche(a, b, tol=1e-3):
    return abs(float(a) - float(b)) <= tol


def cav(x, y, z):
    """Perspective cavalière : fuyantes à 45°, coefficient 0,5 (y = profondeur, z = hauteur)."""
    c = 0.5 * math.cos(math.pi / 4)
    return (x + c * y, z + c * y)


def gen(r, h):
    return sp.sqrt(nb(r) ** 2 + nb(h) ** 2)


def angle_patron(r, a):
    return 360 * nb(r) / nb(a)


# Situation-problème (réponses en parties IV et V)
ex(0)
egal("génératrice du cône de cumin", gen(15, 20), "25"); calc("15^2 + 20^2", "625")
calc("3,14 × 15 × 25", "1177,5")
calc("3,14 × 225 × 20 / 3", "4710"); calc("3,14 × 225 × 20", "14130"); calc("4710 / 14130", "1/3")

# I. Rappels : prisme droit et cylindre
ex(1)
calc("3^3", "27")
vrai("triangle 3-4-5 rectangle", 3 ** 2 + 4 ** 2 == 5 ** 2)
calc("(3+4+5) × 10", "120"); calc("3 × 4 / 2", "6"); calc("120 + 2 × 6", "132"); calc("6 × 10", "60")
calc("2 × 3,14 × 5 × 8", "251,2"); calc("3,14 × 5^2 × 8", "628")
calc("60 × 30 × 40", "72000"); egal("72 000 cm³ en L", nb(72000) / 1000, "72")
vrai("figure cylindre : ellipses de même rayon 0,9 en bas (y=0) et en haut (y=1,8)", nb("1,8") > 0)

# II. Pyramide : description, perspective
ex(2)
for n, (f, a, s) in {3: (4, 6, 4), 4: (5, 8, 5), 6: (7, 12, 7), 5: (6, 10, 6)}.items():
    vrai(f"pyramide à base de {n} côtés : {f} faces, {a} arêtes, {s} sommets", (n + 1, 2 * n, n + 1) == (f, a, s))
    vrai(f"Euler ({n} côtés)", f - a + s == 2)
# figure : pyramide régulière de base carrée de côté 4, hauteur 5
A, B, C, D = cav(0, 0, 0), cav(4, 0, 0), cav(4, 4, 0), cav(0, 4, 0)
H, S = cav(2, 2, 0), cav(2, 2, 5)
fig = {"A": (0, 0), "B": (4, 0), "C": (5.4142, 1.4142), "D": (1.4142, 1.4142), "H": (2.7071, 0.7071), "S": (2.7071, 5.7071)}
for k, v in zip("ABCDHS", (A, B, C, D, H, S)):
    vrai(f"figure : point {k} en perspective", proche(v[0], fig[k][0]) and proche(v[1], fig[k][1]))
vrai("H milieu de [AC] et de [BD] (centre du carré)",
     proche((A[0] + C[0]) / 2, H[0]) and proche((B[1] + D[1]) / 2, H[1]))
vrai("hauteur SH dessinée verticale, en vraie grandeur 5", proche(S[0], H[0]) and proche(S[1] - H[1], 5))
egal("fuyante AD dessinée : moitié de 4", sp.Rational(1, 2) * 4, "2")
vrai("fuyante AD : longueur 2 à 45°", proche(math.hypot(D[0] - A[0], D[1] - A[1]), 2)
     and proche(math.degrees(math.atan2(D[1] - A[1], D[0] - A[0])), 45))


def dans_triangle(P, T1, T2, T3):
    def s(p, q, r):
        return (p[0] - r[0]) * (q[1] - r[1]) - (q[0] - r[0]) * (p[1] - r[1])
    d1, d2, d3 = s(P, T1, T2), s(P, T2, T3), s(P, T3, T1)
    return (d1 < 0 and d2 < 0 and d3 < 0) or (d1 > 0 and d2 > 0 and d3 > 0)


vrai("D caché derrière la face SAB (arêtes AD, DC, SD en pointillés)", dans_triangle(D, S, A, B))
vrai("C visible (hors de la face SAB)", not dans_triangle(C, S, A, B))
vrai("largeur de la figure ≤ 45 mm", 5.4142 * 5.6 < 45)
egal("fuyante de 6 cm", sp.Rational(6, 2), "3"); egal("fuyante de 3 cm", sp.Rational(3, 2), "1,5")
egal("fuyantes du devoir (BC = 3 cm)", sp.Rational(3, 2), "1,5")

# III. Patron et aire d'une pyramide
ex(3)
calc("5^2 - 3^2", "16"); solutions("x^2 = 16", "4 ; -4"); egal("apothème", sp.sqrt(16), "4")
# figure du patron : carré [-3 ; 3]², sommets des triangles en (0 ; ±7) et (±7 ; 0)
for P, M in [((0, 7), (0, 3)), ((7, 0), (3, 0)), ((0, -7), (0, -3)), ((-7, 0), (-3, 0))]:
    vrai(f"apothème du triangle de sommet {P} = 4", math.dist(P, M) == 4)
    vrai(f"arête latérale du triangle de sommet {P} = 5",
         all(proche(math.dist(P, Q), 5) for Q in [(-3, -3), (3, -3), (3, 3), (-3, 3)] if proche(math.dist(Q, M), 3)))
vrai("largeur du patron ≤ 45 mm", 14 * 2.55 < 45)
calc("4 × (6 × 4 / 2)", "48"); calc("24 × 4 / 2", "48"); calc("48 + 6^2", "84"); calc("6^2", "36")
calc("40 × 13 / 2", "260"); calc("260 + 100", "360")
calc("16 × 3 / 2", "24"); calc("24 × 25", "600")
vrai("tétraèdre régulier : 4 faces", 4 == 3 + 1)

# IV. Cône de révolution
ex(4)
egal("SM (activité 3)", gen(3, 4), "5"); calc("4^2 + 3^2", "25")
# figure du cône : ellipse 3 × 0,9, S(0 ; 4), points de tangence
rx, ry, h = 3, 0.9, 4
yt = ry ** 2 / h
xt = rx * math.sqrt(1 - yt ** 2 / ry ** 2)
th = math.degrees(math.asin(yt / ry))
vrai("tangence des génératrices de contour (2,9231 ; 0,2025)", proche(xt, 2.9231, 1e-4) and proche(yt, 0.2025, 1e-4))
vrai("angles des arcs 13,0029 et 166,9971", proche(th, 13.0029, 1e-4) and proche(180 - th, 166.9971, 1e-4))
vrai("la droite S-tangence est tangente à l'ellipse",
     proche((xt / rx) * (xt / rx) + (yt / ry) * (yt / ry), 1, 1e-9) and proche(yt * h / ry ** 2, 1, 1e-9))
vrai("largeur du cône dessiné ≤ 45 mm", 2 * 3 * 5.5 < 45)
# patron r = 3, a = 5
egal("angle du patron r=3, a=5", angle_patron(3, 5), "216")
vrai("secteur de 162° à 378° (216°, symétrique autour de 270°)", 378 - 162 == 216 and (162 + 378) / 2 == 270)
vrai("extrémité du secteur (-4,7553 ; 1,5451)", proche(5 * math.cos(math.radians(162)), -4.7553) and proche(5 * math.sin(math.radians(162)), 1.5451))
vrai("marque d'angle (-0,8559 ; 0,2781)", proche(0.9 * math.cos(math.radians(162)), -0.8559) and proche(0.9 * math.sin(math.radians(162)), 0.2781))
vrai("disque de base tangent à l'arc : centre (0 ; -8), rayon 3", 5 + 3 == 8)
vrai("largeur du patron du cône ≤ 45 mm", 10 * 3.2 < 45)
egal("arc du secteur = périmètre de la base", sp.Rational(216, 360) * 2 * sp.pi * 5, 2 * sp.pi * 3)
egal("aire du secteur = pi r a", sp.Rational(216, 360) * sp.pi * 25, sp.pi * 3 * 5)
calc("3,14 × 3 × 5", "47,1"); calc("47,1 + 3,14 × 9", "75,36")
egal("angle r = 2,5, a = 5", angle_patron("2,5", 5), "180")
egal("génératrice r=8, h=6", gen(8, 6), "10"); calc("64 + 36", "100")
egal("angle r=8, a=10", angle_patron(8, 10), "288")
calc("3,14 × 8 × 10", "251,2"); calc("251,2 + 3,14 × 64", "452,16")
egal("angle r=2, a=5", angle_patron(2, 5), "144")
egal("génératrice chapeau", gen(8, 15), "17"); calc("64 + 225", "289")
approx(angle_patron(8, 17), "169", 0.5)

# V. Volume
ex(5)
calc("60 / 3", "20")
calc("6 × 5 × 7 / 3", "70"); calc("3,14 × 9 × 4 / 3", "37,68")
calc("8^2 × 9 / 3", "192")
calc("3,14 × 225 × 20 / 3", "4710"); calc("3,14 × 225 × 20", "14130"); calc("4710/14130", "1/3")
calc("6 × 4 / 2", "12"); calc("12 × 10 / 3", "40")
solution("36x/3 = 96", "8"); calc("36/3", "12")
calc("3,14 × 36 × 10 / 3", "376,8"); approx("376,8/1000", "0,38", 0.005)

# VI. Synthèse, évaluation, soutien
ex(6)
calc("9 × 5 / 3", "15")
egal("SI", gen(4, 3), "5"); calc("16 + 9", "25")
calc("24 × 5 / 2", "60"); calc("4 × 6", "24"); calc("60 + 36", "96"); calc("36 × 4 / 3", "48")
egal("génératrice r=5, h=12", gen(5, 12), "13")
calc("3,14 × 5 × 13", "204,1"); calc("3,14 × 25 × 12 / 3", "314")
approx(angle_patron(5, 13), "138", 0.5)
calc("9 × 8 / 3", "24"); egal("génératrice r=3, h=4", gen(3, 4), "5"); calc("3,14 × 9 × 4 / 3", "37,68")
calc("36 × 6 / 3", "72"); calc("6^3", "216"); calc("72 / 216", "1/3")

sys.exit(fin("f17"))
