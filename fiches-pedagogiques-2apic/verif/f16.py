# -*- coding: utf-8 -*-
"""Vérification exacte des calculs, graphiques et réponses de la fiche S2-16 : Statistiques
(fiches/f16.tex). Les numéros ex() suivent les parties de la fiche (I = 1, ..., IV = 4)."""
import sys
import math
from collections import Counter
from itertools import accumulate
import sympy as sp
from outils import *


def moyenne(valeurs, effectifs):
    return sum(nb(v) * n for v, n in zip(valeurs, effectifs)) / sum(effectifs)


def cumules(effectifs):
    return list(accumulate(effectifs))


# Situation-problème : frères et sœurs de 40 élèves
V = [0, 1, 2, 3, 4, 5]
E = [4, 8, 12, 8, 6, 2]
N = sum(E)

# I. Effectifs, fréquences, effectifs cumulés
ex(1)
egal("effectif total", N, "40"); calc("4+8+12+8+6+2", "40")
brut = "P B P V P C B P V B P P B V P C B P V B".split()
c = Counter(brut)
vrai("dépouillement P 8, B 6, V 4, C 2 (20)", (c["P"], c["B"], c["V"], c["C"], len(brut)) == (8, 6, 4, 2, 20))
calc("8/20", "0,4")
freq = [sp.Rational(n, N) for n in E]
for f, att in zip(freq, ["0,1", "0,2", "0,3", "0,2", "0,15", "0,05"]):
    egal("fréquence", f, att)
vrai("pourcentages 10 20 30 20 15 5", [f * 100 for f in freq] == [10, 20, 30, 20, 15, 5])
egal("somme des fréquences", sum(freq), "1")
calc("4+8+12", "24"); calc("24+8", "32")
vrai("effectifs cumulés 4 12 24 32 38 40", cumules(E) == [4, 12, 24, 32, 38, 40])
vrai("fréquences cumulées 0,1 0,3 0,6 0,8 0,95 1",
     [sp.Rational(k, N) for k in cumules(E)] == [nb(x) for x in ["0,1", "0,3", "0,6", "0,8", "0,95", "1"]])
egal("au plus 2 frères et sœurs (%)", sp.Rational(24, 40) * 100, "60")
calc("20 - 10", "10")
# durées de trajet
T = [5, 12, 18, 25, 8, 14, 33, 21, 16, 27, 11, 38, 19, 24, 9, 15, 29, 13, 22, 17]
vrai("20 durées", len(T) == 20)
cl = [sum(1 for t in T if a <= t < a + 10) for a in (0, 10, 20, 30)]
vrai("effectifs des classes 3 9 6 2", cl == [3, 9, 6, 2])
vrai("cumulés 3 12 18 20", cumules(cl) == [3, 12, 18, 20])
vrai("fréquences cumulées 0,15 0,6 0,9 1",
     [sp.Rational(k, 20) for k in cumules(cl)] == [nb(x) for x in ["0,15", "0,6", "0,9", "1"]])
egal("moins de 20 min (%)", sp.Rational(12, 20) * 100, "60")
vrai("20 min est dans la classe 20 ≤ t < 30", 20 <= 20 < 30)

# II. Moyenne arithmétique
ex(2)
calc("12+15+9+16", "52"); calc("52/4", "13")
calc("0×4+1×8+2×12+3×8+4×6+5×2", "90"); calc("90/40", "2,25")
egal("moyenne situation", moyenne(V, E), "2,25")
calc("(5×3+15×9+25×6+35×2)/20", "18,5"); calc("5×3+15×9+25×6+35×2", "370")
egal("moyenne exacte des durées", sp.Rational(sum(T), 20), "18,8"); egal("somme des durées", sum(T), "376")
egal("centre de 20 ≤ t < 30", sp.Rational(20 + 30, 2), "25")
calc("(-2+0+3-1+4+5+5)/7", "2"); calc("-2+0+3-1+4+5+5", "14")
notes, eff = [8, 10, 12, 14, 16], [4, 5, 8, 5, 3]
egal("N notes", sum(eff), "25"); egal("somme des produits", sum(a * b for a, b in zip(notes, eff)), "296")
egal("moyenne des notes", moyenne(notes, eff), "11,84"); calc("296/25", "11,84")
egal("notes ≥ 12 (%)", sp.Rational(8 + 5 + 3, 25) * 100, "64"); calc("16/25", "0,64")
vrai("tailles : N = 25", 4 + 13 + 8 == 25)
calc("145×4+155×13+165×8", "3915"); calc("3915/25", "156,6")
calc("4×12", "48"); calc("11+14+8", "33"); calc("48-33", "15")
vrai("moyenne entre min et max (notes)", 8 <= moyenne(notes, eff) <= 16)

