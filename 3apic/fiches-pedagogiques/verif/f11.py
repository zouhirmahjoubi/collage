# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-2 : Vecteurs et translation (fiches/f11.tex).
Les points sont des points quelconques (coordonnées symboliques) : chaque égalité vectorielle
de la fiche est vérifiée comme identité. Les numéros ex() suivent les parties de la fiche."""
import sys
import sympy as sp
from outils import *

_P = {}


def P(nom):
    """point quelconque (coordonnées symboliques)"""
    if nom not in _P:
        _P[nom] = sp.Matrix(sp.symbols(f"x{nom} y{nom}"))
    return _P[nom]


def V(ab):
    """vecteur AB à partir de 'AB'"""
    return P(ab[1]) - P(ab[0])


def nul(desc, vecteur, hyp=None):
    """vecteur == 0 (après substitution des hypothèses hyp : dict symbole -> valeur)"""
    v = vecteur.subs(hyp) if hyp else vecteur
    vrai(desc, sp.simplify(v) == sp.zeros(2, 1))


def parallelogramme(a, b, c, d):
    """hypothèse : ABCD parallélogramme (D = A + C - B)"""
    D = P(a) + P(c) - P(b)
    return {P(d)[0]: D[0], P(d)[1]: D[1]}


def milieu(i, a, b):
    M = (P(a) + P(b)) / 2
    return {P(i)[0]: M[0], P(i)[1]: M[1]}


def g(p, q):
    """vecteur entre deux points de quadrillage"""
    return (q[0] - p[0], q[1] - p[1])


# I. Le vecteur
ex(1)
nul("BA = -AB", V("BA") + V("AB"))
nul("AA = 0", V("AA"))
# rectangle ABCD : CD = -AB
nul("rectangle : CD = -AB", V("CD") + V("AB"), parallelogramme("A", "B", "C", "D"))
# figure : A(0;0), B(3;2) sur le quadrillage (-1..5 x -1..3)
vrai("figure I : B dans le quadrillage", -1 <= 3 <= 5 and -1 <= 2 <= 3)

# II. Égalité de deux vecteurs
ex(2)
A, B, C, D = (0, 0), (3, 1), (1, 3), (4, 4)
vrai("figure II : AB = CD", g(A, B) == g(C, D))
vrai("figure II : AC = BD", g(A, C) == g(B, D))
vrai("figure II : [AD] et [BC] même milieu", (A[0] + D[0], A[1] + D[1]) == (B[0] + C[0], B[1] + C[1]))
# AB = CD  =>  AC = BD (D = C + B - A)
hypD = {P("D")[0]: (P("C") + P("B") - P("A"))[0], P("D")[1]: (P("C") + P("B") - P("A"))[1]}
nul("AB = CD => AC = BD", V("AC") - V("BD"), hypD)
nul("AB = CD => milieux de [AD] et [BC]", (P("A") + P("D")) / 2 - (P("B") + P("C")) / 2, hypD)
nul("I milieu => AI = IB", V("AI") - V("IB"), milieu("I", "A", "B"))
# parallélogramme ABCD de centre O
h = parallelogramme("A", "B", "C", "D"); h.update(milieu("O", "A", "C"))
nul("ABCD : AB = DC", V("AB") - V("DC"), h)
nul("ABCD : AO = OC", V("AO") - V("OC"), h)
nul("ABCD : BO = OD", V("BO") - V("OD"), h)
nul("ABCD : AD = BC", V("AD") - V("BC"), h)
nul("ABCD : BA = CD", V("BA") - V("CD"), h)
vrai("ABCD : AB != CD en général", sp.simplify((V("AB") - V("CD")).subs(h)) != sp.zeros(2, 1))

# III. Somme
ex(3)
# découverte : (3 ; 2) + (1 ; -4) = (4 ; -2)
vrai("déplacement total", (3 + 1, 2 - 4) == (4, -2))
nul("Chasles", V("AB") + V("BC") - V("AC"))
# figure Chasles : A(0;0), B(3;1), C(4;4)
vrai("figure Chasles", (3 + 1, 1 + 3) == (4, 4))
# règle du parallélogramme : AB + AC = AD avec ABDC parallélogramme
hp = parallelogramme("A", "B", "D", "C")   # ABDC
nul("AB + AC = AD (ABDC parallélogramme)", V("AB") + V("AC") - V("AD"), hp)
A, B, C, D = (0, 0), (3, 1), (1, 2), (4, 3)
vrai("figure parallélogramme : AB + AC = AD", (g(A, B)[0] + g(A, C)[0], g(A, B)[1] + g(A, C)[1]) == g(A, D))
vrai("figure : ABDC parallélogramme (AB = CD)", g(A, B) == g(C, D))
nul("MN + NP = MP", V("MN") + V("NP") - V("MP"))
nul("AB + BA = 0", V("AB") + V("BA"))
nul("AB - AC = CB", V("AB") - V("AC") - V("CB"))
nul("EF + FG = EG", V("EF") + V("FG") - V("EG"))
# application
nul("u = AC + CB = AB", V("AC") + V("CB") - V("AB"))
nul("v = BA + AC + CD = BD", V("BA") + V("AC") + V("CD") - V("BD"))
nul("w = MN - PN = MP", V("MN") - V("PN") - V("MP"))
nul("z = AB + CA - CB = 0", V("AB") + V("CA") - V("CB"))
# devoir
nul("BE = BA + BC (BAEC parallélogramme)", V("BA") + V("BC") - V("BE"), parallelogramme("B", "A", "E", "C"))
nul("AB + DC + BD = AC", V("AB") + V("DC") + V("BD") - V("AC"))

# IV. Produit par un réel
ex(4)
u = (2, 1)
vrai("figure : u de (0;3) à (2;4)", g((0, 3), (2, 4)) == u)
vrai("figure : 2u de (0;0) à (4;2)", g((0, 0), (4, 2)) == (2 * u[0], 2 * u[1]))
vrai("figure : -u de (6;3) à (4;2)", g((6, 3), (4, 2)) == (-u[0], -u[1]))
nul("AB + AB + AB = 3AB", 3 * V("AB") - (V("AB") + V("AB") + V("AB")))
nul("-2AB = 2BA", -2 * V("AB") - 2 * V("BA"))
# milieu
h = milieu("I", "A", "B")
nul("AB = 2AI", V("AB") - 2 * V("AI"), h)
nul("IA + IB = 0", V("IA") + V("IB"), h)
nul("AI = AB/2", V("AI") - V("AB") / 2, h)
a, b = sp.symbols("a b")
nul("a(u+v) = au + av", a * (V("AB") + V("CD")) - (a * V("AB") + a * V("CD")))
nul("(a+b)u = au + bu", (a + b) * V("AB") - (a * V("AB") + b * V("AB")))
nul("a(bu) = (ab)u", a * (b * V("AB")) - (a * b) * V("AB"))
# alignement : AC = k AB => A, B, C alignés (déterminant nul)
k = sp.Symbol("k")
Cal = P("A") + k * V("AB")
vrai("AC = kAB => alignés", sp.simplify((P("B") - P("A"))[0] * (Cal - P("A"))[1] - (P("B") - P("A"))[1] * (Cal - P("A"))[0]) == 0)
# exercice 1
nul("2AB + 3AB = 5AB", 2 * V("AB") + 3 * V("AB") - 5 * V("AB"))
nul("3(AB + BC) = 3AC", 3 * (V("AB") + V("BC")) - 3 * V("AC"))
nul("2AB - 2AC = 2CB", 2 * V("AB") - 2 * V("AC") - 2 * V("CB"))
vrai("2AB - 2AC != 2BC", sp.simplify(2 * V("AB") - 2 * V("AC") - 2 * V("BC")) != sp.zeros(2, 1))
# exercice 2 : AB (2 ; 1), AC (1 ; 3)
AB, AC = (2, 1), (1, 3)
vrai("AM = 2AB : (4 ; 2)", (2 * AB[0], 2 * AB[1]) == (4, 2))
vrai("AN = -AC : (-1 ; -3)", (-AC[0], -AC[1]) == (-1, -3))
vrai("AP = AB + AC : (3 ; 4)", (AB[0] + AC[0], AB[1] + AC[1]) == (3, 4))
# évaluation
calc("6/2", "3")

# V. La translation
ex(5)
# M' = M + u, N' = N + u  =>  M'N' = MN
uu = sp.Matrix(sp.symbols("ux uy"))
nul("M'N' = MN", (P("N") + uu - (P("M") + uu)) - V("MN"))
# figure : A(0;0), B(2;0), C(1;2), u (4 ; 1)
for X, Y in (((0, 0), (4, 1)), ((2, 0), (6, 1)), ((1, 2), (5, 3))):
    vrai(f"figure : image de {X} = {Y}", g(X, Y) == (4, 1))
calc("2 - 0", "2")
# parallélogramme ABCD : t_AB(D) = C car DC = AB
nul("ABCD : DC = AB", V("DC") - V("AB"), parallelogramme("A", "B", "C", "D"))

# VI. Image de figures
ex(6)
vrai("figure cercle : O(1;2) -> O'(5;3) = O + (4;1)", g((1, 2), (5, 3)) == (4, 1))
vrai("cercles dans le quadrillage 0..6 x 0..4", 0 <= 1 - 1 and 1 + 1 <= 6 and 5 + 1 <= 6 and 3 + 1 <= 4 and 2 - 1 >= 0)
# t de vecteur BC : D = A + BC, E = C + BC
hDE = {P("D")[0]: (P("A") + V("BC"))[0], P("D")[1]: (P("A") + V("BC"))[1],
       P("E")[0]: (P("C") + V("BC"))[0], P("E")[1]: (P("C") + V("BC"))[1]}
nul("t(B) = C", P("B") + V("BC") - P("C"))
nul("DC = AB (image de [AB])", V("DC") - V("AB"), hDE)
nul("C milieu de [BE]", (P("B") + P("E")) / 2 - P("C"), hDE)
# angle DCE = angle ABC : CD = BA et CE = BC (mêmes vecteurs)
nul("CD = BA", V("CD") - V("BA"), hDE)
nul("CE = BC", V("CE") - V("BC"), hDE)
# évaluation : ABCD parallélogramme, t de vecteur AD : t(B) = C
nul("BC = AD", V("BC") - V("AD"), parallelogramme("A", "B", "C", "D"))

# VII. Synthèse, évaluation, soutien
ex(7)
nul("AB + BC + CD = AD", V("AB") + V("BC") + V("CD") - V("AD"))
nul("MN - MP + NP = 0", V("MN") - V("MP") + V("NP"))
nul("AD = AB + AC => ABDC parallélogramme", V("AB") - V("CD"), parallelogramme("A", "B", "D", "C"))
nul("MA + MB = 2MI", V("MA") + V("MB") - 2 * V("MI"), milieu("I", "A", "B"))
# t(C) = C' : CC' = AB  =>  ABC'C parallélogramme (AB = CC')
nul("ABC'C parallélogramme", V("AB") - (P("C") + V("AB") - P("C")))
nul("AB - CB = AC", V("AB") - V("CB") - V("AC"))
h = parallelogramme("A", "B", "C", "D")
nul("AB + AD = AC", V("AB") + V("AD") - V("AC"), h)
nul("AC + BD = 2AD", V("AC") + V("BD") - 2 * V("AD"), h)

sys.exit(fin("f11"))
