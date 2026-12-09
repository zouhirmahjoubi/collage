# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-18 : Prisme droit et cylindre
(fiches/f18.tex). Valeur approchée de pi utilisée dans la fiche : 3,14 (calculs exacts avec 3,14).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import math
import sys
from outils import *

PI = "3,14"


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


# I. Prisme droit : vocabulaire et patrons
ex(1)
# activité 1 : base à n côtés -> n + 2 faces, 2n sommets, 3n arêtes
for n, (f, s, a) in {4: (6, 8, 12), 3: (5, 6, 9), 6: (8, 12, 18), 5: (7, 10, 15)}.items():
    vrai(f"base à {n} côtés : {f} faces, {s} sommets, {a} arêtes", (n + 2, 2 * n, 3 * n) == (f, s, a))
    vrai(f"Euler (n = {n})", f + s - a == 2)
calc("5+2", "7"); calc("2*5", "10"); calc("3*5", "15")
# patron du cube : 6 carrés
vrai("patron du cube : 4 + 2 carrés", 4 + 2 == 6)
# patron du pavé 4 x 3 x 2 réduit au quart (unités du dessin = cm réels)
rects = [((2, 0), (6, 2)), ((2, 2), (6, 5)), ((2, 5), (6, 7)), ((2, 7), (6, 10)), ((0, 2), (2, 5)), ((6, 2), (8, 5))]
dims = sorted(tuple(sorted((abs(b[0] - a[0]), abs(b[1] - a[1])))) for a, b in rects)
vrai("six rectangles : 2 de 4x3, 2 de 4x2, 2 de 3x2", dims == sorted([(3, 4), (3, 4), (2, 4), (2, 4), (2, 3), (2, 3)]))
vrai("échelle 1/4 : 2,5 mm sur le dessin pour 1 cm", nb("2,5") * 4 == 10)
calc("6*3*3", "54")

# II. Aire latérale et volume d'un prisme droit
ex(2)
calc("3*6", "18"); calc("4*6", "24"); calc("5*6", "30"); calc("18+24+30", "72"); calc("(3+4+5)*6", "72")
vrai("triangle 3-4-5 rectangle", 3**2 + 4**2 == 5**2)
# patron du prisme : rectangles 3, 4, 5 de hauteur 6 ; triangles de côtés 4 (bord), 3, 5
tri = [(3, 6), (7, 6), (3, 9)]
approx(dist(tri[0], tri[1]), "4", 1e-12); approx(dist(tri[0], tri[2]), "3", 1e-12); approx(dist(tri[1], tri[2]), "5", 1e-12)
tri2 = [(3, 0), (7, 0), (3, -3)]
approx(dist(tri2[1], tri2[2]), "5", 1e-12)
calc("3*4/2", "6"); calc("72 + 2*6", "84")
# exercice d'application
calc("(3+4+5)*7", "84"); calc("84 + 2*6", "96")
calc("4*2,5", "10"); calc("10*6", "60"); calc("2,5*2,5", "6,25"); calc("60 + 2*6,25", "72,5")
# situation : réservoir
calc("2*(1+0,8)", "3,6"); calc("3,6*0,5", "1,8")
# activité 3
calc("10*10*10", "1000"); calc("5*3", "15"); calc("15*2", "30"); calc("4*2*3", "24")
# volumes
calc("6*4*2,5", "60"); calc("3*3*3", "27"); calc("6*4/2*10", "120"); calc("15,5*8", "124")
# conversions
calc("2,5*1000", "2500"); calc("750/1000", "0,75"); calc("3,2*1000", "3200"); calc("33*10", "330")
calc("1*0,8*0,5", "0,4"); calc("0,4*1000", "400")
# évaluation formative et devoir
calc("2,5*1,2*0,8", "2,4"); calc("2,4*1000", "2400")
calc("50*30*40", "60000"); calc("60000/1000", "60")

# III. Cylindre (pi = 3,14)
ex(3)
calc("15/3,14", "15/3,14"); approx("15/3,14", "4,78", 0.005); approx("15/3,14/2", "2,39", 0.005)
# figure du cylindre : rayon 0,6 ; hauteur 1,8 (pas de mesure affichée, lettres r et h seulement)
calc(f"2*{PI}*3", "18,84"); calc("18,84*5", "94,2"); calc(f"{PI}*3*3", "28,26"); calc("28,26*5", "141,3")
calc("18,84*10", "188,4"); calc("188,4 + 2*28,26", "244,92"); calc("28,26*10", "282,6")
# situation : citerne
calc(f"2*{PI}*0,5*1", "3,14"); calc(f"{PI}*0,5*0,5*1", "0,785"); calc("0,785*1000", "785")
vrai("785 L > 400 L", 785 > 400)
# évaluation formative : r = 4, h = 7
calc(f"2*{PI}*4*7", "175,84"); calc(f"{PI}*4*4", "50,24"); calc("175,84 + 2*50,24", "276,32"); calc("50,24*7", "351,68")
# devoir : boîte d = 8, h = 11
calc(f"{PI}*8*11", "276,32"); calc(f"{PI}*4*4*11", "552,64")

# IV. Synthèse, évaluation, soutien
ex(4)
calc("2*(5+4)", "18"); calc("18*3", "54"); calc("5*4", "20"); calc("54 + 2*20", "94"); calc("5*4*3", "60")
calc("1,2*1000", "1200"); calc("2500/1000", "2,5")
calc(f"2*{PI}*3*4", "75,36"); calc(f"{PI}*3*3*4", "113,04")
calc("6*5*5", "150"); calc("5*5*5", "125")
calc("2*2*2", "8"); calc("4*4*4", "64"); calc("64/8", "8")

sys.exit(fin("f18"))
