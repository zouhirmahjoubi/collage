# -*- coding: utf-8 -*-
"""Vérification du chapitre 5 : multiplication et division des nombres relatifs."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403
import sympy as sp


def defaut(x, pas):
    """Valeur approchée par défaut de x à pas près (plus grand multiple de pas <= x)."""
    x, pas = nb(x), nb(pas)
    return sp.floor(x / pas) * pas


def exces(x, pas):
    x, pas = nb(x), nb(pas)
    return sp.ceiling(x / pas) * pas


def arrondi(x, pas):
    """Arrondi au pas, le cas 5 arrondi en s'éloignant de zéro."""
    x, pas = nb(x), nb(pas)
    s = 1 if x >= 0 else -1
    return s * sp.floor(abs(x) / pas + sp.Rational(1, 2)) * pas


def signe(expr):
    v = nb(expr)
    return "positif" if v > 0 else ("négatif" if v < 0 else "nul")


ex(1)
calc("(−7) × (+6)", "−42"); calc("(−8) × (−5)", "40"); calc("(+2,5) × (−4)", "−10")
calc("(−0,3) × (−0,2)", "0,06"); calc("(−12) × 0", "0"); calc("(−1) × (+9,4)", "−9,4")
calc("(+1,5) × (+6)", "9"); calc("(−0,5) × (−18)", "9"); calc("0,5 × 18", "9"); calc("2,5 × 4", "10")

ex(2)
lignes = ["−3", "+2,5", "−0,5"]
colonnes = ["−4", "+6", "−10", "−0,2"]
table = [["12", "−18", "30", "0,6"], ["−10", "15", "−25", "−0,5"], ["2", "−3", "5", "0,1"]]
for i, a in enumerate(lignes):
    for j, b in enumerate(colonnes):
        calc(f"({a}) × ({b})", table[i][j])

ex(3)
calc("(−2) × (−5) × (−3)", "−30"); calc("(−1) × (+4) × (−2,5) × (−2)", "−20")
calc("1 × 4 × 2,5 × 2", "20"); calc("(−2) × (−2) × (−2) × (−2)", "16")
calc("(+3) × (−0,5) × (−4) × (+10)", "60"); calc("(−6) × (+7) × 0 × (−9)", "0")
calc("(−0,1) × (−10) × (−7) × (−1) × (−2)", "−14")

ex(4)
vrai("a) positif", signe("(−1,7) × (+3,2) × (−8,6)") == "positif")
vrai("b) négatif", signe("(−4) × (−4) × (−4) × (+9) × (+0,5)") == "négatif")
vrai("c) négatif", signe("(+12) × (−0,01) × (+7) × (+3)") == "négatif")
vrai("d) positif", signe("(−1) × (−2) × (−3) × (−4) × (−5) × (−6)") == "positif")
vrai("e) nul", signe("(−25,3) × (+48) × 0 × (−7)") == "nul")

ex(5)
calc("(−36) ÷ (+4)", "−9"); calc("(−45) ÷ (−9)", "5"); calc("(+7,2) ÷ (−0,8)", "−9")
calc("(−1,5) ÷ (−0,5)", "3"); calc("0 ÷ (−7)", "0"); calc("(−56) / 8", "−7")
calc("42 / (−6)", "−7"); calc("(−4,8) / (−1,2)", "4"); calc("(−1,2) × 4", "−4,8")

ex(6)
valeurs = {"-3/4": "(−3)/4", "3/-4": "3/(−4)", "-3/-4": "(−3)/(−4)", "-(3/4)": "−(3/4)",
           "-(-3/4)": "−((−3)/4)", "-(3/-4)": "−(3/(−4))"}
egaux = sorted(k for k, e in valeurs.items() if nb(e) == nb("−0,75"))
vrai("égaux à −0,75 : −3/4, 3/−4, −(3/4)", egaux == sorted(["-3/4", "3/-4", "-(3/4)"]))
calc("(−3)/(−4)", "0,75"); calc("−((−3)/4)", "0,75"); calc("−(3/(−4))", "0,75")
vrai("−17,3/−4 positif", signe("(−17,3)/(−4)") == "positif")
vrai("8,1/−0,9 négatif", signe("8,1/(−0,9)") == "négatif")
vrai("−(−6/−11) négatif", signe("−((−6)/(−11))") == "négatif")

ex(7)
q = nb("41/7")
vrai("41/7 = 5,857142...", defaut(q, "0,000001") == nb("5,857142"))
for pas, d, e, r in [("1", "5", "6", "6"), ("0,1", "5,8", "5,9", "5,9"), ("0,01", "5,85", "5,86", "5,86")]:
    egal(f"défaut {pas}", defaut(q, pas), d)
    egal(f"excès {pas}", exces(q, pas), e)
    egal(f"arrondi {pas}", arrondi(q, pas), r)
