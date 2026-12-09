# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-5 : Systèmes de deux équations du premier degré
à deux inconnues (fiches/f14.tex). Les numéros ex() suivent les parties de la fiche (I = 1, ...).
Les figures TikZ sont contrôlées : expressions tracées et point d'intersection."""
import sys
from pathlib import Path
import sympy as sp
from outils import *
from outils import _expr

TEX = (Path(__file__).resolve().parent.parent / "fiches" / "f14.tex").read_text(encoding="utf-8")
x, y = sp.symbols("x y")


def verifie(eq, couple, attendu=True):
    """Le couple (x0, y0) vérifie (ou non) l'équation eq."""
    g, d = eq.split("=")
    loc = {"x": x, "y": y}
    x0, y0 = (nb(c) for c in couple)
    ok = sp.simplify((_expr(g, loc) - _expr(d, loc)).subs({x: x0, y: y0})) == 0
    vrai(f"{couple} {'vérifie' if attendu else 'ne vérifie pas'} {eq}", ok == attendu)


def reduite(eq, attendu):
    """ax + by = c s'écrit y = attendu."""
    g, d = eq.split("=")
    loc = {"x": x, "y": y}
    sol = sp.solve(sp.Eq(_expr(g, loc), _expr(d, loc)), y)
    vrai(f"{eq} ⇔ y = {attendu}", len(sol) == 1 and sp.expand(sol[0] - _expr(attendu, {"x": x})) == 0)


def nombre_solutions(eq1, eq2, n):
    loc = {"x": x, "y": y}
    eqs = [sp.Eq(_expr(e.split("=")[0], loc), _expr(e.split("=")[1], loc)) for e in (eq1, eq2)]
    sol = sp.solve(eqs, [x, y], dict=True)
    if n == 0:
        ok = sol == []
    elif n == 1:
        ok = len(sol) == 1 and len(sol[0]) == 2
    else:   # infinité : solution paramétrée (une seule inconnue fixée)
        ok = len(sol) == 1 and len(sol[0]) == 1
    vrai(f"{eq1} ; {eq2} : {n} solution(s)", ok)


def dans_tex(fragment):
    vrai(f"figure : « {fragment} » présent", fragment in TEX)


# I. Système, couple solution
ex(1)
verifie("2x + y = 31", ("10", "11")); verifie("x + 3y = 38", ("10", "11"), False); calc("10 + 3*11", "43")
for c in [("10", "11"), ("11", "9"), ("12", "7"), ("15", "1")]:
    verifie("2x + y = 31", c)
systeme("2x + y = 31", "x + 3y = 38", "11", "9")
verifie("x + y = 3", ("2", "1")); verifie("2x - y = 3", ("2", "1")); systeme("x + y = 3", "2x - y = 3", "2", "1")
verifie("x + y = 3", ("3", "0")); verifie("2x - y = 3", ("3", "0"), False)
verifie("3x + y = 6", ("1", "3")); verifie("x - 2y = 2", ("1", "3"), False); calc("1 - 6", "-5")
verifie("3x + y = 6", ("0", "-1"), False); verifie("x - 2y = 2", ("0", "-1"))
systeme("3x + y = 6", "x - 2y = 2", "2", "0")
systeme("x + 2y = 2", "3x - y = 13", "4", "-1")

# II. Substitution
ex(2)
solution("x + 3(31 - 2x) = 38", "11"); calc("31 - 2*11", "9"); calc("2*11 + 9", "31"); calc("11 + 3*9", "38")
systeme("x - 2y = 1", "3x + y = 10", "3", "1"); solution("3(1 + 2y) + y = 10", "1", "y")
systeme("x + y = 7", "2x - y = 5", "4", "3")
systeme("2x + y = 4", "3x - 2y = 13", "3", "-2"); ident("3x - 2(4 - 2x)", "7x - 8")
systeme("x - 3y = -5", "4x + y = 6", "1", "2"); ident("4(3y - 5) + y", "13y - 20", "y")
systeme("y = 2x - 1", "x + y = 5", "2", "3")
systeme("3x + y = 1", "5x + 2y = 3", "-1", "4")
systeme("x + 4y = 0", "2x - y = 9", "4", "-1")

