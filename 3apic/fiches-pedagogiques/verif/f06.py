# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S1-6 : Ordre et opérations (fiches/f06.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...).

Encadrements : enc() calcule les bornes exactes (min et max sur les sommets du pavé, valables
pour les expressions monotones en chaque variable : somme, différence, produit, quotient dont
le dénominateur ne s'annule pas) ; contient() contrôle sur une grille qu'un encadrement
obtenu par la méthode du cours (pas forcément optimal) est juste."""
import sys
import itertools
import sympy as sp
from outils import *


def _dom(domaines):
    return {sp.Symbol(k): (nb(a), nb(b)) for k, (a, b) in domaines.items()}


def enc(expr, domaines, bas, haut):
    """Encadrement optimal : bas = min et haut = max de expr sur les sommets."""
    d = _dom(domaines)
    e = sp.sympify(expr.replace("^", "**"), locals={str(k): k for k in d})
    vals = [e.subs(dict(zip(d, c))) for c in itertools.product(*d.values())]
    mn, mx = min(vals), max(vals)
    vrai(f"{bas} <= {expr} <= {haut} sur {domaines}", sp.simplify(mn - nb(bas)) == 0 and sp.simplify(mx - nb(haut)) == 0)


def contient(expr, domaines, bas, haut, n=12):
    """Toutes les valeurs de expr sur une grille du pavé sont dans [bas ; haut]."""
    d = _dom(domaines)
    e = sp.sympify(expr.replace("^", "**"), locals={str(k): k for k in d})
    grilles = [[a + (b - a) * sp.Rational(i, n) for i in range(n + 1)] for a, b in d.values()]
    ok = all(nb(bas) <= e.subs(dict(zip(d, c))) <= nb(haut) for c in itertools.product(*grilles))
    vrai(f"{expr} dans [{bas} ; {haut}] sur {domaines}", ok)


def inf(g, d):
    vrai(f"{g} < {d}", nb(g) < nb(d))


# Situation-problème et difficultés (page 1)
ex(0)
D = {"L": ("24,3", "24,4"), "l": ("15,6", "15,7")}
calc("2*(24,3 + 15,6)", "79,8"); calc("2*(24,4 + 15,7)", "80,2")
enc("2*(L + l)", D, "79,8", "80,2")
enc("L*l", D, "379,08", "383,08")
calc("24,3*15,6", "379,08"); calc("24,4*15,7", "383,08")
vrai("8 rouleaux = 80 m < 80,2 m ; 9 rouleaux = 90 m >= 80,2", 8 * 10 < nb("80,2") <= 9 * 10)
vrai("-3a <= -3b faux pour a=1, b=2", not (-3 * 1 <= -3 * 2))
enc("1/x", {"x": (2, 4)}, "1/4", "1/2")

# I. Comparaison
ex(1)
inf("12/7", "15/7"); inf("-12/7", "15/14"); calc("5/4", "10/8"); inf("10/8", "11/8"); inf("6/11", "6/5")
calc("4/35 - 2/15", "(12-14)/105"); calc("4/35 - 2/15", "-2/105"); inf("4/35", "2/15")
calc("(2sqrt(3)-4) - (sqrt(3)-5)", "sqrt(3)+1"); inf("sqrt(3)-5", "2sqrt(3)-4")
ident("(y-3) - y", "-3")
calc("15/14 - 12/7", "-9/14"); inf("15/14", "12/7")
calc("(7+sqrt(2)) - (-3sqrt(2)-1)", "4sqrt(2)+8"); inf("-3sqrt(2)-1", "7+sqrt(2)")
calc("(5sqrt(3)+4) - (sqrt(3)-1)", "4sqrt(3)+5"); inf("sqrt(3)-1", "5sqrt(3)+4")
calc("2/3 - 5/7", "(14-15)/21"); calc("2/3 - 5/7", "-1/21"); inf("2/3", "5/7")
calc("3/8 - 5/12", "(9-10)/24"); calc("3/8 - 5/12", "-1/24"); inf("3/8", "5/12")
ident("(a+2) - a", "2")
egal("périmètre 24,3 / 15,6", nb("2*(24,3+15,6)"), "79,8")

# II. Ordre et addition, multiplication
ex(2)
inf("3+2", "5+2"); inf("3-10", "5-10"); inf("3*2", "5*2"); inf("5*(-2)", "3*(-2)")
calc("3*(-2)", "-6"); calc("5*(-2)", "-10"); inf("-3*7", "-3*4")
ident("a + 4 - 3", "a + 1"); ident("a + 3 + b + 4", "a + b + 7")
ident("a*c - b*c", "c(a - b)")
calc("3*4/3", "4"); calc("sqrt(3)*2sqrt(6)", "2sqrt(18)"); calc("2sqrt(18)", "6sqrt(2)")
contient("3*x + 2*y", {"x": (2, 50), "y": (3, 50)}, "12", "250")
vrai("x>=2, y>=3 => 3x+2y >= 12 (3x>=6, 2y>=6)", 3 * 2 == 6 and 2 * 3 == 6 and 6 + 6 == 12)
calc("-3*4 + 1", "-11"); calc("-3*4", "-12")
# a <= b : contrôles numériques des comparaisons écrites (a=1, b=2)
for a_, b_ in [(1, 2), (-3, 5), (sp.Rational(1, 2), sp.Rational(3, 4))]:
    vrai("2a-3 <= 2b-3", 2 * a_ - 3 <= 2 * b_ - 3)
    vrai("-5a+1 >= -5b+1", -5 * a_ + 1 >= -5 * b_ + 1)
    vrai("-4a+3 >= -4b+3", -4 * a_ + 3 >= -4 * b_ + 3)
    vrai("a/2+1 <= b/2+1", a_ / 2 + 1 <= b_ / 2 + 1)
    vrai("4-a >= 4-b", 4 - a_ >= 4 - b_)

# III. Inverse, carré, racine carrée
ex(3)
inf("1/4", "1/2"); calc("(-3)^2", "9"); calc("(-2)^2", "4"); inf("sqrt(4)", "sqrt(9)")
inf("1/7", "1/5"); inf("1/11", "1/5")
inf("1/sqrt(7)", "1/sqrt(5)")
vrai("1 + 2sqrt(3) > 0", nb("1+2sqrt(3)") > 0)
contient("-5/(x + 2*sqrt(3)) - (-5/(1 + 2*sqrt(3)))", {"x": (1, 20)}, "0", "100")
calc("(2sqrt(2))^2", "8"); calc("3^2", "9"); inf("2sqrt(2)", "3")
calc("(3sqrt(2))^2", "18"); calc("(2sqrt(5))^2", "20"); inf("3sqrt(2)", "2sqrt(5)"); inf("-2sqrt(5)", "-3sqrt(2)")
calc("(3sqrt(3))^2", "27"); calc("(4sqrt(2))^2", "32"); inf("3sqrt(3)", "4sqrt(2)")
calc("(6sqrt(3))^2", "108"); inf("sqrt(91)", "6sqrt(3)"); inf("-6sqrt(3)", "-sqrt(91)")
inf("sqrt(3)+4", "sqrt(5)+4")
calc("(2sqrt(7))^2", "28"); calc("5^2", "25"); inf("5", "2sqrt(7)"); inf("1/(2sqrt(7))", "1/5")
calc("(2sqrt(6))^2", "24"); inf("2sqrt(6)", "5")

# IV. Somme, opposé, différence
ex(4)
enc("L + l", D, "39,9", "40,1")
enc("x + y", {"x": (2, 5), "y": (-3, -1)}, "-1", "4")
enc("-x", {"x": (-4, 3)}, "-3", "4"); enc("-x", {"x": (1, 6)}, "-6", "-1")
D1 = {"x": (1, 3), "y": (-2, 5)}
enc("x + y", D1, "-1", "8"); enc("-x", D1, "-3", "-1"); enc("2*x + 1", D1, "3", "7"); enc("-3*y", D1, "-15", "6")
enc("-y", {"y": (-4, 2)}, "-2", "4"); enc("x - y", {"x": (3, 8), "y": (-4, 2)}, "1", "12")
enc("-y", D1, "-5", "2"); enc("x - y", D1, "-4", "5"); enc("2*x", D1, "2", "6"); enc("2*x - 3*y", D1, "-13", "12")
D2 = {"u": ("1,41", "1,42"), "v": ("1,73", "1,74")}
enc("u + v", D2, "3,14", "3,16"); enc("v - u", D2, "0,31", "0,33")
vrai("1,41 <= sqrt(2) <= 1,42", nb("1,41") <= sp.sqrt(2) <= nb("1,42"))
vrai("1,73 <= sqrt(3) <= 1,74", nb("1,73") <= sp.sqrt(3) <= nb("1,74"))
D3 = {"a": (2, 5), "b": (-1, 4)}
enc("a + b", D3, "1", "9"); enc("a - b", D3, "-2", "6"); enc("3*a - 2*b", D3, "-2", "17")

# V. Produit, inverse, quotient
ex(5)
enc("x*y", {"x": (3, 7), "y": (1, 4)}, "3", "28")
enc("-y", {"y": (-5, -2)}, "2", "5"); enc("-x*y", {"x": (4, 8), "y": (-5, -2)}, "8", "40")
enc("x*y", {"x": (4, 8), "y": (-5, -2)}, "-40", "-8")
enc("x*y", {"x": (2, 3), "y": (4, 6)}, "8", "18"); enc("x^2", {"x": (2, 3)}, "4", "9")
D4 = {"x": (1, 2), "y": (-3, -1)}
enc("-y", D4, "1", "3"); enc("-x*y", D4, "1", "6"); enc("x*y", D4, "-6", "-1")
enc("1/x", {"x": (2, 4)}, "1/4", "1/2"); enc("1/z", {"z": (-5, -2)}, "-1/2", "-1/5")
enc("1/x", {"x": (5, 10)}, "1/10", "1/5")
vrai("z=-4 : -1/2 <= 1/z <= -1/5", nb("-1/2") <= nb("-1/4") <= nb("-1/5"))
enc("1/y", {"y": (2, 3)}, "1/3", "1/2"); enc("x/y", {"x": (6, 10), "y": (2, 3)}, "2", "5")
D5 = {"x": (2, 5), "y": (-4, -2)}
enc("-y", D5, "2", "4"); enc("-1/y", D5, "1/4", "1/2"); enc("-x/y", D5, "1/2", "5/2"); enc("x/y", D5, "-5/2", "-1/2")
enc("x/y", {"x": (4, 6), "y": (2, 3)}, "4/3", "3")
D6 = {"x": (2, 4), "y": (1, 5)}
enc("1/y", D6, "1/5", "1"); enc("x/y", D6, "2/5", "4")
D7 = {"x": (2, 4), "z": (-5, -2)}
enc("-z", D7, "2", "5"); enc("-1/z", D7, "1/5", "1/2"); enc("-x/z", D7, "2/5", "2"); enc("x/z", D7, "-2", "-2/5")
vrai("encadrement faux 2 <= x/y <= 4/5 (bornes inversées)", nb("2/1") > nb("4/5"))
# Exercice 1
E1 = {"a": (2, 3), "b": (-4, -3)}
enc("a + b", E1, "-2", "0"); enc("-b", E1, "3", "4"); enc("a - b", E1, "5", "7")
enc("-a*b", E1, "6", "12"); enc("a*b", E1, "-12", "-6")
enc("-1/b", E1, "1/4", "1/3"); enc("-a/b", E1, "1/2", "1"); enc("a/b", E1, "-1", "-1/2")
# Exercice 2
E2 = {"a": (6, 8), "b": (-4, -2), "c": (-3, 5)}
enc("a^2", E2, "36", "64"); enc("b^2", E2, "4", "16")
enc("2*b", E2, "-8", "-4"); enc("-4*c", E2, "-20", "12"); enc("a + 2*b - 4*c", E2, "-22", "16")
enc("a + b", E2, "2", "6"); calc("1/16", "1/16"); calc("2*(1/16)", "1/8"); calc("6*(1/4)", "3/2")
contient("(a + b)/b^2", {"a": (6, 8), "b": (-4, -2)}, "1/8", "3/2")
enc("1/y", {"y": (3, 4)}, "1/4", "1/3"); enc("x/y", {"x": (1, 2), "y": (3, 4)}, "1/4", "2/3")
D8 = {"x": (3, 5), "y": (-2, -1)}
enc("x*y", D8, "-10", "-3"); enc("x/y", D8, "-5", "-3/2")

# VI. Synthèse, évaluation, soutien
ex(6)
calc("5/6 - 7/9", "1/18"); inf("7/9", "5/6")
calc("(4sqrt(3))^2", "48"); calc("7^2", "49"); inf("4sqrt(3)", "7")
S = {"x": (1, 2), "y": (-3, -2)}
enc("x + y", S, "-2", "0"); enc("x - y", S, "3", "5"); enc("x*y", S, "-6", "-2"); enc("x/y", S, "-1", "-1/3")
enc("2*x - 1", {"x": (3, 4)}, "5", "7"); enc("-x", {"x": (3, 4)}, "-4", "-3")
enc("1/u", {"u": ("1,41", "1,42")}, "1/1,42", "1/1,41")
vrai("0,70 <= 1/1,42 et 1/1,41 <= 0,71", nb("0,70") <= nb("1/1,42") and nb("1/1,41") <= nb("0,71"))
vrai("0,70 <= 1/sqrt(2) <= 0,71", nb("0,70") <= 1 / sp.sqrt(2) <= nb("0,71"))

sys.exit(fin("f06"))