calc("29 ÷ 8", "3,625")
egal("arrondi 29/8 au dixième", arrondi(nb("29/8"), "0,1"), "3,6")
egal("arrondi 29/8 au centième", arrondi(nb("29/8"), "0,01"), "3,63")

ex(8)
calc("28 ÷ (−4)", "−7"); calc("(−4) × (−7)", "28")
calc("(−10) ÷ (−2,5)", "4"); calc("4 × (−2,5)", "−10")
calc("0,48 ÷ (−0,8)", "−0,6"); calc("(−0,8) × (−0,6)", "0,48")
calc("(−63) ÷ 9", "−7"); calc("(−63) ÷ (−7)", "9")
calc("(−5) × (−6)", "30"); calc("30 ÷ (−6)", "−5")

ex(9)
calc("−3 + (−4) × 5", "−23"); calc("(−2) × (−6) − (−18) ÷ 3", "18")
calc("(−20) ÷ (−4) × (−3)", "−15"); calc("7 − 2 × (−3) × (−1)", "1")
calc("−10 ÷ (−2) + (−3) × (−4)", "17"); calc("4 × (−2,5) − (−6) × (−0,5)", "−13")
calc("(−6) × (−0,5)", "3")

ex(10)
calc("(−5 + 2) × (−4 + 9)", "−15"); calc("[−6 − (−2) × 5] × (−7)", "−28")
calc("−6 − (−2) × 5", "4"); calc("(−48) ÷ [(−3) × (−2) − (−2)]", "−6")
calc("(−3) × (−2) − (−2)", "8"); calc("(1,5 − 4) × (−2) + (−0,6) ÷ 0,2", "2")
calc("(−2,5) × (−2)", "5"); calc("(−0,6) ÷ 0,2", "−3")

ex(11)
calc("(−12 + 4) / (−2)", "4"); calc("((−3) × (−8)) / (−6 + 2)", "−6")
calc("(2,5 × (−4)) / (−5)", "2"); calc("(−7 − 8) / (3 × (−5))", "1")
calc("6 + (−20) / (4 − (−1))", "2"); calc("(−20) / 5", "−4")

ex(12)
calc("(−4) + (−7) + (+2) + (−3) + (−8)", "−20"); calc("(−4) + (−7) + (−3) + (−8)", "−22")
calc("(−20) ÷ 5", "−4")
egal("durée 20 h -> 2 h", (24 - 20) + 2, "6")
calc("3 + 6 × (−1,5)", "−6")

ex(13)
calc("12 × (+5) + 5 × (−3) + 3 × 0", "45")
calc("8 × (+5) + 10 × (−3) + 2 × 0", "10"); calc("6 × (+5) + 14 × (−3)", "−12")
vrai("Mehdi a 20 réponses", 6 + 14 == 20)
calc("10 × (−3)", "−30"); calc("30 ÷ 5", "6"); calc("20 − 10 − 6", "4")
calc("6 × 5 + 10 × (−3)", "0")

ex(14)
q = nb("25/7")
vrai("25/7 = 3,571428...", defaut(q, "0,000001") == nb("3,571428"))
egal("arrondi unité", arrondi(q, "1"), "4"); egal("arrondi dixième", arrondi(q, "0,1"), "3,6")
egal("arrondi centième", arrondi(q, "0,01"), "3,57")
egal("arrondi −25/7", arrondi(nb("−25/7"), "0,01"), "−3,57")
egal("100/3 défaut", defaut(nb("100/3"), "0,01"), "33,33")
egal("100/3 excès", exces(nb("100/3"), "0,01"), "33,34")
calc("3 × 33,34", "100,02"); calc("3 × 33,33", "99,99"); calc("100 − 3 × 33,33", "0,01")

ex(15)
vrai("1 faux", nb("(−2) × (−3)") == 6)
vrai("2 vrai", nb("(−1)^7") < 0)
vrai("3 vrai", nb("5 / (−2)") < 0)
calc("(−1) × (−2) × 3 × 4", "24")
vrai("5 vrai", all(nb(v) * nb(v) >= 0 for v in ["−3", "0", "2,5", "−0,1"]))
calc("(−1) × (−4,5)", "4,5")

ex(16)
base = [-2, 3, -1, -4]
e2 = [base[i] * base[i + 1] for i in range(3)]
e3 = [e2[i] * e2[i + 1] for i in range(2)]
egal("étage 2", sum(e2), "−6 − 3 + 4"); vrai("étage 2 = −6, −3, 4", e2 == [-6, -3, 4])
vrai("étage 3 = 18, −12", e3 == [18, -12]); egal("sommet 1", e3[0] * e3[1], "−216")
calc("10 ÷ (−5)", "−2"); calc("(−15) ÷ (−5)", "3"); calc("10 × (−15)", "−150")
calc("(−2) × (−5)", "10"); calc("(−5) × 3", "−15")

