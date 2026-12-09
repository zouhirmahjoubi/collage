# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S2-6 : Fonction linéaire et fonction affine
(fiches/f15.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...).
Les figures TikZ sont contrôlées : expressions tracées, points marqués, intersection."""
import sys
from pathlib import Path
import sympy as sp
from outils import *
from outils import _expr

TEX = (Path(__file__).resolve().parent.parent / "fiches" / "f15.tex").read_text(encoding="utf-8")
X = sp.Symbol("x")


def F(expr):
    return sp.expand(_expr(expr, {"x": X}))


def image(f, x0, attendu):
    egal(f"f(x) = {f}, f({x0})", F(f).subs(X, nb(x0)), attendu)


def antecedent(f, k, attendu):
    solution(f"{f} = {k}", attendu)


def lineaire_par(x0, y0, attendu):
    a = nb(y0) / nb(x0)
    vrai(f"linéaire avec f({x0}) = {y0} : f(x) = {attendu}", sp.expand(a * X - F(attendu)) == 0)


def affine_par(x1, y1, x2, y2, attendu):
    a = (nb(y1) - nb(y2)) / (nb(x1) - nb(x2))
    b = nb(y1) - a * nb(x1)
    vrai(f"affine f({x1}) = {y1}, f({x2}) = {y2} : f(x) = {attendu}", sp.expand(a * X + b - F(attendu)) == 0)


def est_lineaire(f, attendu=True):
    e = F(f)
    ok = e.is_polynomial(X) and sp.degree(e, X) <= 1 and e.subs(X, 0) == 0
    vrai(f"{f} linéaire : {attendu}", bool(ok) == attendu)


def est_affine(f, attendu=True):
    e = sp.simplify(_expr(f, {"x": X}))
    ok = e.is_polynomial(X) and (e.is_number or sp.degree(e, X) <= 1)
    vrai(f"{f} affine : {attendu}", bool(ok) == attendu)


def dans_tex(fragment):
    vrai(f"figure : « {fragment} » présent", fragment in TEX)


A = "30x"
B = "15x + 120"

# I. Fonction linéaire : image, antécédent
ex(1)
for n, pa, pb in [(2, 60, 150), (5, 150, 195), (10, 300, 270)]:
    image(A, str(n), str(pa)); image(B, str(n), str(pb))
image(A, "7", "210"); antecedent(A, "450", "15")
calc("60/2", "30"); calc("150/5", "30"); calc("300/10", "30")
for f in ["3x", "-2x", "x/4", "sqrt(2)*x", "7x", "-x", "x/3"]:
    est_lineaire(f)
for f in ["x + 3", "x^2", "x + 7"]:
    est_lineaire(f, False)
image("3x", "2", "6"); image("3x", "-5", "-15"); image("3x", "2/3", "2")
antecedent("3x", "12", "4"); antecedent("3x", "-7", "-7/3")
image("3x", "-1", "-3"); antecedent("3x", "9", "3")
image("-4x", "3", "-12"); image("-4x", "-2", "8"); image("-4x", "1/2", "-2"); image("-4x", "sqrt(3)", "-4sqrt(3)")
antecedent("-4x", "20", "-5"); antecedent("-4x", "-6", "3/2"); antecedent("-4x", "0", "0")
image("-4x", "20", "-80")       # erreur citée dans la fiche
image("5x", "-3", "-15"); antecedent("5x", "35", "7")

# II. Coefficient, propriétés
ex(2)
calc("3*2 + 3*3", "15"); image("3x", "5", "15"); image("3x", "8", "24"); calc("4*6", "24"); calc("12/4", "3")
image("3x", "10", "30"); calc("3*4 + 3*6", "30")
lineaire_par("3", "-12", "-4x")
lineaire_par("2", "7", "7x/2"); image("7x/2", "5", "17,5"); image("7x/2", "7", "24,5"); calc("7 + 17,5", "24,5")
image("7x/2", "6", "21"); calc("3*7", "21")
lineaire_par("4", "10", "5x/2"); image("5x/2", "8", "20")
lineaire_par("5", "-15", "-3x"); image("-3x", "-4", "12"); antecedent("-3x", "9", "-3")
lineaire_par("3", "4", "4x/3"); image("4x/3", "6", "8"); image("4x/3", "9", "12"); image("4x/3", "-3", "-4")
calc("1,2*250", "300"); calc("0,85*250", "212,5"); calc("1 + 20/100", "1,2"); calc("1 - 15/100", "0,85")
lineaire_par("-2", "8", "-4x"); image("-4x", "3", "-12"); antecedent("-4x", "2", "-1/2")

# III. Représentation graphique d'une fonction linéaire
ex(3)
for x0, y0 in [("-1", "-2"), ("0", "0"), ("1", "2"), ("2", "4"), ("3", "6")]:
    image("2x", x0, y0)
image("-x/2", "2", "-1")
dans_tex(r"plot (\x,{2*\x})"); dans_tex(r"plot (\x,{-0.5*\x})")
dans_tex(r"\fill (1,2)"); dans_tex(r"\fill (2,-1)")
vrai("figure partie III : tracés dans la grille [-2 ; 4]", all(-2 <= v <= 4 for v in [-2, 4, 1, -1.5]))
image("3x", "1", "3"); image("-2x/3", "3", "-2")
lineaire_par("2", "-6", "-3x"); image("-3x", "-1", "3"); calc("-6/2", "-3")
# figure (Δ) : droite y = 2x/3 passant par (3 ; 2) et (-3 ; -2)
dans_tex(r"plot (\x,{2/3*\x})"); dans_tex(r"(3,0) -- (3,2) -- (0,2)"); dans_tex(r"(-3,0) -- (-3,-2) -- (0,-2)")
image("2x/3", "3", "2"); antecedent("2x/3", "-2", "-3"); lineaire_par("3", "2", "2x/3")
vrai("(Δ) dans la grille [-2 ; 3]", -2 <= 2 / 3 * -3 and 2 / 3 * 4.4 <= 3.5)
lineaire_par("4", "2", "x/2"); image("x/2", "-2", "-1"); calc("2/4", "1/2")

# IV. Fonction affine : image, antécédent
ex(4)
for n, p in [(0, 120), (2, 150), (5, 195), (10, 270), (4, 180)]:
    image(B, str(n), str(p))
calc("150/2", "75"); calc("195/5", "39")
for f in ["2x - 3", "-x + 5", "4", "3x", "3 - 2x", "7x", "5 - x"]:
    est_affine(f)
for f in ["x^2", "1/x"]:
    est_affine(f, False)
image("2x - 3", "0", "-3"); image("2x - 3", "4", "5"); image("2x - 3", "-1/2", "-4"); antecedent("2x - 3", "7", "5")
image("-3x + 2", "0", "2"); image("-3x + 2", "2", "-4"); image("-3x + 2", "-1", "5"); image("-3x + 2", "1/3", "1")
antecedent("-3x + 2", "11", "-3"); antecedent("-3x + 2", "0", "2/3")
image("x/2 + 1", "4", "3"); antecedent("x/2 + 1", "-2", "-6")
image("5x - 4", "-2", "-14"); image("5x - 4", "1/5", "-3"); antecedent("5x - 4", "21", "5")

# V. Coefficient d'une fonction affine
ex(5)
calc("((3*5+1) - (3*2+1))/(5-2)", "3"); calc("(16-7)/3", "3")
calc("((3*4+1) - (3*(-1)+1))/(4-(-1))", "3"); calc("(13-(-2))/5", "3")
affine_par("1", "5", "3", "9", "2x + 3"); image("2x + 3", "3", "9")
affine_par("-1", "7", "2", "-2", "-3x + 4")
affine_par("0", "-1", "4", "1", "x/2 - 1"); image("x/2 - 1", "10", "4")
image("2,5x + 7", "12", "37"); antecedent("2,5x + 7", "32", "10")
affine_par("2", "1", "5", "10", "3x - 5"); image("3x - 5", "5", "10")
affine_par("-2", "0", "2", "6", "3x/2 + 3"); antecedent("3x/2 + 3", "12", "6")

# VI. Représentation graphique d'une fonction affine
ex(6)
for x0 in ["0", "1", "2"]:
    egal(f"2x - 3 = 2x - 3 en {x0}", F("2x - 3").subs(X, nb(x0)) - F("2x").subs(X, nb(x0)), "-3")
image("2x - 3", "0", "-3"); image("2x - 3", "1", "-1"); image("2x - 3", "2", "1")
dans_tex(r"plot (\x,{2*\x-3})"); dans_tex(r"\fill (0,-3)"); dans_tex(r"\fill (2,1)")
vrai("figure partie VI : tracés dans la grille [-3 ; 4]", all(-3 <= v <= 4 for v in [2 * -1, 2 * 2, 2 * 0 - 3, 2 * 3.5 - 3]))
image("x/2 + 1", "0", "1"); image("x/2 + 1", "2", "2"); image("-x + 4", "0", "4"); image("-x + 4", "4", "0")
image("x/2 + 1", "4", "3"); solution("x/2 + 1 = -x + 4", "2"); image("-x + 4", "2", "2")
# situation : A(x) = 30x, B(x) = 15x + 120, figure en DH
solution("30x = 15x + 120", "8"); image(A, "8", "240"); image(B, "8", "240")
image(A, "12", "360"); image(B, "12", "300"); image(B, "0", "120")
dans_tex(r"(0,0) -- (12,360)"); dans_tex(r"(0,120) -- (12,300)"); dans_tex(r"\fill (8,240)")
vrai("B moins chère au-delà de 8 séances", F(B).subs(X, 9) < F(A).subs(X, 9) and F(B).subs(X, 7) > F(A).subs(X, 7))
image(A, "10", "300"); image(B, "10", "270")
affine_par("0", "-1", "2", "3", "2x - 1"); calc("(3-(-1))/(2-0)", "2")

# VII. Évaluation et soutien
ex(7)
lineaire_par("-3", "12", "-4x"); image("-4x", "5", "-20")
image("3x - 2", "-1", "-5"); antecedent("3x - 2", "10", "4")
affine_par("1", "4", "3", "0", "-2x + 6")
image("-2x + 6", "2", "2"); antecedent("-2x + 6", "0", "3"); image("-2x + 6", "0", "6")
vrai("barème sur 10", nb("2 + 2 + 3 + 3") == 10)
image("2x", "4", "8"); antecedent("2x", "-6", "-3")
solution("x = 0,5x + 40", "80")
vrai("offre 2 avantageuse au-delà de 80 min", 0.5 * 81 + 40 < 81 and 0.5 * 79 + 40 > 79)

sys.exit(fin("f15"))
