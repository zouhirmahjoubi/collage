# -*- coding: utf-8 -*-
"""Vérification du chapitre 12 : équations."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403
import sympy as sp

x = sp.Symbol("x")


def est_solution(equation, valeur):
    g, d = equation.split("=")
    return nb(g.replace("x", f"({valeur})")) == nb(d.replace("x", f"({valeur})"))


ex(1)
vrai("a) vrai", nb("3 × 7 − 1") == 20); vrai("b) faux", nb("2,5 + 4 × 2") != 13)
calc("2,5 + 4 × 2", "10,5"); vrai("c) faux", nb("(−3) × (−4)") != -12); calc("(−3) × (−4)", "12")
vrai("d) vrai", nb("15 ÷ (−3) + 8") == 3)
vrai("5+3=8 et 12−5=7 sont des égalités vraies sans lettre", nb("5+3") == 8 and nb("12−5") == 7)

ex(2)
vrai("3 solution de 4x−5=7", est_solution("4x − 5 = 7", "3"))
vrai("−2 solution de 3x+10=4", est_solution("3x + 10 = 4", "−2"))
vrai("5 non solution de 2x+1=3x−3", not est_solution("2x + 1 = 3x − 3", "5"))
calc("2 × 5 + 1", "11"); calc("3 × 5 − 3", "12")
vrai("1,5 solution de 6−2x=3", est_solution("6 − 2x = 3", "1,5"))
vrai("−4 non solution de x/2+7=9", not est_solution("x/2 + 7 = 9", "−4")); calc("(−4)/2 + 7", "5")

ex(3)
solution("x + 7 = 19", "12"); solution("x + 4,5 = 10", "5,5"); solution("x + 9 = −3", "−12")
solution("−6 + x = 2", "8"); solution("x + (−5) = 11", "16")

ex(4)
solution("x − 8 = 15", "23"); solution("x − 2,7 = 4,3", "7"); solution("x − 6 = −10", "−4")
solution("x − (−3) = 5", "2"); solution("12 = x − 9", "21")

ex(5)
solution("5x = 35", "7"); solution("4x = −18", "−4,5"); solution("−3x = 27", "−9")
solution("−7x = −2,8", "0,4"); solution("0,5x = 6", "12"); solution("2,5x = 10", "4")
calc("4 × (−4,5)", "−18")

ex(6)
solution("x/4 = 6", "24"); solution("x/3 = −5", "−15"); solution("x/(−2) = 7", "−14")
solution("x/0,5 = 3", "1,5"); solution("x/10 = 2,3", "23"); calc("(−14)/(−2)", "7")

ex(7)
solution("2x + 7 = 19", "6"); calc("19 − 7", "12")
solution("5x − 4 = 21", "5"); calc("21 + 4", "25")
solution("4x + 9 = 1", "−2"); calc("1 − 9", "−8")
solution("−2x + 3 = 11", "−4"); calc("11 − 3", "8")
solution("6x − 1,5 = 1,5", "0,5"); calc("1,5 + 1,5", "3")
solution("7 − 3x = 13", "−2"); calc("13 − 7", "6"); calc("7 − 3 × (−2)", "13")

ex(8)
solution("2x + 5 = 17", "6"); solution("x − 8 = −3", "5"); solution("3x = −24", "−8")
solution("x/4 = 2,5", "10")

ex(9)
solution("1,5x + 2 = 8", "4"); solution("0,2x − 1 = 0,6", "8"); solution("2,5x + 7,5 = 0", "−3")
solution("−4x − 3,2 = 4,8", "−2"); solution("x/3 + 4 = 1", "−9")
calc("0,6 + 1", "1,6"); calc("4,8 + 3,2", "8")

ex(10)
ident("3x + 2x", "5x"); solution("3x + 2x = 45", "9")
ident("7x − 4x + 5", "3x + 5"); solution("7x − 4x + 5 = 20", "5")
ident("2(x + 3)", "2x + 6"); solution("2(x + 3) = 14", "4")
ident("4x + 6 − x", "3x + 6"); solution("4x + 6 − x = 0", "−2"); calc("4 × (−2) + 6 − (−2)", "0")

ex(11)
solution("4x − 7 = 25", "8"); solution("5(x + 3) = 40", "5"); solution("x/2 + 9 = 1", "−16")
calc("(5 + 3) × 5", "40"); calc("(−16) ÷ 2 + 9", "1")

ex(12)
solution("2 × (x + 4 + x) = 38", "7,5"); calc("7,5 + 4", "11,5"); calc("2 × (11,5 + 7,5)", "38")
vrai("figure à l'échelle 11,5 × 7,5", (11.5, 7.5) == (float(nb("11,5")), float(nb("7,5"))))

ex(13)
solution("2x + 9 = 31", "11"); calc("11 + 11 + 9", "31")
vrai("hauteur de la figure réelle", sp.sqrt(nb(11) ** 2 - nb("4,5") ** 2).is_real)

ex(14)
solution("3x + 4,50 = 31,50", "9"); calc("31,50 − 4,50", "27"); calc("3 × 9 + 4,50", "31,50")

ex(15)
solution("150 + 120x = 990", "7"); calc("990 − 150", "840"); calc("150 + 120 × 7", "990")

ex(16)
solution("x + (x + 26) = 50", "12"); calc("12 + 26", "38"); calc("12 + 38", "50")

ex(17)
solution("5x − 3 = 22", "5"); calc("22 + 3", "25"); vrai("Mehdi : 3,8 n'est pas solution", not est_solution("5x − 3 = 22", "3,8"))
calc("22 − 3", "19"); calc("19 ÷ 5", "3,8")
solution("−2x = 10", "−5"); vrai("Salma : 12 n'est pas solution", not est_solution("−2x = 10", "12"))
solution("x/4 = 3", "12"); vrai("Hamza : 0,75 n'est pas solution", not est_solution("x/4 = 3", "0,75"))
calc("3/4", "0,75")

ex(18)
solution("x + (x + 1) + (x + 2) = 84", "27"); calc("27 + 28 + 29", "84")
s = sp.solve(sp.Eq(3 * x + 3, 100), x)[0]
vrai("3x+3=100 n'a pas de solution entière", not s.is_integer); egal("97/3", s, "97/3")

ex(19)
solution("x + 2x + (x + 15) = 95", "20"); calc("2 × 20", "40"); calc("20 + 15", "35")
calc("20 + 40 + 35", "95")

ex(20)
ident("5x + 3 − 2x", "3x + 3"); solution("5x + 3 = 2x + 18", "5")
solution("7x − 4 = 3x + 8", "3"); calc("5 × 5 + 3", "28"); calc("2 × 5 + 18", "28")
calc("7 × 3 − 4", "17"); calc("3 × 3 + 8", "17")

ex(21)
calc("12 + 5", "17"); calc("40 + 5", "45"); vrai("45 ≠ 2 × 17", 45 != 2 * 17); calc("2 × 17", "34")
solution("40 + x = 2(12 + x)", "16"); calc("12 + 16", "28"); calc("40 + 16", "56"); calc("2 × 28", "56")

ex(22)
solution("x + 2x + (x + 20) = 180", "40"); calc("2 × 40", "80"); calc("40 + 20", "60")
calc("40 + 80 + 60", "180")
vrai("triangle quelconque acutangle", len({40, 80, 60}) == 3 and max(40, 80, 60) < 90)
# la figure : AC = 5 sin(80°)/sin(60°), angle en A de 40° ; on contrôle l'angle en C
import math
A, B = (0, 0), (5, 0)
r = 5 * math.sin(math.radians(80)) / math.sin(math.radians(60))
C = (r * math.cos(math.radians(40)), r * math.sin(math.radians(40)))
angB = math.degrees(math.atan2(C[1], C[0] - 5))
vrai("figure : angle en B = 80°", abs((180 - angB) - 80) < 1e-6)

ex(23)
ident("5x + 2(20 − x)", "3x + 40"); solution("5x + 2(20 − x) = 67", "9")
calc("20 − 9", "11"); calc("9 × 5 + 11 × 2", "67")

if __name__ == "__main__":
    sys.exit(fin("ch12"))
