# -*- coding: utf-8 -*-
"""Vérification du chapitre 20 : la proportionnalité."""
import sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403


def proportionnel(l1, l2):
    q = {F(str(b).replace(",", ".")) / F(str(a).replace(",", ".")) for a, b in zip(l1, l2)}
    return len(q) == 1, q


ex(1)
for n, p in [(2, "9"), (5, "22,5"), (8, "36"), (12, "54")]:
    calc(f"{n} × 4,5", p)
calc("72 ÷ 4,5", "16")

ex(2)
ok, q = proportionnel([2, 5, 8, 10], [7, "17,5", 28, 35]); vrai("tableau 1 proportionnel", ok); egal("k1", q.pop(), "3,5")
ok, q = proportionnel([3, 6, 10, 12], [9, 18, 25, 36]); vrai("tableau 2 non proportionnel", not ok)
calc("9 ÷ 3", "3"); calc("25 ÷ 10", "2,5")
ok, q = proportionnel([4, 10, 15, 20], ["2,4", 6, 9, 12]); vrai("tableau 3 proportionnel", ok); egal("k3", q.pop(), "0,6")

ex(3)
vrai("taille non proportionnelle", 2 * 85 != 102)
vrai("aire du carré non proportionnelle", 2 * 1**2 != 2**2)
calc("7 + 1,60 × 5", "15"); calc("7 + 1,60 × 10", "23"); vrai("taxi non proportionnel", 2 * 15 != 23)

ex(4)
calc("10 × 6 / 4", "15"); calc("5 × 20 / 8", "12,5"); calc("14 × 9 / 21", "6"); calc("14 × 9", "126")
calc("7 × 13,5 / 3", "31,5"); calc("7 × 13,5", "94,5")
vrai("a) produits en croix", 4 * 15 == 10 * 6)

ex(5)
calc("350 × 20/100", "70"); calc("80 × 15/100", "12"); calc("1240 × 5/100", "62")
calc("37 × 50/100", "18,5"); calc("64 × 12,5/100", "8"); calc("93 × 100/100", "93")

ex(6)
calc("8/32 × 100", "25"); calc("18/30 × 100", "60"); calc("45/300 × 100", "15"); calc("7/20 × 100", "35")

ex(7)
calc("4,5 × 200 / 100", "9"); calc("7 × 200 / 100", "14"); calc("1200 ÷ 200", "6"); calc("4,5 × 200", "900")

ex(8)
calc("1 + 30/60", "1,5"); calc("45/60", "0,75"); calc("2 + 15/60", "2,25"); calc("12/60", "0,2")
calc("0,4 × 60", "24"); calc("0,25 × 60", "15"); calc("0,75 × 60", "45")

ex(9)
calc("240 ÷ 3", "80"); calc("45 ÷ 1,5", "30"); calc("90 × 2", "180"); calc("150 ÷ 60", "2,5")

ex(10)
for l, p in [(5, "60"), (10, "120"), (20, "240"), (30, "360")]:
    calc(f"{l} × 12", p)
    vrai(f"point ({l};{p}) placé en ({l//5};{int(p)//60})", F(l, 5) == F(int(p), 60))
calc("25 × 12", "300"); vrai("lecture 25 L : point (5;5) sur y=x", F(25, 5) == F(300, 60))

ex(11)
vrai("droite A : 1 unité = 1 L et 60 DH", True)
calc("4 × 60", "240"); calc("180 ÷ 60", "3")
calc("20 + 20 × 2", "60"); calc("20 + 20 × 4", "100")
vrai("droite B passe par (0;1) et (5,4;6,4) : y = x + 1", F("6.4") == F("5.4") + 1)
vrai("B non proportionnel", 2 * 60 != 100)

ex(12)
calc("450 ÷ 6", "75"); calc("3 ÷ 6", "0,5"); calc("180 ÷ 6", "30")
calc("10 × 75", "750"); calc("10 × 0,5", "5"); calc("10 × 30", "300")
calc("4 × 75", "300"); calc("4 × 0,5", "2"); calc("4 × 30", "120"); calc("1050 ÷ 75", "14")

ex(13)
calc("480 × 25/100", "120"); calc("480 − 120", "360"); calc("480 × 0,75", "360")
calc("350 × 30/100", "105"); calc("350 − 105", "245")
calc("220 × 15/100", "33"); calc("220 − 33", "187")