# III. Représentations graphiques
ex(3)
# bâtons : x = valeur, hauteur TikZ = effectif (y = 1,8 mm par élève)
batons = {0: 4, 1: 8, 2: 12, 3: 8, 4: 6, 5: 2}
vrai("bâtons = tableau de la situation", [batons[v] for v in V] == E)
vrai("axe des ordonnées (13,8) au-dessus du plus haut bâton", max(E) < nb("13,8"))
egal("largeur du diagramme en bâtons (mm)", (nb("5,9") + nb("0,5")) * nb("5,6") + 0, "35,84")
# histogramme : rectangles [a ; a+10] de hauteur l'effectif
hist = {0: 3, 10: 9, 20: 6, 30: 2}
vrai("histogramme = effectifs des classes", list(hist.values()) == cl)
vrai("rectangles accolés", all(a + 10 in hist or a + 10 == 40 for a in hist))
egal("largeur de l'histogramme (mm)", 45 * nb("0,85"), "38,25")
# diagramme circulaire transport
ang = {k: sp.Rational(n, 20) * 360 for k, n in [("P", 8), ("B", 6), ("V", 4), ("C", 2)]}
vrai("angles 144 108 72 36", (ang["P"], ang["B"], ang["V"], ang["C"]) == (144, 108, 72, 36))
egal("total des angles", sum(ang.values()), "360")
bornes = [0, 144, 252, 324, 360]
vrai("bornes cumulées des secteurs", list(accumulate([0, 144, 108, 72, 36])) == bornes)
R = 1.5
for a, (x, y) in zip([144, 252, 324], [(-1.2135, 0.8817), (-0.4635, -1.4266), (1.2135, -0.8817)]):
    vrai(f"point du cercle à {a}°", abs(R * math.cos(math.radians(a)) - x) < 1e-3 and abs(R * math.sin(math.radians(a)) - y) < 1e-3)
for m, (x, y) in zip([72, 198, 288], [(0.287, 0.884), (-0.884, -0.287), (0.287, -0.884)]):
    vrai(f"étiquette au milieu du secteur ({m}°)", abs(0.62 * R * math.cos(math.radians(m)) - x) < 2e-3
         and abs(0.62 * R * math.sin(math.radians(m)) - y) < 2e-3)
vrai("trait de l'étiquette Voiture dans le secteur 324°..360°",
     abs(math.degrees(math.atan2(-0.386, 1.188)) % 360 - 342) < 0.5)
egal("fréquence pour 90°", sp.Rational(90, 360), "0,25")
sport = [15, 6, 5, 4]
vrai("sport : N = 30", sum(sport) == 30)
vrai("angles sport 180 72 60 48", [sp.Rational(n, 30) * 360 for n in sport] == [180, 72, 60, 48])
egal("total sport", sum(sp.Rational(n, 30) * 360 for n in sport), "360")
egal("180° = moitié", sp.Rational(180, 360), "1/2")

# IV. Synthèse, évaluation, soutien
ex(4)
calc("5/20", "0,25"); calc("25/100 × 360", "90")
P, EP = [36, 37, 38, 39, 40], [3, 5, 8, 6, 3]
egal("N pointures", sum(EP), "25")
vrai("fréquences 12 20 32 24 12 %", [sp.Rational(n, 25) * 100 for n in EP] == [12, 20, 32, 24, 12])
vrai("cumulés 3 8 16 22 25", cumules(EP) == [3, 8, 16, 22, 25])
egal("pointure ≤ 38 (%)", sp.Rational(16, 25) * 100, "64")
egal("somme des produits", sum(a * b for a, b in zip(P, EP)), "951")
egal("pointure moyenne", moyenne(P, EP), "38,04")
club = [18, 24, 30]
vrai("club : N = 72", sum(club) == 72)
vrai("angles club 90 120 150", [sp.Rational(n, 72) * 360 for n in club] == [90, 120, 150])
S = [7, 9, 12, 10, 12, 9, 15, 12]
cs = Counter(S)
vrai("soutien : effectifs 1 2 1 3 1", [cs[v] for v in (7, 9, 10, 12, 15)] == [1, 2, 1, 3, 1])
vrai("soutien : cumulés 1 3 4 7 8", cumules([1, 2, 1, 3, 1]) == [1, 3, 4, 7, 8])
egal("soutien : somme", sum(S), "86"); calc("86/8", "10,75")
calc("(24×11+16×13,5)/40", "12"); calc("24×11", "264"); calc("16×13,5", "216"); calc("(11+13,5)/2", "12,25")

sys.exit(fin("f16"))
