# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-4 : Équation d'une droite (fiches/f13.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...).
Les figures TikZ sont contrôlées aussi : points tracés sur la bonne droite, expressions plot."""
import sys
from pathlib import Path
import sympy as sp
from outils import *

TEX = (Path(__file__).resolve().parent.parent / "fiches" / "f13.tex").read_text(encoding="utf-8")
X = sp.Symbol("x")


def droite(eq):
    """'2x - 1' -> expression sympy de y."""
    return sp.expand(nb_expr(eq))


def nb_expr(s):
    from outils import _expr
    return _expr(s, {"x": X})


def sur(eq, pt, attendu=True):
    """Le point pt = (x, y) est (ou n'est pas) sur la droite y = eq."""
    x0, y0 = (nb(c) for c in pt)
    ok = sp.simplify(droite(eq).subs(X, x0) - y0) == 0
    vrai(f"{pt} {'∈' if attendu else '∉'} y = {eq}", ok == attendu)


def pente(A, B, attendu):
    (xa, ya), (xb, yb) = [(nb(a), nb(b)) for a, b in (A, B)]
    egal(f"pente {A}{B}", (yb - ya) / (xb - xa), attendu)


def equation(A, B, attendu):
    """Équation réduite de (AB) = attendu."""
    (xa, ya), (xb, yb) = [(nb(a), nb(b)) for a, b in (A, B)]
    m = (yb - ya) / (xb - xa)
    p = ya - m * xa
    vrai(f"({A}{B}) : y = {attendu}", sp.expand(m * X + p - droite(attendu)) == 0)


def pente_point(m, P, attendu):
    m = nb(m)
    x0, y0 = (nb(c) for c in P)
    vrai(f"pente {m} par {P} : y = {attendu}", sp.expand(m * X + (y0 - m * x0) - droite(attendu)) == 0)


def coeffs(eq, m, p):
    e = droite(eq)
    vrai(f"y = {eq} : m = {m}, p = {p}", e.coeff(X, 1) == nb(m) and e.subs(X, 0) == nb(p))


def dans_tex(fragment):
    vrai(f"figure : « {fragment} » présent dans f13.tex", fragment in TEX)


# I. Équation réduite
ex(1)
for pt in [("-1", "-3"), ("2", "3"), ("3", "5"), ("0", "-1")]:
    sur("2x - 1", pt)
sur("2x - 1", ("4", "6"), False)
calc("2*4 - 1", "7")
calc("2*(-2) - 1", "-5"); calc("2*(1/2) - 1", "0"); calc("2*0 - 1", "-1")
solution("2x - 1 = 7", "4")
for x0, y0 in [("-1", "-3"), ("0", "-1"), ("1", "1"), ("2", "3"), ("3", "5")]:
    sur("2x - 1", (x0, y0))
calc("2*10 - 1", "19")
coeffs("2x - 1", "2", "-1"); coeffs("-x + 3", "-1", "3"); coeffs("x/2", "1/2", "0"); coeffs("4 - 3x", "-3", "4")
sur("3x - 1", ("2", "5")); sur("3x - 1", ("-1", "-3"), False); calc("3*(-1) - 1", "-4")
sur("3x - 1", ("4", "11")); solution("3x - 1 = 2", "1")
coeffs("5 - x", "-1", "5")
for pt in [("0", "3"), ("2", "-1"), ("1", "1")]:
    sur("-2x + 3", pt)
dans_tex(r"plot (\x,{-2*\x+3})")
vrai("figure (Δ) : domaine -0,4..2,4 dans la grille y -2..4", -2 <= -2 * 2.4 + 3 and -2 * -0.4 + 3 <= 4.5)
sur("-x", ("2", "-2")); sur("-x", ("-2", "2"))
# figure de la situation : segment tracé de (-1,4 ; -3,8) à (3,9 ; 6,8) sur y = 2x - 1
sur("2x - 1", ("-1,4", "-3,8")); sur("2x - 1", ("3,9", "6,8"))
# exercice d'application
coeffs("-3x + 2", "-3", "2")
sur("-3x + 2", ("1", "-1")); sur("-3x + 2", ("-2", "7"), False); calc("-3*(-2) + 2", "8")
sur("-3x + 2", ("-1", "5")); solution("-3x + 2 = 0", "2/3")
sur("-3x + 2", ("0", "2")); sur("-3x + 2", ("1", "-1"))

# II. Détermination de l'équation
ex(2)
pente(("-1", "-3"), ("2", "3"), "2"); pente(("-1", "-3"), ("3", "5"), "2"); pente(("2", "3"), ("-1", "-3"), "2")
calc("(3-(-3))/(2-(-1))", "6/3"); calc("(5-(-3))/(3-(-1))", "8/4")
pente(("1", "4"), ("3", "-2"), "-3"); calc("(-2-4)/(3-1)", "-6/2")
pente(("0", "1"), ("4", "3"), "1/2")
equation(("1", "4"), ("3", "-2"), "-3x + 7"); calc("-3*3 + 7", "-2")
pente_point("2", ("-1", "3"), "2x + 5")
pente(("-2", "1"), ("2", "3"), "1/2"); equation(("-2", "1"), ("2", "3"), "x/2 + 2")
sur("x/2 + 2", ("4", "4"))
pente_point("-2", ("3", "-1"), "-2x + 5")
sur("2x - 2", ("0", "-2")); sur("2x - 2", ("3", "4")); pente(("0", "-2"), ("3", "4"), "2")
sur("x + 1", ("1", "2")); sur("x + 1", ("-3", "-2"))
equation(("2", "1"), ("4", "7"), "3x - 5"); pente(("2", "1"), ("4", "7"), "3"); calc("3*4 - 5", "7")
equation(("-1", "5"), ("2", "-1"), "-2x + 3"); pente(("-1", "5"), ("2", "-1"), "-2")
pente_point("1/3", ("3", "0"), "x/3 - 1")

# III. Parallélisme et orthogonalité
ex(3)
calc("2*(-1/2)", "-1")
dans_tex(r"plot (\x,{2*\x+1})"); dans_tex(r"plot (\x,{2*\x-2})"); dans_tex(r"plot (\x,{-0.5*\x+1})")
sur("2x + 1", ("0", "1")); sur("2x + 1", ("1", "3")); sur("-x/2 + 1", ("0", "1")); sur("-x/2 + 1", ("2", "0"))
# extrémités des tracés dans la grille [-3 ; 4]
vrai("D1, D2, D3 dans la grille", all(-3 <= v <= 4 for v in
     [2 * -2 + 1, 2 * 1.5 + 1, 2 * -0.5 - 2, 2 * 2.5 - 2, -0.5 * -3 + 1, -0.5 * 3 + 1]))
calc("4*(-1/4)", "-1")
pente_point("-3", ("1", "-2"), "-3x + 1")
pente_point("-1/2", ("2", "1"), "-x/2 + 2"); solution("2m = -1", "-1/2", "m")
calc("3*(-3)", "-9"); calc("(2/3)*(-3/2)", "-1")

# IV. Évaluation et soutien
ex(4)
pente(("1", "3"), ("3", "7"), "2"); equation(("1", "3"), ("3", "7"), "2x + 1")
sur("2x + 1", ("-2", "-3"))
pente_point("2", ("-1", "2"), "2x + 4")
pente_point("-1/2", ("-1", "2"), "-x/2 + 3/2")
sur("x - 2", ("0", "-2")); sur("x - 2", ("2", "0"))
pente(("-1", "0"), ("1", "4"), "2"); pente(("1", "4"), ("3", "8"), "2")
pente(("1", "1"), ("3", "5"), "2"); pente(("3", "5"), ("5", "4"), "-1/2")
calc("2*(-1/2)", "-1")
vrai("barème sur 10", nb("2 + 2 + 1 + 2,5 + 2,5") == 10)

sys.exit(fin("f13"))
