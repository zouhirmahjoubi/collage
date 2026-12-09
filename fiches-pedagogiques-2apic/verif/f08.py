# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-8 : Calcul littéral (fiches/f08.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *

X = sp.Symbol("x")


def val(expr, x):
    """Valeur exacte d'une expression en x (texte) pour x donné (texte ou nombre)."""
    return sp.nsimplify(sp.sympify(_expr_x(expr)).subs(X, nb(x)))


def _expr_x(s):
    from outils import _expr
    return _expr(s, {"x": X})


def valeur(expr, x, attendu):
    egal(f"{expr} pour x = {x}", val(expr, x), attendu)


# Situation-problème et partie I
ex(1)
ident("30x + 30(x-2)", "30(x + x - 2)")
ident("30(x + x - 2)", "30(2x - 2)")
valeur("x - 2", "5", "3")
calc("-3*(-4)", "12"); calc("(-2)^2", "4"); calc("-2^2", "-4"); calc("2/3*3/4", "1/2"); calc("(-1/2)^3", "-1/8")
# allumettes : 4 + 3(n-1) = 1 + 3n
for n, m in [(1, 4), (2, 7), (3, 10), (10, 31), (50, 151)]:
    egal(f"allumettes pour {n} carrés", 3 * n + 1, m)
ident("4 + 3(n-1)", "3n + 1")
vrai("figure : 3 carrés dessinés avec 3*2 + 4 = 10 allumettes", 3 * 2 + 4 == 10)
valeur("2x^2 - 3x + 1", "-2", "15"); calc("2*(-2)^2", "8"); calc("-3*(-2)", "6")
valeur("2x^2 - 3x + 1", "1", "0"); valeur("2x^2 - 3x + 1", "0", "1")
vrai("3×5 ≠ 35", 3 * 5 != 35)
for x, b, c, d in [("-1", "-12", "-5", "-6"), ("1/2", "-9/2", "7/4", "0")]:
    valeur("5x - 7", x, b); valeur("-x^2 + 4x", x, c); valeur("(2x-1)(x+3)", x, d)
calc("5/2 - 7", "-9/2"); calc("-1/4 + 2", "7/4"); calc("0 * 7/2", "0"); calc("(-3)*2", "-6"); calc("-1-4", "-5")
vrai("erreur citée : -x^2 = 1 pour x = -1 est faux", val("-x^2", "-1") == -1)
calc("7 + 2,5*8", "27"); valeur("3x^2 - x", "-1/3", "2/3"); calc("1/3 + 1/3", "2/3")

# II. Réduire
ex(2)
ident("(2x+1) + 3x + (x+4)", "6x + 5")
calc("2*2+1", "5"); calc("3*2", "6"); calc("2+4", "6"); calc("5+6+6", "17"); valeur("6x + 5", "2", "17")
valeur("11x", "2", "22")
ident("7x - 2 + 3x - 5", "10x - 7"); ident("4x^2 - x + 2x^2 + 3x", "6x^2 + 2x"); ident("x/2 + x/3", "5x/6")
ident("3x*2x", "6x^2"); ident("-4*5x", "-20x"); ident("3x*(-2x)", "-6x^2")
ident("5x + 2x^2 - x", "2x^2 + 4x")
ident("5x + 3x - x", "7x"); ident("8 - 3x + 2x - 11", "-x - 3"); ident("2x^2 + 5x - x^2 - 7x", "x^2 - 2x")
ident("3x/4 - x/2 + 1", "x/4 + 1"); ident("-4x*3x", "-12x^2"); ident("(2/3)x*6x", "4x^2")
vrai("erreur citée : C ≠ x^2 + 12x", sp.expand(_expr_x("2x^2 + 5x - x^2 - 7x") - _expr_x("x^2 + 12x")) != 0)
ident("4x + x", "5x"); ident("-x + 7x", "6x")
vrai("3x + 2 ≠ 5x", sp.expand(_expr_x("3x+2-5x")) != 0)
vrai("x*x ≠ 2x", sp.expand(_expr_x("x*x - 2x")) != 0)
vrai("2x^2 + 3x^2 ≠ 5x^4", sp.expand(_expr_x("2x^2 + 3x^2 - 5x^4")) != 0)
ident("2x^2 + 3x^2", "5x^2")
valeur("x*x", "3", "9"); valeur("2x", "3", "6")
valeur("3x + 2", "2", "8"); valeur("5x", "2", "10")

