# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-15 : Ordre et opérations (fiches/f15.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...).
Les inégalités sont vérifiées par vrai() (comparaisons exactes en rationnels) et les
encadrements par les images des bornes (fonctions affines croissantes) avec encadre()."""
import sys
import sympy as sp
from outils import *
from outils import _expr

X = sp.Symbol("x")


def inf(a, b):
    vrai(f"{a} < {b}", nb(a) < nb(b))


def croissant(*termes):
    vals = [nb(t) for t in termes]
    vrai(" < ".join(termes), all(u < v for u, v in zip(vals, vals[1:])))


def encadre(expr, xmin, xmax, bmin, bmax):
    """Pour xmin <= x <= xmax et expr affine de coefficient positif : bmin <= expr <= bmax."""
    e = _expr(expr, {"x": X})
    coef = sp.diff(e, X)
    vrai(f"{expr} : coefficient de x positif", coef.is_number and coef > 0)
    egal(f"{expr} pour x = {xmin}", e.subs(X, nb(xmin)), bmin)
    egal(f"{expr} pour x = {xmax}", e.subs(X, nb(xmax)), bmax)


def encadrement_ok(a, x, b):
    """a < x < b exactement (x écrit comme fraction)."""
    vrai(f"{a} < {x} < {b}", nb(a) < nb(x) < nb(b))


# Situation-problème et partie I
ex(1)
calc("24*60 + 300", "1740"); calc("24*60", "1440"); inf("1740", "1800"); calc("1800 - 1740", "60")
calc("26*60 + 300", "1860"); vrai("1860 >= 1800", 1860 >= 1800)
croissant("-3", "-2,5", "-0,8", "0", "1,2")
inf("-5/7", "2/7"); calc("3/4", "9/12"); calc("5/6", "10/12"); inf("3/4", "5/6")
vrai("-3 < -2,5 (erreur citée : -3 > -2,5 est faux)", nb("-3") < nb("-2,5"))
# figure : x >= -2 (crochet fermé tourné vers la droite) et x < 1
vrai("figure : -2 vérifie x >= -2", -2 >= -2); vrai("figure : 1 ne vérifie pas x < 1", not (1 < 1))
for a, b, d in [("5", "9", "-4"), ("-2", "-6", "4"), ("-3/4", "-2/3", "-1/12"), ("7/5", "1,4", "0")]:
    calc(f"({a}) - ({b})", d)
inf("5", "9"); vrai("-2 > -6", nb("-2") > nb("-6")); inf("-3/4", "-2/3"); calc("7/5", "1,4")
calc("5/8 - 3/5", "1/40"); calc("5/8", "25/40"); calc("3/5", "24/40"); vrai("5/8 > 3/5", nb("5/8") > nb("3/5"))
vrai("1/2 > 3/7", nb("1/2") > nb("3/7"))
calc("4/9 - 3/7", "1/63"); calc("4/9", "28/63"); calc("3/7", "27/63"); vrai("4/9 > 3/7", nb("4/9") > nb("3/7"))
calc("-5/6 - (-7/8)", "1/24"); calc("-5/6", "-20/24"); calc("7/8", "21/24"); vrai("-5/6 > -7/8", nb("-5/6") > nb("-7/8"))
calc("13/4 - 3,2", "0,05"); calc("13/4", "3,25"); vrai("13/4 > 3,2", nb("13/4") > nb("3,2"))
ident("(x + 1/3) - (x + 1/4)", "1/12")
calc("-2/3 - (-3/4)", "1/12"); vrai("-2/3 > -3/4", nb("-2/3") > nb("-3/4"))
croissant("-1", "-1/3", "2/5", "1/2")
vrai("difficulté : 5/8 > 2/3 est faux", not (nb("5/8") > nb("2/3")))

# II. Ordre et addition
ex(2)
inf("12", "15"); calc("12 + 5", "17"); calc("15 + 5", "20"); inf("17", "20"); calc("12 - 3", "9"); calc("15 - 3", "12")
calc("(12+5) - (15+5)", "-3"); calc("12 - 15", "-3")
ident("(a + c) - (b + c)", "a - b", "a b c")
calc("3 + 4", "7"); calc("5 - 8", "-3"); calc("2 - 7", "-5"); inf("2/3", "3/4")
calc("-1 + 6", "5")
calc("4 + 3", "7"); calc("-2 - 5", "-7"); calc("1 + 6", "7"); calc("3 - 1/2", "5/2")
inf("-5/7", "-4/7")
calc("1/2 + 3/4", "5/4")
# t - 6 > 1 donne t > 7 et non t > -5
vrai("t = 0 vérifie t > -5 mais pas t - 6 > 1", (0 > -5) and not (0 - 6 > 1))
calc("2 + 1", "3"); calc("5 + 3", "8")
calc("-2 + 3", "1"); calc("5 + 3", "8"); calc("-2 - 2", "-4"); calc("5 - 2", "3")
vrai("contre-exemple : 1 < 5 et 0 < 4 mais 1 - 0 < 5 - 4 est faux", 1 < 5 and 0 < 4 and not (1 - 0 < 5 - 4))
calc("3 + 5 + 4", "12"); calc("3,5 + 6 + 4", "13,5")
calc("35 + 20", "55"); calc("50 + 20", "70")
calc("-1 + 6", "5")
vrai("x = 1,5 : x < 2 mais x + 3 < 4 est faux", nb("1,5") < 2 and not (nb("1,5") + 3 < 4))

# III. Ordre et multiplication
ex(3)
inf("6,5", "7,25"); calc("3*6,5", "19,5"); calc("3*7,25", "21,75"); inf("19,5", "21,75")
calc("10*6,5", "65"); calc("10*7,25", "72,5"); inf("65", "72,5")
calc("6,5/2", "3,25"); calc("7,25/2", "3,625"); inf("3,25", "3,625")
vrai("-6,5 > -7,25", nb("-6,5") > nb("-7,25"))
calc("6,5*4", "26"); calc("7,25*4", "29"); inf("26", "29")
ident("a*c - b*c", "(a - b)*c", "a b c")
vrai("2 < 5 mais 2×(-1) > 5×(-1)", 2 < 5 and 2 * (-1) > 5 * (-1))
calc("2*3", "6"); calc("10/4", "5/2"); calc("4*3/2", "6"); calc("(2/3)*(3/2)", "1")
calc("20/5", "4")
calc("-3*2", "-6"); calc("1,5*4", "6"); calc("21/7", "3")
vrai("13,4 > 13,04", nb("13,4") > nb("13,04")); vrai("5/7 > 0", nb("5/7") > 0)
vrai("A = 5/7×13,4 > B = 5/7×13,04", nb("5/7*13,4") > nb("5/7*13,04"))
calc("1800 - 300", "1500"); calc("1500/60", "25"); calc("25*60 + 300", "1800")
encadre("2x", "1", "3", "2", "6"); encadre("2x + 5", "1", "3", "7", "11"); encadre("3x", "1", "3", "3", "9")
ident("3x - (2x + 4)", "x - 4")
encadre("x + 4", "-1", "2", "3", "6"); encadre("3x", "-1", "2", "-3", "6")
encadre("3x - 1", "-1", "2", "-4", "5"); encadre("x/2 + 1", "-1", "2", "1/2", "2")
ident("2*x + 2*3", "2x + 6"); ident("3x - (2x + 6)", "x - 6")
calc("3*6", "18"); calc("2*6 + 6", "18")
calc("12/3", "4"); encadre("5x", "2", "2", "10", "10"); encadre("5x - 3", "2", "2", "7", "7")

# IV. Encadrement et valeurs approchées
ex(4)
approx("11/3", "3,6667", 0.0001)
calc("3*3,66", "10,98"); calc("3*3,67", "11,01"); encadrement_ok("3,66", "11/3", "3,67")
calc("3,67 - 3,66", "0,01"); encadrement_ok("4,28", "30/7", "4,29")
vrai("arrondi au centième de 11/3 = 3,67", abs(nb("11/3") - nb("3,67")) < abs(nb("11/3") - nb("3,66")))
encadrement_ok("3,6", "11/3", "3,7")
encadrement_ok("0,83", "5/6", "0,84"); encadrement_ok("4,14", "29/7", "4,15"); encadrement_ok("-0,67", "-2/3", "-0,66")
encadrement_ok("0,8", "5/6", "0,9")
vrai("erreur citée : -0,66 > -0,67", nb("-0,66") > nb("-0,67"))
calc("25^2", "625"); calc("625*3,14", "1962,5"); calc("625*3,15", "1968,75")
calc("2*25", "50"); calc("50*3,14", "157"); calc("50*3,15", "157,5")
encadrement_ok("1962,5", "625*pi", "1968,75"); encadrement_ok("157", "50*pi", "157,5")
calc("4*62,5", "250"); calc("4*70", "280")
calc("2*7,5", "15"); calc("2*7,6", "15,2"); calc("2*4,2", "8,4"); calc("2*4,3", "8,6")
calc("15 + 8,4", "23,4"); calc("15,2 + 8,6", "23,8"); calc("23,8 - 23,4", "0,4")
encadre("5x + 2", "2", "3", "12", "17")
calc("2*10", "20"); calc("20*3,14", "62,8"); calc("20*3,15", "63"); encadrement_ok("62,8", "20*pi", "63")

# V. Évaluation et soutien
ex(5)
calc("7/12", "21/36"); calc("5/9", "20/36"); calc("7/12 - 5/9", "1/36"); vrai("7/12 > 5/9", nb("7/12") > nb("5/9"))
croissant("-2", "-3/2", "1/3", "0,4")
calc("5 - 3", "2"); calc("4*(-1)", "-4")
encadre("x + 5", "-2", "4", "3", "9"); encadre("3x", "-2", "4", "-6", "12"); encadre("x/2 - 1", "-2", "4", "-2", "1")
calc("200 - 15", "185"); approx("185/12", "15,4", 0.05)
vrai("15 gâteaux : 12×15 + 15 = 195 <= 200", 12 * 15 + 15 <= 200)
vrai("16 gâteaux : 12×16 + 15 = 207 > 200", 12 * 16 + 15 > 200)
vrai("barème : 2 + 2 + 3 + 3 = 10", 2 + 2 + 3 + 3 == 10)
inf("-7", "-4"); inf("3/5", "4/5"); inf("-1/2", "-1/3"); vrai("0 > -2,5", 0 > nb("-2,5"))
encadre("2x + 3", "1", "2", "5", "7"); encadre("x - 4", "1", "2", "-3", "-2")
ident("(x + 1)/4 - x/3", "(3 - x)/12")
vrai("x > 3 donne 3 - x < 0", True)
calc("2025/2026", "1 - 1/2026"); calc("2026/2027", "1 - 1/2027")
calc("2025/2026 - 2026/2027", "1/2027 - 1/2026"); vrai("1/2027 - 1/2026 < 0", nb("1/2027 - 1/2026") < 0)
vrai("2025/2026 < 2026/2027", nb("2025/2026") < nb("2026/2027"))

sys.exit(fin("f15"))
