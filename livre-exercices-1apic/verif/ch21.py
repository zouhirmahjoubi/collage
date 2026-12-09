# -*- coding: utf-8 -*-
"""Vérification du chapitre 21 : statistiques."""
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403


def angles(effectifs, total_angle=360):
    n = sum(effectifs)
    return [F(e, n) * total_angle for e in effectifs]


def bornes(angs, depart=0, sens=1):
    """Bornes successives des secteurs telles qu'écrites dans le TikZ."""
    b = [depart]
    for a in angs:
        b.append(b[-1] + sens * a)
    return b


ex(1)
sans_calcul(1, "vocabulaire : population, individu, caractère")

ex(2)
serie = [int(v) for v in "2 1 3 0 2 2 1 4 2 3 1 2 0 3 2 1 2 5 1 3".split()]
c = Counter(serie)
vrai("20 valeurs", len(serie) == 20)
for v, e in [(0, 2), (1, 5), (2, 7), (3, 4), (4, 1), (5, 1)]:
    egal(f"effectif de {v}", c[v], str(e))
calc("2 + 5 + 7 + 4 + 1 + 1", "20"); calc("4 + 1 + 1", "6")

ex(3)
for e, d, p in [(6, "0,2", 20), (9, "0,3", 30), (12, "0,4", 40), (3, "0,1", 10)]:
    calc(f"{e}/30", d); calc(f"{e}/30 × 100", str(p))
calc("0,2 + 0,3 + 0,4 + 0,1", "1")

ex(4)
eff = [3, 6, 8, 5, 2, 1]
egal("total", sum(eff), "25"); calc("8/25 × 100", "32"); calc("5 + 2 + 1", "8")
egal("buts", sum(v * e for v, e in enumerate(eff)), "50")
vrai("hauteurs des bâtons = effectif/2 (max 4 ≤ 4,5)", max(eff) / 2 <= 4.5)

ex(5)
eff = [14, 5, 8, 3]
egal("total", sum(eff), "30"); approx("14/30 × 100", "46,7", 0.05)
vrai("barres : 0,35 cm par élève, max 4,9 ≤ 5,6", 0.35 * 14 <= 5.6)

ex(6)
calc("3 + 5 + 8 + 6 + 2", "24")
for e, h in [(3, "1,5"), (5, "2,5"), (8, "4"), (6, "3"), (2, "1")]:
    calc(f"{e} × 0,5", h)
vrai("38 a le plus grand effectif", max([(3, 36), (5, 37), (8, 38), (6, 39), (2, 40)])[1] == 38)

ex(8)
calc("150 + 90 + 60 + 60", "360")
for a, e in [(150, 30), (90, 18), (60, 12)]:
    calc(f"{a}/360 × 72", str(e))
calc("30 + 18 + 12 + 12", "72"); calc("18/72", "1/4")
vrai("bornes TikZ 0,150,240,300,360", bornes([150, 90, 60, 60]) == [0, 150, 240, 300, 360])

ex(7)
for e, a in [(16, 144), (10, 90), (6, 54), (8, 72)]:
    calc(f"{e}/40 × 360", str(a))
calc("144 + 90 + 54 + 72", "360"); calc("360 ÷ 40", "9")

ex(9)
calc("12/50 × 100", "24"); calc("18/50 × 100", "36"); calc("50 × 30/100", "15")
calc("50 − (12 + 15 + 18)", "5"); calc("5/50 × 100", "10"); calc("24 + 30 + 36 + 10", "100")

ex(12)
notes = [int(v) for v in "6 7 5 8 6 9 4 7 6 5 7 8 6 10 7 5 6 8 7 6 9 7 4 6 8".split()]
c = Counter(notes)
vrai("25 notes", len(notes) == 25)
for v, e, p in [(4, 2, 8), (5, 3, 12), (6, 7, 28), (7, 6, 24), (8, 4, 16), (9, 2, 8), (10, 1, 4)]:
    egal(f"effectif de {v}", c[v], str(e)); calc(f"{e}/25 × 100", str(p))
vrai("6 a le plus grand effectif", c.most_common(1)[0] == (6, 7))
egal("au moins 7", sum(e for v, e in c.items() if v >= 7), "13"); calc("13/25 × 100", "52")
calc("24 + 16 + 8 + 4", "52")

ex(13)
eff = [15, 9, 8, 4]
egal("total", sum(eff), "36")
for e, fr in zip(eff, ["5/12", "1/4", "2/9", "1/9"]):
    calc(f"{e}/36", fr)
for e, a in zip(eff, [150, 90, 80, 40]):
    calc(f"{e}/36 × 360", str(a))
