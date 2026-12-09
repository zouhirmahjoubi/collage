# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-21 : Statistiques (fiches/f21.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, III = 3)."""
import sys
from collections import Counter
from fractions import Fraction as F
from outils import *


def effectifs(serie, valeurs):
    c = Counter(serie)
    assert set(c) <= set(valeurs), (set(c), valeurs)
    return [c[v] for v in valeurs]


def liste(desc, valeurs, attendus):
    valeurs, attendus = list(valeurs), list(attendus)
    vrai(desc + " : même nombre de valeurs", len(valeurs) == len(attendus))
    for i, (v, a) in enumerate(zip(valeurs, attendus)):
        egal(f"{desc} [{i + 1}]", v, a)


def angles(effs, total_angle=360):
    n = sum(effs)
    return [F(e, n) * total_angle for e in effs]


# I. Vocabulaire, effectif, fréquence
ex(1)
livres = [2, 0, 1, 3, 1, 2, 0, 1, 4, 2, 1, 1, 3, 0, 2, 1, 2, 1, 0, 3]
egal("situation : 20 réponses", len(livres), 20)
liste("situation : effectifs 0..4", effectifs(livres, range(5)), [4, 7, 5, 3, 1])
calc("4 + 7 + 5 + 3 + 1", "20")
calc("5 + 3 + 1", "9")                                   # au moins deux livres
calc("4/20", "1/5"); calc("4/20", "0,2"); calc("0,2*100", "20")
# exemple du cours : frères et soeurs (25 élèves)
fs = [1, 7, 8, 8, 1]
calc("1 + 7 + 8 + 8 + 1", "25")
liste("pourcentages frères et soeurs", [F(e, 25) * 100 for e in fs], [4, 28, 32, 32, 4])
calc("7/25*100", "28")
egal("somme des pourcentages", sum(F(e, 25) * 100 for e in fs), 100)
# application : buts de l'équipe de Fatima (série du cours)
buts = [0, 1, 3, 5, 2, 2, 0, 1, 2, 4, 3, 1, 1, 0, 5, 3, 1, 0, 0, 2]
egal("buts : effectif total", len(buts), 20)
egal("buts : nombre de valeurs", len(set(buts)), 6)
liste("buts : effectifs 0..5", effectifs(buts, range(6)), [5, 5, 4, 3, 1, 2])
liste("buts : fréquences", [F(e, 20) for e in [5, 5, 4, 3, 1, 2]],
     [nb("0,25"), nb("0,25"), nb("0,2"), nb("0,15"), nb("0,05"), nb("0,1")])
calc("2/20", "0,1"); calc("0,1*100", "10")
# devoir : fruits (30 élèves)
calc("6 + 9 + 12 + 3", "30")
liste("fruits : fréquences", [F(e, 30) for e in (6, 9, 12, 3)], [nb("0,2"), nb("0,3"), nb("0,4"), nb("0,1")])
liste("fruits : pourcentages", [F(e, 30) * 100 for e in (6, 9, 12, 3)], [20, 30, 40, 10])