# III. Parenthèses
ex(3)
calc("50 - (18 + 7)", "25"); calc("50 - 18 - 7", "25"); calc("50 - (18 - 7)", "39"); calc("50 - 18 + 7", "39")
ident("a + (b - c)", "a + b - c"); ident("a - (b - c + t)", "a - b + c - t")
ident("x + (2x - 5)", "3x - 5"); ident("7 - (x + 4)", "3 - x"); ident("4x - (-3x + 1)", "7x - 1")
ident("-(2x - 3) + (x - 1)", "-x + 2"); ident("-(x - 6)", "-x + 6")
ident("(3x + 2) + (x - 7)", "4x - 5"); ident("(5x - 1) - (2x + 3)", "3x - 4")
ident("8 - (4 - x) + (2x - 6)", "8 - 4 + x + 2x - 6"); ident("8 - 4 + x + 2x - 6", "3x - 2")
ident("-(x^2 - 2x) + (3x^2 - x)", "2x^2 + x"); ident("x/2 - (3x/2 - 2)", "-x + 2")
vrai("erreur citée : B ≠ 5x - 1 - 2x + 3", sp.expand(_expr_x("(5x-1)-(2x+3) - (5x - 1 - 2x + 3)")) != 0)
ident("10 - (x + 3)", "7 - x"); ident("2x - (x - 5)", "x + 5"); ident("-(4 - 3x)", "-4 + 3x")
ident("(4x - 3) - (x - 8) + (2 - 3x)", "7"); ident("3 - (2x - 1) - (x + 4)", "-3x")

# IV. Développer
ex(4)
calc("32*101", "3232"); calc("32*100 + 32*1", "3232"); calc("25*98", "2450"); calc("25*100 - 25*2", "2450")
calc("14*1001", "14014")
ident("4(x + 6)", "4x + 24"); valeur("4(x+6)", "5", "44"); valeur("4x + 24", "5", "44")
ident("k(a + b)", "k*a + k*b", "k a b"); ident("k(a - b)", "k*a - k*b", "k a b")
ident("3(x + 5)", "3x + 15"); ident("-2(x - 4)", "-2x + 8"); ident("x(3x - 1)", "3x^2 - x"); ident("-(1/2)(4x - 6)", "-2x + 3")
ident("-5(2 - x)", "-10 + 5x")
ident("5(2x - 3)", "10x - 15"); ident("-3(x + 4)", "-3x - 12"); ident("2x(x - 5)", "2x^2 - 10x")
ident("4(x + 1) - 3(2x - 5)", "4x + 4 - 6x + 15"); ident("4x + 4 - 6x + 15", "-2x + 19")
ident("(2/3)(6x - 9)", "4x - 6"); ident("-x(2 - x)", "x^2 - 2x")
vrai("erreur citée : D ≠ 4x + 4 - 6x - 15", sp.expand(_expr_x("4(x+1)-3(2x-5) - (4x+4-6x-15)")) != 0)
ident("(x + 4)(x + 3)", "x^2 + 3x + 4x + 12"); ident("x^2 + 3x + 4x + 12", "x^2 + 7x + 12")
calc("(2+4)*(2+3)", "30"); calc("6*5", "30"); calc("2^2 + 7*2 + 12", "30"); calc("4 + 14 + 12", "30")
vrai("figure : rectangle (x+4) sur (x+3) dessiné avec x = 5 unités, 4 et 3", (9, 8) == (5 + 4, 5 + 3))
ident("(a + b)(c + t)", "a*c + a*t + b*c + b*t", "a b c t")
ident("(a - b)(c + t)", "a*c + a*t - b*c - b*t", "a b c t")
ident("(a - b)(c - t)", "a*c - a*t - b*c + b*t", "a b c t")
ident("(x + 5)(x + 2)", "x^2 + 2x + 5x + 10"); ident("x^2 + 2x + 5x + 10", "x^2 + 7x + 10")
ident("(2x - 3)(x + 4)", "2x^2 + 8x - 3x - 12"); ident("2x^2 + 8x - 3x - 12", "2x^2 + 5x - 12")
ident("(x - 1)(3 - x)", "3x - x^2 - 3 + x"); ident("3x - x^2 - 3 + x", "-x^2 + 4x - 3")
ident("(x + 1)(x + 2)", "x^2 + 3x + 2")
ident("(x + 2)(x + 6)", "x^2 + 8x + 12"); ident("(x - 4)(x + 3)", "x^2 - x - 12")
ident("(3x - 1)(2x - 5)", "6x^2 - 15x - 2x + 5"); ident("6x^2 - 15x - 2x + 5", "6x^2 - 17x + 5")
ident("(2 - x)(4x + 1)", "8x + 2 - 4x^2 - x"); ident("8x + 2 - 4x^2 - x", "-4x^2 + 7x + 2")
ident("(x + 3)(x - 1) - x(x + 5)", "x^2 + 2x - 3 - x^2 - 5x"); ident("x^2 + 2x - 3 - x^2 - 5x", "-3x - 3")
valeur("(x-3)(2x+1)", "0", "-3"); valeur("2x^2 - 5x + 3", "0", "3")
vrai("(x-3)(2x+1) ≠ 2x^2 - 5x + 3", sp.expand(_expr_x("(x-3)(2x+1) - (2x^2 - 5x + 3)")) != 0)
ident("(x - 3)(2x + 1)", "2x^2 + x - 6x - 3"); ident("2x^2 + x - 6x - 3", "2x^2 - 5x - 3")

