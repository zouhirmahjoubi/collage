# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-20 : La proportionnalité (fiches/f20.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
from outils import *

def quotients(l1, l2):
    return [nb(b) / nb(a) for a, b in zip(l1, l2)]

def proportionnel(l1, l2):
    q = quotients(l1, l2)
    return all(sp.simplify(x - q[0]) == 0 for x in q)

# I. Tableau, coefficient, graphique (situation des oranges)
ex(1)
calc("13,5/3", "4,5"); calc("2*13,5", "27"); calc("7*4,5", "31,5"); calc("45/4,5", "10"); calc("2*4,5", "9")
vrai("tableau des oranges proportionnel (k = 4,5)",
     proportionnel(["3", "6", "1", "7", "10"], ["13,5", "27", "4,5", "31,5", "45"]))
calc("27/6", "4,5"); calc("4,5/1", "4,5")
vrai("1;2;3 / 2;3;6 non proportionnel", not proportionnel(["1", "2", "3"], ["2", "3", "6"]))
vrai("T1 proportionnel", proportionnel(["2", "5", "8", "10"], ["7", "17,5", "28", "35"])); calc("7/2", "3,5")
vrai("T2 non proportionnel", not proportionnel(["3", "6", "10", "12"], ["9", "18", "25", "36"]))
calc("9/3", "3"); calc("25/10", "2,5")
vrai("T3 proportionnel", proportionnel(["4", "10", "15", "20"], ["2,4", "6", "9", "12"])); calc("2,4/4", "0,6")
calc("7+1,60*5", "15"); calc("7+1,60*10", "23"); vrai("23 != 2*15", 23 != 2 * 15)
for x, y in [("1", "4,5"), ("2", "9"), ("4", "18"), ("6", "27"), ("3", "13,5")]:
    egal(f"point ({x};{y}) sur y = 4,5x", nb(f"4,5*{x}"), y)
egal("droite tracée jusqu'à x = 6,5", nb("4,5*6,5"), "29,25")
for v, p in [("5", "60"), ("10", "120"), ("20", "240"), ("30", "360")]:
    calc(f"{v}*12", p)

# II. Quatrième proportionnelle
ex(2)
calc("20/4", "5"); calc("6*5", "30"); calc("6*20/4", "30")
calc("7*13,5/3", "31,5"); calc("7*13,5", "94,5"); calc("94,5/3", "31,5")
calc("10*6/4", "15"); calc("5*20/8", "12,5"); calc("14*9/21", "6")
vrai("a) 4/10 = 6/15", nb("4/10") == nb("6/15")); vrai("b) 8/5 = 20/12,5", nb("8/5") == nb("20/12,5"))
vrai("c) 21/14 = 9/6", nb("21/14") == nb("9/6"))
calc("10*450/6", "750"); calc("1050/(450/6)", "14")

# III. Pourcentage
ex(3)
calc("500*20/100", "100"); calc("500*10/100", "50")
calc("300*20/100", "60"); calc("300*0,2", "60"); calc("8/32*100", "25")
calc("80*15/100", "12"); calc("1240*5/100", "62"); calc("37*50/100", "18,5"); calc("64*12,5/100", "8")
calc("18/30*100", "60"); calc("360-171", "189"); calc("189/360*100", "52,5")
calc("480*25/100", "120"); calc("480-120", "360"); calc("350*30/100", "105"); calc("350-105", "245")
calc("90*10/100", "9"); calc("90+9", "99"); calc("480-25", "455")

# IV. Échelle
ex(4)
calc("200/100", "2"); calc("3*2", "6")
calc("4,5*200", "900"); calc("900/100", "9"); calc("12*100", "1200"); calc("1200/200", "6")
calc("7*200/100", "14")
calc("2000000/100000", "20")          # 2 000 000 cm = 20 km
calc("8*20", "160"); calc("50/20", "2,5")
calc("150*100000", "15000000"); calc("5/15000000", "1/3000000")

# V. Mouvement uniforme
ex(5)
calc("400/5", "80"); calc("480/6", "80"); calc("80*2", "160")
calc("30/60", "0,5"); calc("15/60", "0,25"); calc("45/60", "0,75"); calc("2+15/60", "2,25")
calc("240/3", "80"); calc("45/1,5", "30"); calc("90*2", "180"); calc("150/60", "2,5")
vrai("45/1,30 != 30 (erreur citée)", nb("45/1,30") != 30)
calc("90*2", "180"); calc("240-180", "60"); calc("60/60", "1")
egal("arrivée en minutes depuis minuit", 8 * 60 + 15 + 120 + 30 + 60, str(11 * 60 + 45))

# VI. Synthèse, évaluation, soutien
ex(6)
calc("70*10/100", "7"); calc("100/2", "50")
vrai("2;5;8 / 3;7,5;12 proportionnel", proportionnel(["2", "5", "8"], ["3", "7,5", "12"])); calc("3/2", "1,5")
calc("8*42,50/5", "68")
calc("260*15/100", "39"); calc("260-39", "221")
calc("16*50", "800"); calc("12*50", "600")            # cm -> 8 m et 6 m
calc("135/1,5", "90")
calc("2*4,5", "9"); calc("5*4,5", "22,5"); calc("72/4,5", "16")
calc("400+400*10/100", "440"); calc("440-440*10/100", "396")

sys.exit(fin("f20"))
