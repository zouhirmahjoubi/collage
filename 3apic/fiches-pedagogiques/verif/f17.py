# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S2-8 : Géométrie dans l'espace (fiches/f17.tex).
Les solides sont aussi vérifiés en coordonnées 3D (orthogonalité par produit scalaire, parallélisme).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *

M = sp.Matrix


def pave(a, b, c):
    """pavé ABCDEFGH : AB = a (x), AD = b (y), AE = c (z)"""
    return {"A": M([0, 0, 0]), "B": M([a, 0, 0]), "C": M([a, b, 0]), "D": M([0, b, 0]),
            "E": M([0, 0, c]), "F": M([a, 0, c]), "G": M([a, b, c]), "H": M([0, b, c])}


def v(S, XY):
    return S[XY[1]] - S[XY[0]]


def perp(S, d1, d2):
    return v(S, d1).dot(v(S, d2)) == 0


def para(S, d1, d2):
    return v(S, d1).cross(v(S, d2)) == M([0, 0, 0])


def dans_plan(S, pts, X):
    """X dans le plan des trois points pts"""
    a, b, c = (S[p] for p in pts)
    return (b - a).cross(c - a).dot(S[X] - a) == 0


# I. Orthogonalité
ex(1)
K = pave(2, 2, 2)   # cube
vrai("AE ⊥ AB", perp(K, "AE", "AB")); vrai("AE ⊥ AD", perp(K, "AE", "AD")); vrai("AE ⊥ AC", perp(K, "AE", "AC"))
vrai("AB et AD sécantes (non parallèles)", not para(K, "AB", "AD"))
vrai("BF ⊥ BA", perp(K, "BF", "BA")); vrai("BF ⊥ BC", perp(K, "BF", "BC")); vrai("BF ⊥ BD", perp(K, "BF", "BD"))
vrai("BD dans le plan ABC", dans_plan(K, "ABC", "D"))
vrai("DH ⊥ (ABC)", perp(K, "DH", "AB") and perp(K, "DH", "AD"))
vrai("EF ⊥ FB et EF ⊥ FG", perp(K, "EF", "FB") and perp(K, "EF", "FG"))
vrai("F, B, C, G coplanaires (plan BCG)", dans_plan(K, "BCG", "F"))
vrai("AE ⊥ BD", perp(K, "AE", "BD"))
# un vecteur normal au plan EFG : AE
vrai("AE ⊥ (EFG)", perp(K, "AE", "EF") and perp(K, "AE", "EH"))
# figure du cube : face avant 2 x 2 (vraie grandeur), fuyante (0,8 ; 0,5)
vrai("largeur figure cube <= 45 mm", 2.8 * 8.5 <= 45)

# II. Pythagore dans l'espace
ex(2)
P = pave(4, 3, 12)
egal("AC", sp.sqrt(v(P, "AC").dot(v(P, "AC"))), "5")
egal("AG", sp.sqrt(v(P, "AG").dot(v(P, "AG"))), "13")
calc("4^2 + 3^2", "25"); calc("5^2 + 12^2", "169"); calc("sqrt(169)", "13")
vrai("CG ⊥ (ABC) : CG ⊥ CB et CG ⊥ CD", perp(P, "CG", "CB") and perp(P, "CG", "CD"))
vrai("ACG rectangle en C", perp(P, "CA", "CG"))
vrai("12,5 < 13 < 13,5", nb("12,5") < 13 < nb("13,5"))
# cube d'arête 6
calc("sqrt(6^2 + 6^2)", "6sqrt(2)"); calc("sqrt((6sqrt(2))^2 + 6^2)", "sqrt(108)"); calc("sqrt(108)", "6sqrt(3)")
vrai("sqrt(6^2+6^2) != 12", nb("sqrt(6^2+6^2)") != 12)
K6 = pave(6, 6, 6)
egal("diagonale du cube 6", sp.sqrt(v(K6, "AG").dot(v(K6, "AG"))), "6sqrt(3)")
# réciproque : SA = 6, AB = 8, SB = 10, AC = 4,5, SC = 7,5
calc("6^2 + 8^2", "100"); calc("10^2", "100")
calc("6^2 + 4,5^2", "56,25"); calc("7,5^2", "56,25")
# réalisation 3D : A origine, B sur x, S sur z, C dans le plan z = 0 avec AC = 4,5
Ac, Bc, Sc = M([0, 0, 0]), M([8, 0, 0]), M([0, 0, 6])
Cc = M([nb("4,5") * sp.Rational(3, 5), nb("4,5") * sp.Rational(4, 5), 0])
egal("SB (3D)", sp.sqrt((Bc - Sc).dot(Bc - Sc)), "10"); egal("SC (3D)", sp.sqrt((Cc - Sc).dot(Cc - Sc)), "7,5")
egal("AC (3D)", sp.sqrt(Cc.dot(Cc)), "4,5")
vrai("triangle ABC non aplati", (Bc - Ac).cross(Cc - Ac) != M([0, 0, 0]))
# figure : SA = 3 et AB = 4 (rapport 6 : 8)
vrai("figure : SA/AB = 6/8", sp.Rational(3, 4) == sp.Rational(6, 8))
# évaluation : 6, 8, 24
calc("sqrt(36 + 64)", "10"); calc("sqrt(100 + 576)", "26")

