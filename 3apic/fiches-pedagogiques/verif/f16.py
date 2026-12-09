# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-7 : Statistiques (fiches/f16.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...).
Les diagrammes TikZ sont contrôlés : hauteurs des bâtons et des rectangles = effectifs."""
import sys
from collections import Counter
from fractions import Fraction as Fr
from pathlib import Path
from outils import *

TEX = (Path(__file__).resolve().parent.parent / "fiches" / "f16.tex").read_text(encoding="utf-8")


def cumules(eff):
    s, out = 0, []
    for n in eff:
        s += n
        out.append(s)
    return out


def moyenne(val, eff):
    return Fr(sum(Fr(v) * n for v, n in zip(val, eff)), sum(eff))


def mediane(val, eff):
    serie = [v for v, n in zip(val, eff) for _ in range(n)]
    N = len(serie)
    serie = sorted(serie)
    if N % 2:
        return Fr(serie[N // 2])
    return (Fr(serie[N // 2 - 1]) + Fr(serie[N // 2])) / 2


def med_liste(liste):
    return mediane(sorted(liste), [1] * len(liste))


def liste(eff_str):
    return [int(x) for x in eff_str.split(",")]


def dans_tex(fragment):
    vrai(f"« {fragment} » présent dans f16.tex", fragment in TEX)


# I. Situation et vocabulaire
ex(1)
BRUT = "2, 1, 3, 0, 2, 4, 2, 1, 5, 2, 3, 0, 1, 2, 4, 3, 2, 1, 0, 2, 5, 3, 2, 4, 1"
dans_tex(BRUT)
c = Counter(int(v) for v in BRUT.split(","))
LV, LE = [0, 1, 2, 3, 4, 5], [3, 5, 8, 4, 3, 2]
vrai("dépouillement de la liste brute", [c[v] for v in LV] == LE and sum(c.values()) == 25)
egal("effectif total", sum(LE), "25")
egal("mode livres", max(LV, key=lambda v: LE[LV.index(v)]), "2")
egal("au plus 2 livres", 3 + 5 + 8, "16"); calc("16/25*100", "64")
egal("au moins 4 livres", 3 + 2, "5")
for n, p in zip(LE, ["12", "20", "32", "16", "12", "8"]):
    calc(f"{n}/25*100", p)
calc("3/25", "0,12"); calc("12+20+32+16+12+8", "100")

# II. Effectifs cumulés, fréquences, diagrammes
ex(2)
vrai("effectifs cumulés livres 3, 8, 16, 20, 23, 25", cumules(LE) == [3, 8, 16, 20, 23, 25])
vrai("fréquences cumulées livres", [Fr(x * 100, 25) for x in cumules(LE)] == [12, 32, 64, 80, 92, 100])
dans_tex(r"\foreach \v/\n in {0/3,1/5,2/8,3/4,4/3,5/2}")
calc("20/25*100", "80")
NV, NE = [4, 5, 6, 7, 8], [2, 3, 5, 6, 4]
egal("effectif notes", sum(NE), "20")
vrai("effectifs cumulés notes", cumules(NE) == [2, 5, 10, 16, 20])
vrai("fréquences notes", [Fr(n * 100, 20) for n in NE] == [10, 15, 25, 30, 20])
vrai("fréquences cumulées notes", [Fr(n * 100, 20) for n in cumules(NE)] == [10, 25, 50, 80, 100])
TC, TE = [Fr(305, 2), Fr(315, 2), Fr(325, 2), Fr(335, 2), Fr(345, 2)], [6, 10, 14, 7, 3]
egal("effectif tailles", sum(TE), "40")
vrai("effectifs cumulés tailles", cumules(TE) == [6, 16, 30, 37, 40])
vrai("fréquences tailles 15 ; 25 ; 35 ; 17,5 ; 7,5", [Fr(n * 100, 40) for n in TE] ==
     [nb("15"), nb("25"), nb("35"), nb("17,5"), nb("7,5")])
dans_tex(r"\foreach \a/\n in {0/6,5/10,10/14,15/7,20/3}")
egal("moins de 160 cm", 6 + 10, "16")

# III. Mode, moyenne, médiane
ex(3)
calc("0*3+1*5+2*8+3*4+4*3+5*2", "55"); calc("55/25", "2,2")
egal("moyenne livres", moyenne(LV, LE), "2,2")
egal("médiane livres (rang 13)", mediane(LV, LE), "2")
egal("mode notes", NV[NE.index(max(NE))], "7")
vrai("classe modale [160;165[", TE.index(max(TE)) == 2)
c2 = Counter([3, 5, 5, 7, 7, 9]); vrai("3,5,5,7,7,9 : deux modes 5 et 7", sorted(v for v in c2 if c2[v] == 2) == [5, 7])
calc("(155+160)/2", "157,5")
for cc, a in zip(TC, [150, 155, 160, 165, 170]):
    egal(f"centre [{a};{a+5}[", Fr(2 * a + 5, 2), cc)
calc("152,5*6 + 157,5*10 + 162,5*14 + 167,5*7 + 172,5*3", "6455")
egal("moyenne tailles", moyenne(TC, TE), "161,375"); calc("6455/40", "161,375")
calc("0,1*4 + 0,15*5 + 0,25*6 + 0,3*7 + 0,2*8", "6,35")
egal("moyenne notes", moyenne(NV, NE), "6,35"); calc("(8+15+30+42+32)/20", "127/20"); calc("127/20", "6,35")
calc("(12+15+9+14+10)/5", "12")
egal("médiane 3,5,8,9,12", med_liste([3, 5, 8, 9, 12]), "8")
egal("médiane 4,7,10,11,13,15", med_liste([4, 7, 10, 11, 13, 15]), "10,5")
egal("médiane notes (rangs 10 et 11)", mediane(NV, NE), "6,5")
egal("médiane 2,9,4,7,5", med_liste([2, 9, 4, 7, 5]), "5")
egal("médiane 12,7,15,9,10,14,8", med_liste([12, 7, 15, 9, 10, 14, 8]), "10")
vrai("série rangée 7,8,9,10,12,14,15", sorted([12, 7, 15, 9, 10, 14, 8]) == [7, 8, 9, 10, 12, 14, 15])

# IV. Dispersion
ex(4)
egal("moyenne groupe A", Fr(9 + 10 + 10 + 11, 4), "10"); egal("moyenne groupe B", Fr(4 + 8 + 12 + 16, 4), "10")
calc("16 - 4", "12"); calc("11 - 9", "2")
calc("5 - 0", "5"); calc("8 - 4", "4"); calc("175 - 150", "25"); calc("12 - 3", "9")
T = [18, 21, 19, 23, 20, 22, 17]
egal("somme températures", sum(T), "140"); egal("moyenne températures", Fr(sum(T), 7), "20")
egal("médiane températures", med_liste(T), "20"); egal("étendue températures", max(T) - min(T), "6")

# V. Évaluation et soutien
ex(5)
BV, BE = [0, 1, 2, 3, 4], [4, 6, 5, 3, 2]
egal("effectif buts", sum(BE), "20")
vrai("effectifs cumulés buts", cumules(BE) == [4, 10, 15, 18, 20])
vrai("fréquences buts", [Fr(n * 100, 20) for n in BE] == [20, 30, 25, 15, 10])
egal("mode buts", BV[BE.index(max(BE))], "1")
egal("moyenne buts", moyenne(BV, BE), "33/20"); calc("33/20", "1,65")
egal("médiane buts", mediane(BV, BE), "1,5")
egal("étendue buts", max(BV) - min(BV), "4")
vrai("barème sur 10", 1 + 3 + 1 + 2 + 2 + 1 == 10)
S = [5, 8, 8, 10, 14]
egal("moyenne soutien", Fr(sum(S), 5), "9"); egal("médiane soutien", med_liste(S), "8")
egal("étendue soutien", max(S) - min(S), "9"); vrai("mode soutien 8", Counter(S).most_common(1)[0][0] == 8)
calc("5*13 - 4*12", "17")
egal("rang médian N = 31", Fr(31 + 1, 2), "16")

sys.exit(fin("f16"))
