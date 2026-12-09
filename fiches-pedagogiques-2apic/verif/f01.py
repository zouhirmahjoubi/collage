# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S1-1 : Les nombres rationnels (fiches/f01.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
from outils import *


def irred(f, p, q):
    """f vaut exactement p/q, avec q > 0 et p/q irréductible."""
    v = nb(f)
    vrai(f"{f} = {p}/{q} irréductible", v.p == p and v.q == q)


def croissant(*valeurs):
    """Les valeurs (textes) sont rangées dans l'ordre strictement croissant."""
    v = [nb(x) for x in valeurs]
    vrai(" < ".join(valeurs), all(a < b for a, b in zip(v, v[1:])))


def decimal(f):
    """Le rationnel f est un nombre décimal (dénominateur irréductible de la forme 2^i 5^j)."""
    q = nb(f).q
    while q % 2 == 0:
        q //= 2
    while q % 5 == 0:
        q //= 5
    return q == 1


# I. Situation de départ et rappels
ex(1)
calc("(-7)/3", "-7/3"); vrai("-7/3 non décimal", not decimal("-7/3"))
approx("-7/3", "-2,333", 0.0005)
calc("(-9)/4", "-2,25"); vrai("-9/4 décimal", decimal("-9/4"))
calc("-(-3,5)", "3,5"); croissant("-4,2", "-3,9")
calc("(-5)-(+8)", "-13"); calc("-5-8", "-13"); calc("(-2,5)+7", "4,5")
calc("(-6)+(-1,5)", "-7,5"); calc("3-9,5", "-6,5"); calc("(-4)-(-10)", "6")
croissant("-2,5", "-2", "0,5")
calc("(-4)*(-2,5)", "10"); calc("6*(-0,5)", "-3"); calc("(-12)/3", "-4"); calc("(-7,2)/(-0,9)", "8")
calc("(-2)*(-5)*(-1)", "-10")
vrai("(-3)(-1)(-2)(-4) positif", nb("(-3)*(-1)*(-2)*(-4)") > 0)
calc("(-3)*(-7)", "21"); calc("(-15)/5", "-3"); calc("-8+3,5", "-4,5"); calc("2*(-1)*(-4)*(-0,5)", "-4")

# II. Nombre rationnel, signe, opposé
ex(2)
calc("5/4", "1,25"); calc("(-10)/4", "-2,5")
for f in ["1/3", "(-2)/(-3)", "4/(-6)"]:
    vrai(f"{f} non décimal", not decimal(f))
approx("1/3", "0,333", 0.0005); approx("(-2)/(-3)", "0,666", 0.001); approx("4/(-6)", "-0,666", 0.001)
vrai("(-2)/(-3) > 0", nb("(-2)/(-3)") > 0); vrai("4/(-6) < 0", nb("4/(-6)") < 0)
vrai("(-5)/(-2) > 0", nb("(-5)/(-2)") > 0)
calc("-4", "(-4)/1"); calc("0,3", "3/10"); calc("-2,5", "(-25)/10")
calc("1,5/(-0,7)", "15/(-7)")
calc("(-2)/(-3)", "2/3"); calc("4/(-6)", "-4/6"); calc("(-7)/3", "-7/3"); calc("(-1,2)/(-5)", "1,2/5")
calc("-(3/5)", "-3/5"); calc("-((-4)/9)", "4/9"); calc("-(-2/11)", "2/11")
calc("5/(-9)", "-5/9"); calc("(-11)/(-4)", "11/4"); calc("(-6)/13", "-6/13"); calc("-((-2)/7)", "2/7")
vrai("signes exercice 1", nb("5/(-9)") < 0 and nb("(-11)/(-4)") > 0 and nb("(-6)/13") < 0 and nb("-((-2)/7)") > 0)
calc("-(2/7)", "-2/7"); calc("-(-5/3)", "5/3"); calc("-((-1)/(-6))", "-1/6"); calc("-(4/(-11))", "4/11")
calc("2,5/(-0,3)", "25/(-3)"); calc("25/(-3)", "-25/3")
vrai("erreur citée : -(-2/7) ≠ -2/7", nb("-((-2)/7)") != nb("-2/7"))
vrai("V/F 1 : (-3)/(-8) n'est pas négatif", nb("(-3)/(-8)") > 0)
calc("-4/5", "4/(-5)"); calc("(-9)/3", "-3"); vrai("1/3 non décimal", not decimal("1/3"))