# II. Représentations
ex(2)
transport = [25, 145, 35, 95]
egal("transport : total", sum(transport), 300)
liste("transport : hauteurs (1 cm pour 25)", [F(e, 25) for e in transport], [1, nb("5,8"), nb("1,4"), nb("3,8")])
calc("(25 + 145 + 35 + 95)/25", "12")
# figure réduite de moitié : y = 0,2 mm par élève, donc hauteur dessinée = effectif x 0,2 mm = moitié de effectif/25 cm
liste("figure transport : hauteurs dessinées (mm)", [e * nb("0,2") for e in transport], [F(e, 25) * 10 / 2 for e in transport])
bars = [(2, 25), (12, 145), (22, 35), (32, 95)]          # (x de départ, hauteur) dans la figure
vrai("figure transport : hauteurs dessinées = effectifs", [h for _, h in bars] == transport)
vrai("figure transport : barres de même largeur (6) et sans chevauchement", all(b[0] - a[0] > 6 for a, b in zip(bars, bars[1:])))
vrai("figure transport : axe jusqu'à 168 > 145", 168 > max(transport))
vrai("figure transport : largeur <= 45 mm (41 x 0,92 mm + étiquettes)", 41 * 0.92 + 5 <= 45)
# exemple options sport : 1 mm pour 2 élèves (x = 0,5 mm)
sport = {"Basket": 58, "Footing": 32, "Handball": 26, "Football": 40, "Escalade": 45, "Step": 25}
egal("sport : longueur basket (mm)", F(58, 2), 29)
liste("figure sport : longueurs (mm) = effectif x 0,5", [v * nb("0,5") for v in sport.values()], [F(v, 2) for v in sport.values()])
vrai("figure sport : axe jusqu'à 66 > 58", 66 > max(sport.values()))
# exemple cinéma : 100 % -> 360°
pct = [50, 15, 20, 10, 5]
egal("cinéma : somme des %", sum(pct), 100)
calc("360/100", "3,6")
liste("cinéma : angles", [F(p * 360, 100) for p in pct], [180, 54, 72, 36, 18])
# figure : secteurs 90->270->324->396->432->450
bornes = [90, 270, 324, 396, 432, 450]
liste("figure cinéma : angles des secteurs", [b - a for a, b in zip(bornes, bornes[1:])], [180, 54, 72, 36, 18])
calc("25*3,6", "90")
# application : angles du transport
calc("360/300", "1,2")
liste("transport : angles", angles(transport), [30, 174, 42, 114])
liste("transport : angles via 1,2°", [e * nb("1,2") for e in transport], [30, 174, 42, 114])
egal("transport : somme", sum(angles(transport)), 360)
liste("transport : semi-circulaire", angles(transport, 180), [15, 87, 21, 57])
egal("transport : somme semi", sum(angles(transport, 180)), 180)
# exemple bâtons : notes sur 5 (figure : x = note, y = effectif)
notes = {1: 2, 2: 4, 3: 3, 4: 7, 5: 8}
egal("notes : effectif total", sum(notes.values()), 24)
vrai("figure bâtons : grille jusqu'à 8 = effectif maximal", max(notes.values()) == 8)
vrai("figure bâtons : largeur 5,9 x 6 mm + étiquettes <= 45 mm", 5.9 * 6 + 6 <= 45)
liste("retour situation : hauteurs", effectifs(livres, range(5)), [4, 7, 5, 3, 1])
# application : dé
de = [4, 2, 6, 1, 4, 3, 2, 4, 6, 5, 3, 4, 2, 6, 1, 4, 2, 3, 6, 5]
egal("dé : 20 lancers", len(de), 20)
liste("dé : effectifs", effectifs(de, range(1, 7)), [2, 4, 3, 5, 2, 4])
calc("5/20", "0,25"); calc("0,25*100", "25")
# évaluation formative : 24 élèves
sports = [6, 8, 4, 6]
egal("sports : total", sum(sports), 24)
calc("360/24", "15")
liste("sports : angles", angles(sports), [90, 120, 60, 90])
egal("sports : somme", sum(angles(sports)), 360)
# devoir : fleuriste, semi-circulaire
fleurs = [18, 10, 8, 4]
egal("fleurs : total", sum(fleurs), 40)
calc("180/40", "4,5")
liste("fleurs : angles semi", angles(fleurs, 180), [81, 45, 36, 18])
egal("fleurs : somme", sum(angles(fleurs, 180)), 180)

# III. Synthèse, évaluation, soutien
ex(3)
calc("3/12*100", "25")
pointures = [38, 37, 39, 38, 36, 38, 40, 37, 38, 39, 37, 38, 38, 40, 39, 37, 36, 38, 39, 37, 38, 40, 39, 38, 37]
egal("pointures : 25 élèves", len(pointures), 25)
liste("pointures : effectifs 36..40", effectifs(pointures, range(36, 41)), [2, 6, 9, 5, 3])
calc("9/25*100", "36")
couleurs = [9, 12, 6, 3]
egal("couleurs : total", sum(couleurs), 30)
calc("360/30", "12")
liste("couleurs : angles", angles(couleurs), [108, 144, 72, 36])
egal("couleurs : somme", sum(angles(couleurs)), 360)
# soutien
velo = [5, 3, 2]
egal("soutien : total", sum(velo), 10)
liste("soutien : pourcentages", [F(e, 10) * 100 for e in velo], [50, 30, 20])
calc("360/10", "36")
liste("soutien : angles", angles(velo), [180, 108, 72])
# approfondissement
calc("144/12", "12")
calc("360/12", "30")

sys.exit(fin("f21"))
