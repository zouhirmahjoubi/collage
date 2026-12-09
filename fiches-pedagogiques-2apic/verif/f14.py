# -*- coding: utf-8 -*-
"""Vérification exacte des calculs, graphiques et réponses de la fiche S2-14 : Proportionnalité
(fiches/f14.tex). Les numéros ex() suivent les parties de la fiche (I = 1, ..., VI = 6)."""
import sys
import sympy as sp
from outils import *


def quotients(xs, ys):
    return [nb(y) / nb(x) for x, y in zip(xs, ys)]


def proportionnel(xs, ys):
    q = quotients(xs, ys)
    return all(sp.simplify(v - q[0]) == 0 for v in q)


def aligne_origine(points):
    """Tous les points (x ; y), x non nul, ont le même quotient y/x."""
    return proportionnel([p[0] for p in points], [p[1] for p in points])


# Situation-problème (réponses données dans les parties III, IV, V)
ex(0)
calc("36 / 0,5", "72"); calc("72 / 1", "72"); calc("72 × 2,5", "180")
calc("8 × 2000000", "16000000"); egal("16 000 000 cm en km", nb("16000000") / 100000, "160")
calc("3200 × (1 - 15/100)", "2720")

# I. Tableau de proportionnalité, quatrième proportionnelle
ex(1)
calc("3 × 12", "36"); calc("0,5 × 12", "6"); calc("2,5 × 12", "30")
vrai("huile proportionnelle, k = 70", proportionnel([2, 3, 5, "0,5"], [140, 210, 350, 35])
     and quotients([2], [140])[0] == 70)
egal("taxi 11/2", nb("11/2"), "5,5"); egal("taxi 17/4", nb("17/4"), "4,25")
approx("23/6", "3,83", 0.005)
vrai("taxi non proportionnel", not proportionnel([2, 4, 6], [11, 17, 23]))
vrai("taxi : prix = 5 + 3 × distance", all(5 + 3 * d == p for d, p in [(2, 11), (4, 17), (6, 23)]))
# exercice d'application
vrai("a) proportionnel", proportionnel([4, 6, 10], [10, 15, 25])); egal("a) k", nb("10/4"), "2,5")
vrai("b) non proportionnel", not proportionnel([3, 5, 8], ["7,5", "12,5", "19,2"]))
egal("b) q1", nb("7,5/3"), "2,5"); egal("b) q2", nb("12,5/5"), "2,5"); egal("b) q3", nb("19,2/8"), "2,4")
vrai("c) proportionnel", proportionnel([-2, 3, "-0,5"], ["1,2", "-1,8", "0,3"])); egal("c) k", nb("1,2/(-2)"), "-0,6")
vrai("d) proportionnel", proportionnel([6, 9, 15], [4, 6, 10])); egal("d) k", nb("4/6"), "2/3")
# produit en croix
calc("34 × 600 / 400", "51"); calc("34 + 17", "51"); calc("34 / 2", "17")
solution("400x = 34 × 600", "51")
calc("7,5 × 8 / 3", "20"); vrai("1) produits en croix", 3 * 20 == nb("7,5") * 8)
calc("12 × 27 / 18", "18"); vrai("2) produits en croix", 12 * 27 == 18 * 18)
calc("450 × 10 / 6", "750"); calc("5 × 76,5 / 42,5", "9")
calc("17,5 / 2,5", "7"); calc("4 × 7", "28"); calc("49 / 7", "7")

# II. Représentation graphique
ex(2)
huile = [(nb("0,5"), 35), (2, 140), (3, 210), (5, 350)]
vrai("points huile alignés avec O", aligne_origine(huile))
# figure : abscisse = volume, ordonnée TikZ = prix / 70 ; points dessinés en (x, x)
vrai("figure huile : y_TikZ = prix/70 = x", all(nb(p) / 70 == nb(v) for v, p in huile))
vrai("graduations 70..350", [70 * k for k in range(1, 6)] == [70, 140, 210, 280, 350])
vrai("taxi : droite y = 3x + 5 coupe l'axe des ordonnées en (0 ; 5)", 3 * 0 + 5 == 5)
vrai("taxi : points alignés", (17 - 11) * (6 - 4) == (23 - 17) * (4 - 2))
# sardines : droite de O à (5,5 ; 8,25), ordonnée TikZ = prix / 10
k = nb(15)
vrai("figure sardines : 8,25 × 10 = 15 × 5,5", nb("8,25") * 10 == k * nb("5,5"))
egal("prix 2 kg", 2 * k, "30"); egal("prix 3 kg", 3 * k, "45"); egal("masse 75 dh", 75 / k, "5")
calc("30 / 2", "15")
vrai("graduations ordonnées 10..80 couvrent 75", 75 <= 80)
# évaluation formative : A passe par O, B non, C courbe
vrai("A : droite par O (0,0)-(6 ; 4,5)", aligne_origine([(6, nb("4,5")), (2, nb("1,5"))]))
vrai("B : ordonnée à l'origine 1,5 non nulle", nb("1,5") != 0)
vrai("C : points (1 ; 0,5), (2 ; 2), (3 ; 4,5) non alignés avec O",
     not aligne_origine([(1, nb("0,5")), (2, 2), (3, nb("4,5"))]))
