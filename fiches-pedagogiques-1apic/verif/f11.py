# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-11 : Calcul littéral : développement et
factorisation (fiches/f11.tex). Les numéros ex() suivent les parties (I = 1, II = 2, ...)."""
import sys
from outils import *

def val(expr, x):
    """Valeur exacte d'une expression en x pour x donné (texte à la française)."""
    return nb(expr.replace("x", f"({x})"))

# I. Expression littérale, situation
ex(1)
calc("4*8", "32"); calc("2*(8+3+8+2)", "42"); calc("2*(11+10)", "42"); calc("11*10", "110")
calc("4*5", "20")
ident("2*(x+3+x+2)", "4x+10")
calc("3*2+5", "11")
ident("y*7*y", "7y^2"); ident("4*a*a", "4a^2"); ident("y*y*y", "y^3")
for x, a, b, c in [(2, 11, 8, 4), (5, 20, 35, 16)]:
    egal(f"A({x})", val("3x+5", x), str(a)); egal(f"B({x})", val("x^2+2x", x), str(b))
    egal(f"C({x})", val("4(x-1)", x), str(c))
egal("2x pour x=10", val("2x", 10), "20"); egal("3x+4", val("3x+4", 10), "34"); egal("5(x+7)", val("5(x+7)", 10), "85")
vrai("5(x+7) != 5x+7 pour x=10", val("5(x+7)", 10) != val("5x+7", 10))

# II. Réduire
ex(2)
calc("4+3*1", "7"); calc("7*1", "7"); calc("4+3*2", "10"); calc("7*2", "14")
ident("3x+5x", "8x")
ident("2*x*7", "14x"); ident("y*5", "5y"); ident("b*b*4*b", "4b^3"); ident("t*t*6", "6t^2"); ident("3*a*4", "12a")
ident("3*4x", "12x"); ident("2x*5", "10x"); ident("4a*3a", "12a^2"); ident("2x*3y", "6x*y")
ident("0,5*8y", "4y"); ident("3a*2a*a", "6a^3")
ident("4y^2-6y^2", "-2y^2"); ident("8x-5+2x+15", "10x+10"); ident("-5y-2-4y+7+y^2", "y^2-9y+5")
ident("9a-4a", "5a")
ident("6x-5+2x-1", "8x-6"); ident("3*x*5+2x-1", "17x-1"); ident("-7x+2+7x-3+4x", "4x-1")
ident("2x^2-4x+x^2+5-3x+x^2+1", "4x^2-7x+6"); ident("4x+2x^2+x+3x^2", "5x^2+5x")
egal("3x+2 (x=2)", val("3x+2", 2), "8"); egal("5x (x=2)", val("5x", 2), "10")
egal("x*x (x=3)", val("x*x", 3), "9"); egal("2x (x=3)", val("2x", 3), "6")
ident("x+x", "2x"); ident("5x-x", "4x")