# III. Parallélisme
ex(3)
vrai("EF ∥ AB", para(K, "EF", "AB")); vrai("HG ∥ AB", para(K, "HG", "AB"))
vrai("EF n'a pas de point commun avec (ABC) (cote 2)", K["E"][2] == K["F"][2] == 2)
vrai("EH ∥ BC", para(K, "EH", "BC")); vrai("BC dans (BCG)", dans_plan(K, "BCG", "C"))
vrai("ADH : BC ∥ AD", para(K, "BC", "AD"))
P2 = pave(5, 3, 2)
vrai("FG ∥ BC", para(P2, "FG", "BC")); vrai("AC ∥ EG", para(P2, "AC", "EG"))
vrai("ACGE rectangle : AE ⊥ AC", perp(P2, "AE", "AC"))
vrai("AG coupe (ABC) en A seulement", P2["G"][2] != 0 and P2["A"][2] == 0)
# pyramide de base rectangle : AB ∥ CD

# IV. Thalès dans l'espace
ex(4)
calc("3/9*6", "2")
calc("4/12", "1/3"); calc("1/3*9", "3"); calc("1/3*6", "2")
calc("5/15", "1/3"); calc("4/12", "1/3")
calc("2/8*10", "2,5")
# figure : S(2,1 ; 3,6), A'... = S + (P - S)/3
S2 = (sp.Rational(21, 10), sp.Rational(36, 10))
base = {"A": (0, 0), "B": (3, 0), "C": (sp.Rational(42, 10), sp.Rational(9, 10)), "D": (sp.Rational(12, 10), sp.Rational(9, 10))}
fig = {"A": (sp.Rational(14, 10), sp.Rational(24, 10)), "B": (sp.Rational(24, 10), sp.Rational(24, 10)),
       "C": (sp.Rational(28, 10), sp.Rational(27, 10)), "D": (sp.Rational(18, 10), sp.Rational(27, 10))}
for p in "ABCD":
    att = tuple(S2[i] + (base[p][i] - S2[i]) / 3 for i in range(2))
    vrai(f"figure : {p}' = S + {p}S/3", att == fig[p])
vrai("figure : ABCD parallélogramme", (base["B"][0] - base["A"][0], base["B"][1] - base["A"][1]) == (base["C"][0] - base["D"][0], base["C"][1] - base["D"][1]))
vrai("largeur figure pyramide <= 45 mm", 4.2 * 6.6 <= 45)

# V. Agrandissement et réduction
ex(5)
for k in (2, 3):
    vrai(f"cube côté {k} : {k**2} carrés, {k**3} cubes", (k**2, k**3) in ((4, 8), (9, 27)))
calc("4^3", "64")
calc("2^2", "4"); calc("6^2", "36"); calc("36/4", "9"); calc("2^3", "8"); calc("6^3", "216"); calc("216/8", "27")
calc("4*3*12", "144"); calc("(1/2)^3*144", "18"); calc("2*1,5*6", "18"); calc("144/18", "8")
calc("5^2", "25")
# pyramide : côté 6, hauteur 9, SO' = 3
calc("1/3*36*9", "108"); calc("3/9", "1/3"); calc("6/3", "2"); calc("36/9", "4"); calc("108/27", "4")
calc("1/3*4*3", "4"); calc("108 - 4", "104")
# évaluation
calc("5*2^3", "40"); calc("12*2^2", "48"); calc("250*(1/5)^3", "2"); calc("250/125", "2")

# VI. Synthèse, évaluation, soutien
ex(6)
P3 = pave(6, 8, 24)
egal("AC", sp.sqrt(v(P3, "AC").dot(v(P3, "AC"))), "10")
egal("AG", sp.sqrt(v(P3, "AG").dot(v(P3, "AG"))), "26")
vrai("CG ⊥ CB et CG ⊥ CD", perp(P3, "CG", "CB") and perp(P3, "CG", "CD"))
vrai("EF ∥ AB et FG ∥ BC", para(P3, "EF", "AB") and para(P3, "FG", "BC"))
calc("1/3*81*12", "324"); calc("4/12", "1/3"); calc("9/3", "3"); calc("81/9", "9"); calc("324/27", "12")
calc("1/3*9*4", "12")
calc("sqrt(3^2 + 3^2 + 3^2)", "3sqrt(3)")
calc("4/10", "2/5"); calc("(2/5)^3", "8/125")

sys.exit(fin("f17"))