# III. Égalité, simplification
ex(3)
calc("12/30", "0,4"); calc("10/25", "0,4"); calc("12/30", "10/25")
calc("(12/6)/(30/6)", "2/5"); calc("(10/5)/(25/5)", "2/5")
calc("12*25", "300"); calc("30*10", "300")
calc("(-6)/8", "-0,75"); calc("9/(-12)", "-0,75"); calc("(-6)*(-12)", "72"); calc("8*9", "72")
calc("3/4", "15/20")
calc("(-3)/4", "(-15)/20"); calc("7*10", "70"); calc("9*8", "72"); vrai("7/9 ≠ 8/10", nb("7/9") != nb("8/10"))
solution("x/6 = -5/3", "-10")
vrai("pgcd(84,120) = 12", __import__("math").gcd(84, 120) == 12)
calc("(-84)/120", "(-7)/10"); calc("(-84)/120", "(-42)/60"); calc("(-42)/60", "(-14)/20"); calc("(-14)/20", "(-7)/10")
irred("(-84)/120", -7, 10); irred("(-15)/25", -3, 5)
irred("18/(-24)", -3, 4); irred("(-45)/(-60)", 3, 4); irred("(-56)/98", -4, 7)
irred("2,4/(-3,6)", -2, 3); irred("150/(-35)", -30, 7)
calc("(-5)/6", "(-35)/42"); calc("8/(-12)", "(-2)/3"); calc("(-12)/15", "(-4)/5")
calc("(-14)*(-15)", "210"); calc("21*10", "210"); calc("(-14)/21", "10/(-15)")
vrai("erreur citée : (-45)/(-60) ≠ -3/4", nb("(-45)/(-60)") != nb("-3/4"))
irred("(-36)/48", -3, 4)
calc("9*10", "90"); calc("(-15)*(-6)", "90"); calc("9/(-15)", "(-6)/10")
calc("3/(-7)", "(-15)/35")

# IV. Droite graduée, comparaison
ex(4)
croissant("-5/4", "-3/4", "-1/2", "3/4", "3/2")
calc("-(-3/4)", "3/4"); calc("-8/4", "-2")
croissant("(-7)/5", "(-2)/5"); calc("4/(-9)", "(-4)/9"); croissant("(-4)/9", "1/9")
croissant("-100/3", "1/50"); croissant("(-5)/8", "(-3)/8")
calc("(-5)/6", "(-15)/18"); calc("(-7)/9", "(-14)/18"); croissant("(-5)/6", "(-7)/9")
calc("-7/3", "(-28)/12"); calc("-9/4", "(-27)/12"); croissant("-7/3", "-9/4")
vrai("7/3 > 9/4", nb("7/3") > nb("9/4"))
calc("2/3", "10/15"); calc("3/5", "9/15"); croissant("3/5", "2/3")
croissant("(-11)/7", "(-9)/7"); croissant("5/(-6)", "1/6"); croissant("5/8", "3/4"); calc("3/4", "6/8")
croissant("(-2)/3", "(-3)/5"); calc("(-2)/3", "(-10)/15"); calc("(-3)/5", "(-9)/15")
croissant("(-4)/5", "7/(-10)"); calc("7/(-10)", "(-7)/10"); calc("(-4)/5", "(-8)/10")
croissant("-5/6", "-2/3", "-1/2", "1/4", "5/12")
for f, p in [("-5/6", -10), ("-2/3", -8), ("-1/2", -6), ("1/4", 3), ("5/12", 5)]:
    calc(f, f"{p}/12")
vrai("erreur citée : -2/3 < -3/5", nb("-2/3") < nb("-3/5"))
# unité 6 carreaux
calc("-3/2*6", "-9"); calc("-7/6*6", "-7"); calc("-2/3*6", "-4"); calc("7/6*6", "7")
croissant("-3/2", "-7/6", "-2/3", "7/6")
calc("3/2*6", "9")  # erreur citée : 3 carreaux au lieu de 9

# V. Évaluation et soutien
ex(5)
calc("(-8)/(-5)", "8/5"); vrai("(-8)/(-5) > 0", nb("(-8)/(-5)") > 0)
calc("3/(-11)", "-3/11"); vrai("3/(-11) < 0", nb("3/(-11)") < 0)
irred("(-42)/56", -3, 4); irred("75/(-100)", -3, 4); irred("(-0,9)/(-2,7)", 1, 3)
calc("(-6)*(-21)", "126"); calc("14*9", "126"); calc("(-6)/14", "9/(-21)")
croissant("-1", "(-3)/4", "(-7)/12", "2/3", "5/6")
for f, p in [("-1", -12), ("-3/4", -9), ("-7/12", -7), ("2/3", 8), ("5/6", 10)]:
    calc(f, f"{p}/12")
croissant("(-5)/8", "(-3)/8")
calc("1/3", "4/12"); calc("1/2", "6/12"); croissant("1/3", "5/12", "1/2")
calc("-2/5", "-12/30"); calc("-1/3", "-10/30"); croissant("-2/5", "-11/30", "-1/3")
vrai("2/3 ≠ 3/4 (difficulté citée)", nb("2/3") != nb("3/4"))
vrai("-5/7 < -3/7 (difficulté citée)", nb("-5/7") < nb("-3/7"))
calc("2/3", "10/15"); vrai("2/3 > 3/5", nb("2/3") > nb("3/5"))
vrai("(-3)/(-4) = 3/4 (difficulté citée)", nb("(-3)/(-4)") == nb("3/4"))

sys.exit(fin("f01"))