vrai("bornes TikZ 0,150,240,320,360", bornes(angles(eff)) == [0, 150, 240, 320, 360])

ex(14)
eff = [12, 9, 6, 3]
for e, p, a in zip(eff, [40, 30, 20, 10], [72, 54, 36, 18]):
    calc(f"{e}/30 × 100", str(p)); calc(f"{e}/30 × 180", str(a))
calc("72 + 54 + 36 + 18", "180")
vrai("bornes TikZ 180,108,54,18,0", bornes(angles(eff, 180), 180, -1) == [180, 108, 54, 18, 0])

ex(15)
for e, p in [(45, 36), (20, 16), (35, 28), (25, 20)]:
    calc(f"{e}/125 × 100", str(p))
calc("45 + 20 + 35 + 25", "125"); calc("45/10", "4,5"); calc("35/10", "3,5")

ex(10)
for p, e, a in [(40, 240, 144), (25, 150, 90), (20, 120, 72), (15, 90, 54)]:
    calc(f"600 × {p}/100", str(e)); calc(f"{p} × 3,6", str(a))
vrai("bornes TikZ 0,144,234,306,360", bornes([144, 90, 72, 54]) == [0, 144, 234, 306, 360])

ex(16)
eff = [4, 8, 14, 10, 4]
egal("total", sum(eff), "40"); calc("4 + 8", "12"); calc("10 + 4", "14")
for e, p in zip(eff, [10, 20, 35, 25, 10]):
    calc(f"{e}/40 × 100", str(p))
vrai("hauteurs e/4 ≤ 4", max(eff) / 4 <= 4)

ex(17)
calc("18 ÷ 30 × 100", "60"); calc("60 × 25/100", "15"); calc("60 − 18 − 15", "27")
calc("27/60 × 100", "45"); calc("7 ÷ 0,14", "50")

ex(18)
calc("12/32 × 100", "37,5"); calc("14/28 × 100", "50")

ex(11)
eff = [12, 9, 6, 9]
egal("total", sum(eff), "36")
for e, a in zip(eff, [120, 90, 60, 90]):
    calc(f"{e}/36 × 360", str(a))
vrai("bornes TikZ 0,120,210,270,360", bornes(angles(eff)) == [0, 120, 210, 270, 360])

ex(20)
calc("360 − (90 + 120 + 60)", "90"); calc("16 × 360 / 120", "48")
for a, e in [(90, 12), (60, 8)]:
    calc(f"{a}/360 × 48", str(e))
calc("12 + 16 + 12 + 8", "48"); calc("12/48 × 100", "25")
approx("16/48 × 100", "33", 0.5); approx("8/48 × 100", "17", 0.5)

ex(21)
notes = {8: 2, 10: 5, 12: 8, 14: 6, 16: 3, 18: 1}
egal("total", sum(notes.values()), "25")
egal("somme", sum(n * e for n, e in notes.items()), "312"); calc("312/25", "12,48")
calc("6 + 3 + 1", "10"); calc("10/25 × 100", "40")

ex(22)
calc("30 × 40/100", "12"); calc("20 × 55/100", "11"); calc("23/50 × 100", "46"); calc("(40 + 55)/2", "47,5")

ex(19)
calc("1020 − 980", "40"); approx("40/980 × 100", "4,1", 0.05); calc("3 × 980", "2 940")
calc("(980 − 960)/10", "2"); calc("(1020 − 960)/10", "6")
vrai("graphique corrigé : hauteurs proportionnelles", F(980, 250) / F(1020, 250) == F(980, 1020))

ex(23)
calc("100 − (10 + 25 + 35 + 20)", "10")
for p, e, a in [(10, 4, 18), (25, 10, 45), (35, 14, 63), (20, 8, 36)]:
    calc(f"40 × {p}/100", str(e)); calc(f"{p} × 1,8", str(a))
calc("4 + 10 + 14 + 8 + 4", "40"); calc("35 + 20 + 10", "65"); calc("18 + 45 + 63 + 36 + 18", "180")
vrai("bornes TikZ 180,162,117,54,18,0", bornes([18, 45, 63, 36, 18], 180, -1) == [180, 162, 117, 54, 18, 0])

ex(24)
calc("25 × 32/100", "8"); calc("25 − (7 + 8 + 6 + 2)", "2")
for e, p in [(7, 28), (6, 24), (2, 8)]:
    calc(f"{e}/25 × 100", str(p))
calc("28 + 32 + 24 + 8 + 8", "100"); calc("6 + 2 + 2", "10"); calc("10/25 × 100", "40")

if __name__ == "__main__":
    sys.exit(fin("ch21"))
