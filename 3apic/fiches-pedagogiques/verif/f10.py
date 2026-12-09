# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-1 : Équations et inéquations (fiches/f10.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...).
ineq() compare l'ensemble des solutions d'une inéquation (sympy) à l'ensemble annoncé."""
import re
import sys
import sympy as sp
from outils import *
from outils import _expr

X = sp.Symbol("x", real=True)
OPS = {"<=": sp.Le, ">=": sp.Ge, "<": sp.Lt, ">": sp.Gt}


def _rel(texte):
    for op in ("<=", ">=", "<", ">"):
        if op in texte:
            g, d = texte.split(op)
            return OPS[op](_expr(g, {"x": X}), _expr(d, {"x": X}))
    raise ValueError(texte)


def ineq(inequation, reponse):
    """reponse : 'x >= 4', 'x < -2' ... ; ensembles de solutions identiques."""
    s1 = sp.solve_univariate_inequality(_rel(inequation), X, relational=False)
    s2 = sp.solve_univariate_inequality(_rel(reponse), X, relational=False)
    vrai(f"{inequation} ⇔ {reponse}", s1 == s2)


def aucune(equation):
    g, d = equation.split("=")
    e = sp.expand(_expr(g, {"x": X}) - _expr(d, {"x": X}))
    vrai(f"{equation} : pas de solution", e.is_number and e != 0)


# Situation-problème et difficultés (page 1)
ex(0)
calc("1200 + 30*30", "2100"); calc("1200 + 30*35", "2250"); calc("1200 + 30*40", "2400")
solution("1200 + 30x = 2220", "34"); calc("2220 - 1200", "1020"); calc("1020/30", "34")
ineq("1200 + 30x <= 2550", "x <= 45"); calc("2550 - 1200", "1350"); calc("1350/30", "45")
solution("3x + 5 = 2", "-1"); vrai("3x = 7 est faux", nb("2-5") != 7)
solution("3x = 12", "4"); ineq("-2x < 6", "x > -3")
solutions("(x-2)(x+3) = 0", "2 ; -3"); solutions("x^2 = 9", "3 ; -3")

# I. Équations du premier degré
ex(1)
solution("3x + 4 = 19", "5"); vrai("x=4 non solution", 3 * 4 + 4 != 19)
solution("2x - 1 = 11", "6")
solution("2x - 6 = 0", "3"); solution("5x + 1 = 3x - 7", "-4"); ident("(5x + 1) - (3x - 7)", "2x + 8")
solution("x + 7 = 3", "-4")
vrai("x^2+1=0 : pas de solution réelle", sp.solve(X**2 + 1, X) == [])
aucune("0*x = 5")
solution("4x - 12 = 0", "3"); solution("3x + 7 = 2x - 5", "-12"); solution("5(x-2) = 3x + 4", "7")
solution("x/2 + 1/3 = x/3 + 1", "4"); ident("6*(x/2 + 1/3)", "3x + 2"); ident("6*(x/3 + 1)", "2x + 6")
solution("sqrt(2)*x - 2 = 0", "sqrt(2)"); calc("2/sqrt(2)", "sqrt(2)")
aucune("2(x+1) - 3 = 2x + 5"); ident("2(x+1) - 3", "2x - 1")
solution("1200 + 30x = 2220", "34"); calc("1200 + 30*34", "2220")
solution("7x - 3 = 4x + 9", "4")
vrai("5(x-2) != 5x-2", sp.expand(5 * (X - 2)) != 5 * X - 2)

# II. Produit nul, x² = a
ex(2)
solutions("(x-3)(x+2) = 0", "3 ; -2"); calc("(-2-3)*0", "0")
solutions("(x-1)(x-4) = 0", "1 ; 4")
solutions("(x-3)(2x+5) = 0", "3 ; -5/2")
ident("x^2 - 4x", "x(x-4)"); solutions("x^2 - 4x = 0", "0 ; 4")
ident("x^2 - 9", "(x-3)(x+3)"); solutions("x^2 - 9 = 0", "3 ; -3")
solutions("x(x+6) = 0", "0 ; -6")
solutions("x^2 = 5", "sqrt(5) ; -sqrt(5)"); solutions("x^2 = -4", ""); solutions("x^2 = 81", "9 ; -9")
solutions("x^2 = 0", "0")
solutions("(x+4)(3x-6) = 0", "-4 ; 2"); solutions("x(5x+1) = 0", "0 ; -1/5")
solutions("x^2 - 16 = 0", "4 ; -4"); solutions("4x^2 = 9", "3/2 ; -3/2"); solutions("x^2 + 7 = 0", "")
ident("(2x-1)^2 - 9", "(2x-4)(2x+2)"); solutions("(2x-1)^2 - 9 = 0", "2 ; -1")
ident("x^2 - 6x", "x(x-6)"); solutions("x^2 = 6x", "0 ; 6")
ident("(x-1)(x+3) - (x-1)(2x+1)", "(x-1)(-x+2)"); solutions("(x-1)(x+3) - (x-1)(2x+1) = 0", "1 ; 2")
solutions("(3x-2)(x+5) = 0", "2/3 ; -5"); solutions("x^2 - 25 = 0", "5 ; -5")
solutions("9x^2 - 4 = 0", "2/3 ; -2/3")