# V. Factoriser
ex(5)
calc("17*23 + 17*77", "1700"); calc("17*(23+77)", "17*100")
calc("4,5*13 - 4,5*3", "45"); calc("4,5*10", "45")
ident("30(2x - 2) + 20(2x - 2)", "50(2x - 2)"); ident("50(2x - 2)", "100x - 100")
ident("30x + 30(x - 2) + 20x + 20(x - 2)", "100x - 100")
valeur("100x - 100", "6", "500"); valeur("100x - 100", "7", "600")
calc("30*6 + 30*4 + 20*6 + 20*4", "500")
ident("6x + 18", "6(x + 3)"); ident("x^2 - 5x", "x(x - 5)"); ident("10x^2 + 4x", "2x(5x + 2)"); ident("7x + 7", "7(x + 1)")
ident("3(x - 2) - x(x - 2)", "(x - 2)(3 - x)"); ident("(x + 1)(x - 3) + 2(x + 1)", "(x + 1)(x - 1)")
ident("5x - 15", "5(x - 3)"); ident("x(x + 2) + 3(x + 2)", "(x + 2)(x + 3)")
ident("(x + 1)(x - 3) + 2(x + 1)", "(x + 1)((x - 3) + 2)")
ident("5x + 20", "5(x + 4)"); ident("12x - 8", "4(3x - 2)"); ident("x^2 + 9x", "x(x + 9)"); ident("6x^2 - 3x", "3x(2x - 1)")
ident("x(2x + 1) + 5(2x + 1)", "(2x + 1)(x + 5)")
ident("(x - 4)(x + 2) - (x - 4)(3x - 1)", "(x - 4)((x + 2) - (3x - 1))"); ident("(x - 4)((x + 2) - (3x - 1))", "(x - 4)(-2x + 3)")
ident("9x - 9", "9(x - 1)"); ident("x^2 + x", "x(x + 1)"); ident("-4x - 8", "-4(x + 2)")
calc("37*58 + 37*42", "3700"); calc("2,5*17 - 2,5*7", "25")
ident("(x + 3)^2 + 4(x + 3)", "(x + 3)(x + 7)")

# VI. Évaluation et soutien
ex(6)
ident("3x - 7 + 5x + 2", "8x - 5"); ident("2x^2 - x + 3x^2 + 4x", "5x^2 + 3x")
ident("(4x - 1) - (x - 6)", "3x + 5")
ident("-3(2x - 5)", "-6x + 15"); ident("(x + 4)(2x - 3)", "2x^2 + 5x - 12")
ident("8x - 12", "4(2x - 3)"); ident("(x - 1)(x + 5) + 3(x - 1)", "(x - 1)(x + 8)")
valeur("(x + 4)(2x - 3)", "-1/2", "-14"); valeur("2x^2 + 5x - 12", "-1/2", "-14"); calc("7/2*(-4)", "-14")
calc("-1/2 + 4", "7/2"); calc("2*(-1/2) - 3", "-4")
vrai("barème : 2 + 2 + 4 + 2 = 10", 2 + 2 + 4 + 2 == 10)
ident("2x + 6x - 3", "8x - 3"); ident("5(x - 2)", "5x - 10"); ident("3x + 12", "3(x + 4)")
ident("(x + 2)(x + 5) - (x + 1)(x + 6)", "4")
ident("x^2 + 7x + 10 - (x^2 + 7x + 6)", "4")
calc("1002*1005 - 1001*1006", "4")

sys.exit(fin("f08"))
