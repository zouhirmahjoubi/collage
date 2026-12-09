# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-12 : Équations (fiches/f12.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
from outils import *

def membres(eq, x):
    """Valeurs exactes des deux membres de l'équation pour x donné."""
    g, d = eq.split("=")
    return nb(g.replace("x", f"({x})")), nb(d.replace("x", f"({x})"))

# I. Égalité et équation (situation de la balance)
ex(1)
calc("3*5+2", "17"); vrai("17 != 14", 17 != 14); calc("3*4+2", "14"); calc("3*3+2", "11")
solution("3x+2=14", "4")
calc("3*4", "12"); vrai("3+4 != 12", 3 + 4 != 12)
calc("3*7-1", "20"); calc("2,5+4*2", "10,5"); vrai("2,5+4*2 != 13", nb("2,5+4*2") != 13)
calc("(-3)*(-4)", "12"); calc("15/(-3)+8", "3")
solution("2y-1=9", "5", "y"); solution("7a=56", "8", "a"); solution("t/3=4", "12", "t")
calc("2*4+3", "11"); calc("2*5+3", "13")
for eq, v, ok in [("4x-5=7", "3", True), ("3x+10=4", "-2", True), ("2x+1=3x-3", "5", False),
                  ("6-2x=3", "1,5", True), ("x/2+7=9", "-4", False)]:
    g, d = membres(eq, v)
    vrai(f"{v} solution de {eq} : {ok}", (g == d) == ok)
vrai("membres 11 et 12", membres("2x+1=3x-3", 5) == (11, 12))
vrai("membres 5 et 9", membres("x/2+7=9", -4) == (5, 9))
calc("5*3-8", "7"); calc("5*2-8", "2"); calc("5*4-8", "12"); solution("5x-8=7", "3")

# II. x + a = b, x - a = b
ex(2)
solution("x+5=12", "7"); solution("x-3=8", "11"); solution("x+9=20", "11")
solution("x+7=19", "12"); solution("x-6=-10", "-4"); calc("-4-6", "-10"); solution("x-8=15", "23")
solution("x+4,5=10", "5,5"); solution("x+9=-3", "-12"); solution("-6+x=2", "8")
solution("x-2,7=4,3", "7"); solution("12=x-9", "21")
solution("x+(-5)=11", "16"); solution("x-(-3)=5", "2"); solution("x+13=13", "0")

# III. ax = b, x/a = b, ax + b = c
ex(3)
solution("3x=12", "4"); solution("x/4=2,5", "10"); solution("2x=9", "4,5")
solution("5x=35", "7"); solution("4x=-18", "-4,5"); calc("4*(-4,5)", "-18"); solution("x/3=-5", "-15")
solution("x/2=8", "16")
solution("-3x=27", "-9"); solution("0,5x=6", "12"); solution("2,5x=10", "4"); solution("x/4=6", "24")
solution("x/(-2)=7", "-14"); solution("x/10=2,3", "23")
solution("3x-5=13", "6"); calc("3*6-5", "13")
solution("2x+7=19", "6"); solution("5x-4=21", "5"); solution("4x+9=1", "-2"); solution("-2x+3=11", "-4")
solution("7-3x=13", "-2"); solution("3x+2x=45", "9"); solution("2(x+3)=14", "4")
solution("5x-3=22", "5"); solution("-2x=10", "-5"); solution("x/4=3", "12")
vrai("erreurs citées : 19/5 = 3,8 n'est pas solution", membres("5x-3=22", "3,8") != (22, 22))

# IV. Problèmes
ex(4)
solution("3x+4,50=31,50", "9"); calc("3*9+4,50", "31,50")
solution("150+120x=990", "7"); calc("150+120*7", "990")
solution("2x+9=31", "11"); calc("11+11+9", "31")
solution("x+2x+x+20=180", "40"); calc("2*40", "80"); calc("40+20", "60"); calc("40+80+60", "180")
solution("x+(x+26)=50", "12"); calc("12+26", "38")
solution("2(x+4+x)=38", "7,5"); calc("7,5+4", "11,5"); calc("2*(11,5+7,5)", "38")
solution("x+2x+(x+15)=95", "20"); calc("2*20", "40"); calc("20+15", "35"); calc("20+40+35", "95")

# V. Synthèse, évaluation, soutien
ex(5)
solution("x+4=9", "5"); solution("6x=30", "5")
vrai("-3 solution de 2x+11=5", membres("2x+11=5", -3) == (5, 5))
vrai("-3 non solution de x/3-1=0 (membre gauche -2)", membres("x/3-1=0", -3) == (-2, 0))
solution("x+8=3", "-5"); solution("x-4,5=2", "6,5"); solution("6x=-42", "-7"); solution("x/5=1,2", "6")
solution("4x-7=13", "5"); solution("9-2x=1", "4")
solution("x+3x=64", "16"); calc("3*16", "48")
solution("x+12=20", "8"); solution("3x=21", "7"); solution("2x+1=9", "4")
solution("5x+3=2x+18", "5"); solution("3x+3=18", "5"); calc("5*5+3", "28"); calc("2*5+18", "28")

sys.exit(fin("f12"))