# III. Problèmes
ex(3)
solution("42 + x = 2(12 + x)", "18"); calc("42 + 18", "60"); calc("2*(12+18)", "60")
solution("2(x + x + 5) = 58", "12"); ident("2(x + x + 5)", "4x + 10"); calc("12 + 5", "17")
solution("x + (x+1) + (x+2) = 147", "48"); calc("48 + 49 + 50", "147")
solution("3x + 2(x-3) = 44", "10"); calc("3*10 + 2*7", "44")
solution("(x+3)^2 = x^2 + 39", "5"); ident("(x+3)^2 - x^2", "6x + 9"); calc("8^2 - 5^2", "39")
solution("x + 2x = 51", "17"); solution("x + (x+4) = 36", "16"); calc("16 + 4", "20")

# IV. Inéquations
ex(4)
calc("2*0 - 3", "-3"); calc("2*(-2) - 3", "-7"); calc("2*3,9 - 3", "4,8"); calc("2*4 - 3", "5"); calc("2*5 - 3", "7")
ineq("2x - 3 < 5", "x < 4"); vrai("x=4 solution de 2x-3<=5", 2 * 4 - 3 <= 5)
vrai("x=1 solution de 3x-1>0", 3 * 1 - 1 > 0)
ineq("3x - 7 > 5", "x > 4"); ineq("3x > 12", "x > 4")
ineq("-2x + 1 <= 7", "x >= -3"); ineq("-2x <= 6", "x >= -3")
ineq("-x > 2", "x < -2")
ineq("5x - 3 >= 2x + 9", "x >= 4"); ineq("3x >= 12", "x >= 4")
ineq("4 - 3x < 10", "x > -2"); ineq("-3x < 6", "x > -2")
ineq("2(x-1) <= 5x + 7", "x >= -3"); ineq("-3x <= 9", "x >= -3")
ineq("x/3 - 1 > x/2", "x < -6"); ident("6*(x/3 - 1)", "2x - 6"); ident("6*(x/2)", "3x"); ineq("-x > 6", "x < -6")
calc("3*(-1) + 4", "1"); vrai("1 <= 2", 1 <= 2)
ineq("-x + 5 > 2", "x < 3"); ineq("-x > -3", "x < 3")
ineq("7x - 2 >= 4x + 10", "x >= 4"); ineq("1 - 2x > x + 7", "x < -2")

# V. Problèmes et inéquations
ex(5)
ineq("1200 + 30x <= 2550", "x <= 45"); ineq("30x <= 1350", "x <= 45")
ineq("50 + 2x < 5x", "x > 50/3"); approx("50/3", "16,7", 0.05)
vrai("16 séances : A non moins cher", not (50 + 2 * 16 < 5 * 16)); vrai("17 séances : A moins cher", 50 + 2 * 17 < 5 * 17)
calc("50 + 2*20", "90"); calc("5*20", "100")
ineq("(12 + 9 + x)/3 >= 11", "x >= 12"); ineq("21 + x >= 33", "x >= 12")
ineq("2(x + 6) <= 40", "x <= 14"); ineq("6x >= 48", "x >= 8")
ineq("30 + 0,5x <= 80", "x <= 100"); ineq("0,5x <= 50", "x <= 100")
ineq("50 + 10x < 20x", "x > 5"); vrai("5 h : tarifs égaux", 50 + 10 * 5 == 20 * 5); vrai("6 h : B moins cher", 50 + 10 * 6 < 20 * 6)

# VI. Synthèse, évaluation, soutien
ex(6)
solution("6x - 5 = 2x + 7", "3"); solutions("(2x+1)(x-4) = 0", "-1/2 ; 4")
solutions("x^2 = 12", "2sqrt(3) ; -2sqrt(3)")
ineq("3 - 2x >= 7", "x <= -2")
solution("38 + x = 8 + 12 + x + x", "18"); calc("38 + 18", "56"); calc("8 + 18 + 12 + 18", "56")
ineq("15 + 4x <= 60", "x <= 45/4"); calc("45/4", "11,25"); solution("38 + x = 20 + 2x", "18"); vrai("11 parties : 59 DH <= 60 ; 12 parties : 63 DH > 60", 15 + 4 * 11 <= 60 < 15 + 4 * 12)
solution("2x + 3 = 11", "4"); ineq("-3x > 9", "x < -3")
ident("(x-1)^2 - 4x^2", "(x-1-2x)(x-1+2x)"); ident("(x-1-2x)(x-1+2x)", "(-x-1)(3x-1)")
solutions("(x-1)^2 = 4x^2", "-1 ; 1/3")

sys.exit(fin("f10"))