# III. Combinaison linéaire
ex(3)
systeme("x + y = 10", "x - y = 4", "7", "3")
systeme("3x + 2y = 7", "5x - 3y = -1", "1", "2")
ident("3(3x + 2y) + 2(5x - 3y)", "19x", "x y"); calc("3*7 + 2*(-1)", "19")
systeme("2x + 3y = 4", "3x + 4y = 5", "-1", "2")
ident("4(2x + 3y) - 3(3x + 4y)", "-x", "x y"); calc("16 - 15", "1")
ident("3(2x + 3y) - 2(3x + 4y)", "y", "x y"); calc("12 - 10", "2")
systeme("2x + 3y = 12", "2x - y = 4", "3", "2"); ident("(2x + 3y) - (2x - y)", "4y", "x y")
systeme("4x + 3y = 5", "3x + 2y = 4", "2", "-1")
systeme("5x - 2y = 11", "3x + 4y = 4", "2", "-1/2"); ident("2(5x - 2y) + (3x + 4y)", "13x", "x y"); calc("22 + 4", "26")
systeme("3x - y = 5", "2x + y = 10", "3", "4")
systeme("2x + 5y = 9", "x + 2y = 4", "2", "1"); ident("(2x + 5y) - 2(x + 2y)", "y", "x y")

# IV. Résolution graphique
ex(4)
reduite("x + y = 4", "-x + 4"); reduite("2x - y = 2", "2x - 2"); systeme("x + y = 4", "2x - y = 2", "2", "2")
dans_tex(r"plot (\x,{-\x+4})"); dans_tex(r"plot (\x,{2*\x-2})"); dans_tex(r"\fill (2,2)")
vrai("tracés de D1 et D2 dans la grille [-2 ; 5]", all(-2 <= v <= 5 for v in [4.5, -0.5, -2, 2 * 3.25 - 2]))
reduite("3x + y = 5", "-3x + 5")
reduite("2x - y = 3", "2x - 3"); nombre_solutions("y = 2x + 1", "2x - y = 3", 0)
reduite("2x + 2y = 4", "-x + 2"); reduite("x + y = 2", "-x + 2"); nombre_solutions("x + y = 2", "2x + 2y = 4", "inf")
dans_tex(r"plot (\x,{2*\x+1})"); dans_tex(r"plot (\x,{2*\x-3})")
vrai("tracés parallèles dans la grille [-3 ; 4]", all(-3 <= v <= 4 for v in [2 * -2 + 1, 2 * 1.5 + 1, -3, 2 * 3 - 3]))
reduite("x - y = 1", "x - 1"); reduite("x + 2y = 7", "-x/2 + 7/2"); systeme("x - y = 1", "x + 2y = 7", "3", "2")
reduite("3x - y = 2", "3x - 2"); reduite("6x - 2y = 1", "3x - 1/2"); nombre_solutions("3x - y = 2", "6x - 2y = 1", 0)
systeme("y = x + 1", "y = -2x + 4", "1", "2")

# V. Problèmes
ex(5)
systeme("x + y = 36", "x - y = 8", "22", "14")
systeme("2x + 3y = 70", "x + 4y = 60", "20", "10"); ident("2(60 - 4y) + 3y", "120 - 5y", "y")
systeme("x + y = 25", "4x + 2y = 80", "15", "10")
systeme("2(L + l) = 34".replace("L", "x").replace("l", "y"), "x - y = 5", "11", "6")
systeme("x + y = 50", "x - y = 12", "31", "19")
systeme("x + y = 30", "2x + 4y = 84", "18", "12")

# VI. Évaluation et soutien
ex(6)
verifie("3x + 2y = 4", ("2", "-1")); verifie("x - y = 3", ("2", "-1"))
systeme("x + 2y = 8", "3x - y = 3", "2", "3")
systeme("2x + 5y = 1", "3x - 2y = 11", "3", "-1")
systeme("3x + 2y = 170", "2x + 4y = 180", "40", "25")
vrai("barème sur 10", nb("2 + 2,5 + 2,5 + 3") == 10)
systeme("x + y = 5", "x - y = 1", "3", "2")
systeme("x/2 + y/3 = 2", "x - y = -1", "2", "3"); ident("6(x/2 + y/3)", "3x + 2y", "x y")

sys.exit(fin("f14"))