ex(17)
calc("(−25) × (−7,3) × (−4)", "−730"); calc("(−8) × 13 + (−8) × (−3)", "−80")
calc("2,5 × (−17) − 2,5 × (−7)", "−25"); calc("(−17) − (−7)", "−10")
calc("(−9) × 99", "−891"); calc("−900 + 9", "−891")
calc("(−0,5) × (−37) × (−20) × (−1)", "370")

ex(18)
a, b, c = nb(-2), nb(3), nb(-5)
vrai("a×b négatif", a * b < 0); vrai("a×c positif", a * c > 0); vrai("a×b×c positif", a * b * c > 0)
vrai("a÷b négatif", a / b < 0); vrai("(a×c)÷b positif", (a * c) / b > 0)
vrai("(−a)×b positif", (-a) * b > 0); vrai("a×a×a négatif", a ** 3 < 0)
egal("a×b", a * b, "−6"); egal("a×c", a * c, "10"); egal("a×b×c", a * b * c, "30")
egal("(−a)×b", -a * b, "6"); egal("a^3", a ** 3, "−8")
# un autre jeu de valeurs pour contrôler la règle générale
for (x, y, w) in [(-0.5, 7, -1.2), (-10, 0.1, -3)]:
    vrai("signes stables", x * y < 0 and x * w > 0 and x * y * w > 0 and x / y < 0 and (-x) * y > 0)
vrai("x<0, y<0, xyz<0 donne z<0", all((x * y * z < 0) == (z < 0) for x in (-1, -3) for y in (-2, -5) for z in (-4, 4)))

ex(19)
egal("P", sp.Integer(-1) ** 2027, "−1"); egal("Q", sp.Integer(-1) ** 2026, "1")
egal("10!", sp.factorial(10), "3 628 800")
egal("R", sp.prod([-k for k in range(1, 11)]), "3 628 800")
S = sp.prod([(-k if k % 2 else k) for k in range(1, 11)])
egal("S", S, "−3 628 800")
vrai("5 facteurs négatifs dans S", sum(1 for k in range(1, 11) if k % 2) == 5)
egal("T", sp.prod(list(range(-5, 6))), "0")

ex(20)
q = nb("−22/7")
egal("22/7 tronqué à 4 décimales", defaut(nb("22/7"), "0,0001"), "3,1428")
egal("défaut", defaut(q, "0,01"), "−3,15"); egal("excès", exces(q, "0,01"), "−3,14")
egal("arrondi", arrondi(q, "0,01"), "−3,14")
approx(q - nb("−3,15"), "0,0071", 0.00005); approx(nb("−3,14") - q, "0,0029", 0.00005)
vrai("encadrement", nb("−3,15") < q < nb("−3,14"))

ex(21)
paires = [(x, y) for x in range(-30, 31) for y in range(x, 31) if x * y == -24 and x + y == -2]
vrai("a) seule paire (−6 ; 4)", paires == [(-6, 4)])
paires = [(x, y) for x in range(-30, 31) for y in range(x, 31) if x * y == 18 and x + y == -9]
vrai("b) seule paire (−6 ; −3)", paires == [(-6, -3)])
paires = [(x, y) for x in range(-50, 51) for y in range(-50, 51) if y != 0 and x == -4 * y and x + y == 15]
vrai("c) seule paire (20 ; −5)", paires == [(20, -5)])
calc("15 ÷ (−3)", "−5"); calc("(−4) × (−5)", "20"); calc("20 ÷ (−5)", "−4"); calc("20 + (−5)", "15")

ex(23)
M = [[2, -9, 12], [-36, -6, -1], [3, -4, 18]]
lignes_m = [M[0], M[1], M[2], [M[i][0] for i in range(3)], [M[i][1] for i in range(3)],
            [M[i][2] for i in range(3)], [M[i][i] for i in range(3)], [M[i][2 - i] for i in range(3)]]
vrai("carré magique de produit −216", all(sp.prod(l) == -216 for l in lignes_m))
calc("2 × (−9) × 12", "−216"); calc("(−216) ÷ (−12)", "18"); calc("(−216) ÷ (−72)", "3")
calc("(−216) ÷ 6", "−36"); calc("(−216) ÷ 54", "−4"); calc("(−216) ÷ 216", "−1")
calc("3 × (−4) × 18", "−216"); calc("12 × (−1) × 18", "−216")

ex(22)
calc("7 × (−2,4)", "−16,8"); calc("−4,8 − (−16,8)", "12"); calc("12 ÷ 1,2", "10")
calc("7 × (−2,4) + 10 × (+1,2)", "−4,8"); calc("7 + 10 + 3 + 4", "24")
calc("0 − (−4,8)", "4,8"); calc("4,8 ÷ 4", "1,2")

if __name__ == "__main__":
    sys.exit(fin("ch05"))
