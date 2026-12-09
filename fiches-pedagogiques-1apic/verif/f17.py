# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-17 : Le cercle (fiches/f17.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...).
Valeur approchée de pi utilisée dans la fiche : 3,14."""
import math
import sys
from outils import *


def angle(o, a, b):
    u = (a[0] - o[0], a[1] - o[1])
    v = (b[0] - o[0], b[1] - o[1])
    c = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
    return math.degrees(math.acos(max(-1, min(1, c))))


def pt(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def position(d, r):
    d, r = nb(d), nb(r)
    return "intérieur" if d < r else ("sur" if d == r else "extérieur")


def points_communs(oh, r):
    oh, r = nb(oh), nb(r)
    return 2 if oh < r else (1 if oh == r else 0)


# I. Le cercle (situation : antenne de rayon 4 km)
ex(1)
vrai("A (3,5 km) couvert", position("3,5", 4) == "intérieur")
vrai("B (4 km) à la limite", position(4, 4) == "sur")
vrai("C (6,2 km) non couvert", position("6,2", 4) == "extérieur")
vrai("activité 1 : IA = 1,5 < 2, A pas sur le cercle", position("1,5", 2) == "intérieur")
vrai("exercice : seul A (3 cm) sur C(O;3)", [position(x, 3) for x in ("3", "2", "4,5")] == ["sur", "intérieur", "extérieur"])
calc("2*3", "6")          # erreur fréquente citée : 6 cm est le diamètre

# II. Vocabulaire
ex(2)
# activité 2 : cercle de rayon 5, cordes issues de A
calc("2*5", "10")
vrai("corde de 7 cm possible (7 < 10), deux solutions", nb(7) < 10)
vrai("corde de 11 cm impossible (11 > 10)", nb(11) > 10)
# figure des définitions : A, O, B alignés (diamètre)
A = pt(1.3, 200); B = pt(1.3, 20); O = (0, 0)
approx(angle(O, A, B), "180", 1e-9)
approx(dist(A, B), "2,6", 1e-9)
for p in (pt(1.3, 100), pt(1.3, 150), pt(1.3, 290)):
    approx(dist(O, p), "1,3", 1e-9)
# figure de l'exercice 1 : A, O, B alignés ; C, D, E sur le cercle ; CD ne passe pas par O
A = pt(1.2, 200); B = pt(1.2, 20)
approx(angle(O, A, B), "180", 1e-9)
C = pt(1.2, 110); D = pt(1.2, 330)
vrai("CD n'est pas un diamètre (110° et 330° non opposés)", abs((330 - 110) % 360 - 180) > 1)
# exercice 2 : tableau
calc("2*3,5", "7"); calc("9/2", "4,5"); calc("2*0,8", "1,6"); calc("12,6/2", "6,3"); calc("2*12,25", "24,5")
# figure des positions : rayon 1
approx(dist(O, (-0.3, 0.35)), "0,46", 0.01); vrai("F intérieur", dist(O, (-0.3, 0.35)) < 0.8)
approx(dist(O, pt(0.8, 60)), "0,8", 1e-12)
vrai("E extérieur", dist(O, (1.2, -0.3)) > 0.8)
# exercice 3
vrai("ex 3", [position(x, 4) for x in ("3", "4", "5,2", "4,1")] == ["intérieur", "sur", "extérieur", "extérieur"])
# exercice 4
calc("6/2", "3")
# évaluation formative
calc("2*2,6", "5,2")
calc("10/2", "5"); vrai("OM = 6 > 5 : extérieur", position(6, 5) == "extérieur")
# devoir
calc("2*2,5", "5")
vrai("corde EG de 3 cm possible (3 < 5)", nb(3) < 5)

# III. Tangente
ex(3)
A = pt(0.85, 40)
T1 = (A[0] + 0.85 * math.cos(math.radians(130)), A[1] + 0.85 * math.sin(math.radians(130)))
approx(angle(A, O, T1), "90", 1e-9)
# la tangente ne recoupe pas le cercle : distance de O à la droite = rayon
T2 = (A[0] - 0.85 * math.cos(math.radians(130)), A[1] - 0.85 * math.sin(math.radians(130)))
d = abs((T2[0] - T1[0]) * (T1[1] - O[1]) - (T1[0] - O[0]) * (T2[1] - T1[1])) / dist(T1, T2)
approx(d, "0,85", 1e-9)
# évaluation : AOB = 50°, OAB = 90°, OBA = 40°
Aa = (0, 0.9); Bb = (0.9 * math.tan(math.radians(50)), 0.9)
approx(angle(O, Bb, Aa), "50", 1e-9)
approx(angle(Aa, O, Bb), "90", 1e-9)
calc("180 - 90 - 50", "40")
approx(angle(Bb, O, Aa), "40", 1e-9)
sans_calcul(3, "tangentes aux extrémités d'un diamètre : parallèles (perpendiculaires à la même droite)")

# IV. Droite et cercle (figure réduite au tiers : r = 3 cm -> 1 ; OH = 2 ; 3 ; 4,5)
ex(4)
egal("OH1 réduit", nb("2/3"), "2/3"); approx(0.667, "2/3", 0.001)
calc("3/3", "1"); calc("4,5/3", "1,5")
H3 = pt(1.5, 135)
approx(dist(O, H3), "1,5", 1e-9)
vrai("ex : 2 ; 1 ; 0 points", [points_communs(x, 3) for x in ("2", "3", "4,5")] == [2, 1, 0])
vrai("routes : 3 km -> 2 points ; 5 km -> 0", [points_communs(x, 4) for x in ("3", "5")] == [2, 0])

# V. Synthèse, évaluation, soutien
ex(5)
calc("2*4,5", "9"); calc("7/2", "3,5")
vrai("4,9 ; 5 ; 5,1", [position(x, 5) for x in ("4,9", "5", "5,1")] == ["intérieur", "sur", "extérieur"])
vrai("1,5 ; 2,5 ; 3,2", [points_communs(x, "2,5") for x in ("1,5", "2,5", "3,2")] == [2, 1, 0])
vrai("oral : r = 3, OH = 2 -> 2 points", points_communs(2, 3) == 2)
calc("3,14*60", "188,4")
calc("2*3,14*30", "188,4")

sys.exit(fin("f17"))