# III. Développer
ex(3)
calc("10-(1+4)", "5"); calc("10-1-4", "5"); calc("10-1+4", "13"); ident("10-(x+4)", "6-x")
ident("-(x-3)", "-x+3")
ident("x+(3+y)", "x+y+3"); ident("8-(x-3)", "11-x"); ident("2x-(x-7)", "x+7"); ident("(4a+1)-(a+1)", "3a")
ident("5+(x-2)", "x+3")
calc("3*(5+2)", "21"); calc("3*5+3*2", "21"); calc("4*(10+3)", "40+12")
ident("2(x+1)", "2x+2"); ident("7(x-4)", "7x-28"); ident("-3x(x-1)", "-3x^2+3x"); ident("5(2a-1)", "10a-5")
ident("3(x+2)", "3x+6"); ident("x(x+3)", "x^2+3x"); ident("0,5(4x+6)", "2x+3")
ident("3(x+4)+2(x+1)", "5x+14"); ident("6(x+2)-2(x+5)", "4x+2"); ident("6x+12-2x-10", "4x+2")
ident("(a+b)(c+d)", "a*c+a*d+b*c+b*d", variables="a b c d x y")
ident("(x+1)(x-2)", "x^2-x-2"); ident("(x+3)(x+2)", "x^2+5x+6")
egal("x^2+5x+6 (x=8)", val("x^2+5x+6", 8), "110"); calc("64+40+6", "110"); calc("8*8 + 3*8 + 2*8 + 6", "11*10")
ident("(x+2)(x+5)", "x^2+7x+10"); ident("(a+3)(2a+1)", "2a^2+7a+3"); ident("(x+4)(y+1)", "x*y+x+4y+4")
ident("(2x+1)(3x+2)", "6x^2+7x+2"); ident("(x-2)(x+7)", "x^2+5x-14")
calc("(5+4)*3-12", "15"); calc("(2,5+4)*3-12", "7,5"); ident("3(x+4)-12", "3x")
vrai("figure à l'échelle x = 8 (16 mm) : 3 -> 6 mm, 2 -> 4 mm", (16 / 8 * 3, 16 / 8 * 2) == (6, 4))

# IV. Factoriser
ex(4)
calc("17*23+17*77", "1700"); calc("8*13-8*3", "80")
ident("3x+3y", "3(x+y)"); ident("a^2+4a", "a(a+4)"); ident("15x-25y+5", "5(3x-5y+1)")
ident("5x+15", "5(x+3)"); ident("7a-14", "7(a-2)"); ident("12y+8", "4(3y+2)"); ident("x^2+4x", "x(x+4)")
ident("6a^2-9a", "3a(2a-3)"); ident("2x(x+1)+3(x+1)", "(x+1)(2x+3)")
ident("4x+8y+12", "4(x+2y+3)"); ident("3x+3", "3(x+1)"); calc("25*47+25*53", "2500")

# V. Identités remarquables
ex(5)
ident("(a+b)^2", "a^2+2a*b+b^2"); ident("(a-b)^2", "a^2-2a*b+b^2"); ident("(a+b)(a-b)", "a^2-b^2")
calc("(3+1)^2", "16"); calc("9+6+1", "16")
ident("(x+3)^2", "x^2+6x+9"); ident("(4-y)^2", "16-8y+y^2"); ident("(x-5)(x+5)", "x^2-25")
ident("(y+1)^2", "y^2+2y+1")
ident("(x+7)^2", "x^2+14x+49"); ident("(8-y)^2", "64-16y+y^2"); ident("(2x+3)^2", "4x^2+12x+9")
ident("(b-4)(b+4)", "b^2-16"); ident("(2a+5)(2a-5)", "4a^2-25")
calc("101^2", "10201"); calc("99^2", "9801"); calc("49*51", "2499"); calc("31^2", "961")
egal("(x+3)^2 pour x=1", val("(x+3)^2", 1), "16"); egal("x^2+9 pour x=1", val("x^2+9", 1), "10")

# VI. Synthèse, évaluation, soutien
ex(6)
ident("2x+5x", "7x"); ident("2(x-3)", "2x-6")
egal("A(3)", val("2x^2-3x+1", 3), "10"); egal("A(0,5)", val("2x^2-3x+1", "0,5"), "0")
ident("5x+3-2x+4", "3x+7"); ident("3x*4x", "12x^2")
ident("4(2x-3)", "8x-12"); ident("(x+3)(x-1)", "x^2+2x-3"); ident("(x-6)^2", "x^2-12x+36")
ident("6x+18", "6(x+3)"); ident("x^2-5x", "x(x-5)"); ident("7(y+1)+y(y+1)", "(y+1)(7+y)")
ident("8-(x-3)", "11-x"); ident("2x-(x-7)", "x+7")
ident("(x+3)(x+2)-x(x+5)", "6"); calc("1003*1002-1000*1005", "6")

sys.exit(fin("f11"))
