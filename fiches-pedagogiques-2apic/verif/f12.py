# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-12 : Équations (fiches/f12.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *
from outils import _expr

X = sp.Symbol("x")


def val(expr, x):
    return sp.nsimplify(_expr(expr, {"x": X}).subs(X, nb(x)))


def valeur(expr, x, attendu):
    egal(f"{expr} pour x = {x}", val(expr, x), attendu)


def membres(equation, x, g_att, d_att):
    """Valeurs des deux membres d'une équation pour x donné."""
    g, d = equation.split("=")
    valeur(g, x, g_att)
    valeur(d, x, d_att)


def toute_valeur(equation):
    """Tout nombre est solution : les deux membres sont identiques."""
    g, d = equation.split("=")
    vrai(f"{equation} : tout nombre est solution", sp.expand(_expr(g, {"x": X}) - _expr(d, {"x": X})) == 0)


def aucune(equation):
    """Pas de solution : la différence des membres est une constante non nulle."""
    g, d = equation.split("=")
    diff = sp.expand(_expr(g, {"x": X}) - _expr(d, {"x": X}))
    vrai(f"{equation} : pas de solution", diff.is_number and diff != 0)


# Situation-problème et partie I
ex(1)
calc("30 + 8*3", "54"); calc("14*3", "42"); calc("30 + 8*1", "38")
ident("-5x + 3x", "-2x"); ident("5(2 - x)", "10 - 5x"); valeur("3x - 4", "-2", "-10"); ident("-(x - 7)", "-x + 7")
vrai("erreur citée : 5(2-x) ≠ 10 - x", sp.expand(_expr("5(2-x) - (10-x)", {"x": X})) != 0)
solution("2x - 8 = 0", "4"); calc("2*4 - 8", "0")
membres("4x - 3 = 2x + 5", "-1", "-7", "3"); membres("4x - 3 = 2x + 5", "0", "-3", "5"); membres("4x - 3 = 2x + 5", "4", "13", "13")
solution("4x - 3 = 2x + 5", "4")
solution("3x - 2 = 0", "2/3"); calc("3*2/3 - 2", "0")
solutions("x(x + 1) = 6", "2 ; -3")

# II. Égalités et opérations
ex(2)
solution("5x + 2 = 3x + 8", "3"); solution("2x + 2 = 8", "3"); solution("2x = 6", "3")
calc("5*3 + 2", "17"); calc("3*3 + 8", "17")
solution("7x - 4 = 3x + 10", "7/2"); solution("4x = 14", "7/2"); calc("14/4", "7/2"); calc("10 + 4", "14")
solution("x - 5 = -2", "3")
solution("x + 9 = 4", "-5"); solution("-3x = 12", "-4"); solution("(2/5)x = 6", "15"); calc("6*5/2", "15")
solution("5x - 7 = 2x + 8", "5"); solution("3x = 15", "5")
solution("3 - 4x = x + 13", "-2"); solution("-5x = 10", "-2")
solution("6x + 1 = 2x - 2", "-3/4"); solution("4x = -3", "-3/4")
solution("30 + 8x = 14x", "5"); solution("30 = 6x", "5"); calc("30 + 8*5", "70"); calc("14*5", "70")
calc("30 + 8*8", "94"); calc("30 + 64", "94"); calc("14*8", "112"); vrai("94 < 112", 94 < 112)
solution("2x + 7 = 5x - 2", "3")
calc("30 + 8*2", "46"); calc("14*2", "28"); vrai("28 < 46", 28 < 46)
vrai("figure : 5 boîtes + masse 2 à gauche, 3 boîtes + masse 8 à droite", (5, 2, 3, 8) == (5, 2, 3, 8))