vrai("C : points sur y = x²/2", all(nb(y) == nb(x) ** 2 / 2 for x, y in [(1, "0,5"), (2, 2), (3, "4,5")]))
vrai("tableau 2) proportionnel, k = 1,5", proportionnel([1, 2, 4], ["1,5", 3, 6]) and nb("1,5") == 3 / nb(2))
vrai("robinet", [12 * t for t in (1, 2, 5, 10)] == [12, 24, 60, 120]); calc("90 / 12", "7,5")

# III. Vitesse moyenne
ex(3)
vrai("car : quotients égaux à 72", proportionnel(["0,5", 1], [36, 72]))
calc("72 × 0,25", "18"); calc("15/60", "0,25"); calc("1 + 12/60", "1,2")
calc("72000 / 3600", "20"); calc("0,75 × 60", "45")
calc("45 / 1,5", "30"); calc("160 × 2,25", "360"); calc("2 + 15/60", "2,25")
calc("2 / 5", "0,4"); calc("0,4 × 60", "24"); calc("300 / 10", "30"); calc("30 × 3600 / 1000", "108")
calc("255 / 3", "85"); calc("1 + 24/60", "1,4"); calc("85 × 1,4", "119")
vrai("erreurs citées : 45/1,3 ≠ 30 et 160 × 2,15 ≠ 360", nb("45/1,3") != 30 and nb("160*2,15") != 360)

# IV. Pourcentages
ex(4)
calc("400 × 20/100", "80"); calc("400 - 80", "320"); calc("14 × 100 / 35", "40")
calc("400 × (1 - 0,2)", "320"); calc("1 - 30/100", "0,7")
calc("260 × 0,35", "91"); calc("378 / 840", "0,45"); calc("1200 × 1,08", "1296")
calc("3200 × 0,85", "2720"); calc("135 / 0,75", "180"); calc("135 + 135 × 25/100", "168,75")
calc("1500 × 1,1", "1650"); calc("1650 × 0,9", "1485"); calc("1500 - 1485", "15")

# V. Échelles
ex(5)
calc("16 / 800", "1/50"); calc("12 / 600", "1/50")
calc("5,2 × 100", "520"); calc("4 × 100", "400")
egal("105 m à 1/1000 (cm)", nb(105) * 100 / 1000, "10,5"); egal("68 m à 1/1000 (cm)", nb(68) * 100 / 1000, "6,8")
calc("8,8 / 4400", "1/500"); calc("42 / 6", "7")
calc("4 × 25000", "100000"); egal("100 000 cm en km", nb(100000) / 100000, "1")

# VI. Synthèse, évaluation, soutien
ex(6)
calc("50/100 × 86", "43"); calc("90 / 1,5", "60")
vrai("évaluation 1) proportionnel", proportionnel([2, 5, 7], [9, "22,5", "31,5"])); calc("9 / 2", "4,5"); calc("12 × 4,5", "54")
vrai("évaluation 2) non alignés", not aligne_origine([(2, 5), (4, 10), (6, 14)]))
calc("5/2", "2,5"); calc("10/4", "2,5"); vrai("14/6 ≠ 2,5", nb("14/6") != nb("2,5"))
calc("2 + 20/60", "7/3"); calc("210 × 3/7", "90"); calc("90 × 40/60", "60")
calc("250 × 0,7", "175"); calc("27 / 36", "0,75")
calc("6,4 × 250000", "1600000"); egal("1 600 000 cm en km", nb(1600000) / 100000, "16")
calc("6 / 1200", "1/200")
calc("24 / 3", "8"); calc("40 / 8", "5"); calc("7 × 8", "56")
calc("60/60 + 60/30", "3"); calc("120 / 3", "40")

sys.exit(fin("f14"))