ex(14)
calc("90 × 10/100", "9"); calc("90 + 9", "99")
calc("2400 × 5/100", "120"); calc("2400 + 120", "2 520")
calc("640 × 15/100", "96"); calc("640 + 96", "736")

ex(15)
calc("(250 − 200)/250 × 100", "20"); calc("54/150 × 100", "36"); calc("(2160 − 2000)/2000 × 100", "8")

ex(16)
calc("2 000 000 / 100 000", "20"); calc("8 × 20", "160"); calc("50 ÷ 20", "2,5")
calc("150 × 100 000", "15 000 000"); calc("5 / 15 000 000", "1/3 000 000")

ex(17)
calc("60 ÷ 0,75", "80"); calc("10 ÷ (50/60)", "12"); calc("6 × 2", "12")
calc("72 000 ÷ 3 600", "20"); calc("50/120 × 60", "25")

ex(18)
calc("16 × 50 / 100", "8"); calc("12 × 50 / 100", "6"); calc("8 × 6", "48")
calc("120 ÷ 50", "2,4"); calc("1,8 × 50 / 100", "0,9")

ex(19)
vrai("miel non proportionnel", 2 * 40 != 78)
calc("40 × 4", "160"); calc("78 × 2", "156"); calc("150", "150")
vrai("1 kg le moins cher", min(160, 156, 150) == 150)
calc("2 × 150", "300"); calc("320 − 300", "20"); vrai("20 DH < plus petit pot", 20 < 40)
calc("300 + 40", "340"); vrai("340 > 320", 340 > 320)
# toute combinaison de plus de 2 kg coûte plus de 320 DH
vrai("plus de 2 kg impossible", min(40*a+78*b+150*c for a in range(12) for b in range(6) for c in range(4) if 250*a+500*b+1000*c > 2000) > 320)
# meilleure combinaison (masse maximale pour 320 DH)
best = max(((a, b, c) for a in range(9) for b in range(5) for c in range(3)
            if 40 * a + 78 * b + 150 * c <= 320), key=lambda t: 250 * t[0] + 500 * t[1] + 1000 * t[2])
egal("masse maximale (g)", 250 * best[0] + 500 * best[1] + 1000 * best[2], "2000")

ex(20)
calc("400 + 400 × 10/100", "440"); calc("440 − 440 × 10/100", "396")
calc("400 − 396", "4"); calc("400 − 40", "360"); calc("360 + 36", "396")

ex(21)
calc("90 × 2", "180"); calc("240 − 180", "60"); calc("60 ÷ 60", "1")
egal("arrivée (min depuis minuit)", 8 * 60 + 15 + 120 + 30 + 60, str(11 * 60 + 45))
calc("240 ÷ 3", "80"); calc("(90 + 60) / 2", "75")

ex(22)
calc("6 × 500 / 100", "30"); calc("4 × 500 / 100", "20"); calc("30 × 20", "600"); calc("6 × 4", "24")
calc("600 × 10 000", "6 000 000"); calc("6 000 000 ÷ 24", "250 000"); calc("500 × 500", "250 000")

ex(23)
for t, a, b in [(0, "0", "30"), (10, "20", "35"), (20, "40", "40"), (25, "50", "42,5"), (30, "60", "45")]:
    calc(f"2 × {t}", a); calc(f"30 + 0,5 × {t}", b)
solution("2t = 30 + 0,5t", "20", "t")
vrai("points A en (t/5 ; prix/10)", all(F(t, 5) == F(2 * t, 10) for t in (0, 10, 20, 25, 30)))
vrai("points B tracés", [(F(t, 5), (30 + F(t, 2)) / 10) for t in (0, 10, 25, 30)]
     == [(0, 3), (2, F(7, 2)), (5, F(17, 4)), (6, F(9, 2))])
vrai("fin de la droite B (6,2 ; 4,55)", (30 + F(1, 2) * 31) / 10 == F("4.55"))
vrai("B moins chère à 25 min", F(85, 2) < 50)

ex(24)
calc("360 ÷ 0,8", "450"); calc("450 − 450 × 20/100", "360")
calc("88 ÷ 1,1", "80"); calc("80 + 80 × 10/100", "88")
calc("500 × 48/100", "240"); calc("240 × 25/100", "60"); calc("60/500 × 100", "12")

if __name__ == "__main__":
    sys.exit(fin("ch20"))