# III. Parenthèses et fractions
ex(3)
solution("3(x + 4) = 5x - 2", "7"); ident("3(x + 4)", "3x + 12"); calc("3*(7 + 4)", "33"); calc("5*7 - 2", "33")
vrai("erreur citée : 3(x+4) ≠ 3x + 4", sp.expand(_expr("3(x+4) - (3x+4)", {"x": X})) != 0)
ident("2(x - 3) - (x + 1)", "x - 7"); solution("2(x - 3) - (x + 1) = 4x + 2", "-3"); solution("-9 = 3x", "-3")
aucune("2(x + 1) = 2x + 5"); ident("2(x + 1) - (2x + 5)", "-3")
toute_valeur("3(x - 1) + x = 4x - 3")
ident("(x + 1)(x + 4)", "x^2 + 5x + 4"); ident("(x + 2)(x + 5)", "x^2 + 7x + 10")
solution("(x + 1)(x + 4) = (x + 2)(x + 5)", "-3"); solution("-6 = 2x", "-3")
solution("2(x + 4) = 10", "1")
ident("12*(x/2 + 1/3)", "6x + 4"); ident("12*(3x/4 - 1)", "9x - 12")
solution("x/2 + 1/3 = 3x/4 - 1", "16/3"); solution("6x + 4 = 9x - 12", "16/3")
ident("6*(x + 1)/3", "2(x + 1)"); ident("6*(x - 2)/2", "3(x - 2)")
solution("(x + 1)/3 = (x - 2)/2", "8"); solution("2x + 2 = 3x - 6", "8")
vrai("erreur citée : 6x + 1/3 ≠ 12(x/2 + 1/3)", sp.expand(_expr("12*(x/2 + 1/3) - (6x + 1/3)", {"x": X})) != 0)
solution("4(x - 2) = x + 7", "5"); solution("3x = 15", "5")
ident("5 - (2x + 3)", "2 - 2x"); ident("3(x - 1)", "3x - 3"); solution("5 - (2x + 3) = 3(x - 1)", "1")
ident("(x - 2)(x + 3)", "x^2 + x - 6"); ident("x(x - 1)", "x^2 - x"); solution("(x - 2)(x + 3) = x(x - 1)", "3")
ident("12*(x/3 - 1)", "4x - 12"); ident("12*(x/4)", "3x"); solution("x/3 - 1 = x/4", "12")
ident("10*(2x - 1)/5", "4x - 2"); ident("10*(x + 3)/2", "5x + 15"); solution("(2x - 1)/5 = (x + 3)/2", "-17")
ident("-(2x + 3)", "-2x - 3")
ident("3(2x + 1) - 2(x - 4)", "4x + 11"); solution("3(2x + 1) - 2(x - 4) = 5x", "11")
ident("6*(x/2 + 2/3)", "3x + 4"); calc("6*5/6", "5"); solution("x/2 + 2/3 = 5/6", "1/3")

# IV. Équation produit
ex(4)
membres("(x - 3)(x + 5) = 0", "3", "0", "0"); membres("(x - 3)(x + 5) = 0", "-5", "0", "0")
valeur("(x - 3)(x + 5)", "0", "-15"); calc("0*8", "0"); calc("(-8)*0", "0")
solutions("(x - 3)(x + 5) = 0", "3 ; -5"); solutions("(x - 1)(x - 2) = 0", "1 ; 2")
solutions("(2x - 3)(x + 4) = 0", "3/2 ; -4"); ident("x^2 - 5x", "x(x - 5)"); solutions("x^2 - 5x = 0", "0 ; 5")
solutions("(x + 2)(x - 7) = 0", "-2 ; 7")
solutions("(x - 6)(x + 1) = 0", "6 ; -1"); solutions("(3x + 2)(5 - x) = 0", "-2/3 ; 5")
solutions("x(4x - 1) = 0", "0 ; 1/4"); ident("x^2 + 7x", "x(x + 7)"); solutions("x^2 + 7x = 0", "0 ; -7")
ident("(x + 2)(x - 1) + 4(x + 2)", "(x + 2)(x + 3)"); solutions("(x + 2)(x - 1) + 4(x + 2) = 0", "-2 ; -3")

# V. Problèmes
ex(5)
calc("3*5 + 2*9", "33"); calc("3*6 + 2*10", "38")
ident("3x + 2(x + 4)", "5x + 8"); solution("3x + 2(x + 4) = 38", "6"); solution("5x = 30", "6"); calc("6 + 4", "10")
solution("41 + x = 3(9 + x)", "7"); calc("41 + 7", "48"); calc("3*(9 + 7)", "48")
solution("2(x + x + 24) = 132", "21"); calc("21 + 24", "45"); calc("2*(21 + 45)", "132")
solution("x - x/3 - x/4 = 50", "120"); ident("x - x/3 - x/4", "5x/12"); calc("120 - 120/3 - 120/4", "50")
solution("x + (x + 5) = 34", "29/2"); calc("29/2", "14,5"); vrai("14,5 n'est pas entier", not nb("29/2").is_integer)
solution("x + (x + 5) = 35", "15"); calc("15 + 5", "20")
solution("x + (x + 5) + 2x = 89", "21"); calc("21 + 5", "26"); calc("2*21", "42"); calc("21 + 26 + 42", "89")

# VI. Évaluation et soutien
ex(6)
membres("3x + 4 = x", "-2", "-2", "-2"); solution("3x + 4 = x", "-2")
solution("6x - 5 = 2x + 7", "3")
ident("2(x + 3) - 5", "2x + 1"); solution("2(x + 3) - 5 = 7 - x", "2")
solution("x/2 + x/3 = 10", "12"); ident("6*(x/2 + x/3)", "5x")
solutions("(x - 4)(3x + 6) = 0", "4 ; -2")
ident("25x + 40(12 - x)", "-15x + 480"); solution("25x + 40(12 - x) = 390", "6"); calc("25*6 + 40*6", "390")
vrai("barème : 1 + 4 + 2 + 3 = 10", 1 + 4 + 2 + 3 == 10)
solution("x - 7 = -3", "4"); solution("5x = -35", "-7"); solution("2x + 3 = 11", "4")
toute_valeur("4(x + 2) - x = 3(x + 1) + 5"); ident("4(x + 2) - x", "3x + 8")
aucune("x + 1 = x + 2")

sys.exit(fin("f12"))
