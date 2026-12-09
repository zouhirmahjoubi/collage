# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-8 : Périmètres et aires (fiches/f08.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, III = 3). On prend pi = 3,14."""
import sys
import sympy as sp
from outils import *


def d(P, Q):
    """Distance exacte entre deux points."""
    return sp.sqrt((nb(P[0]) - nb(Q[0]))**2 + (nb(P[1]) - nb(Q[1]))**2)


def perp(A, S, B):
    """L'angle ASB est droit (produit scalaire nul)."""
    u = (nb(A[0]) - nb(S[0]), nb(A[1]) - nb(S[1]))
    v = (nb(B[0]) - nb(S[0]), nb(B[1]) - nb(S[1]))
    return sp.simplify(u[0]*v[0] + u[1]*v[1]) == 0


# I. Périmètres
ex(1)
# situation : jardin 12 m sur 8 m, figure (0;0)-(12;8)
calc("12 + 8 + 12 + 8", "40"); calc("2*(12+8)", "40")
calc("12 + 8", "20")      # erreur citée (deux côtés)
# rappel
calc("1*100", "100"); calc("2,4*10", "24"); calc("1,3*10", "13"); calc("3,5*1000", "3500"); calc("77/10", "7,7")
# polygone ABCDE (coordonnées en mm) : B(0;0) C(24;0) D(24;12) E(12;17) A(0;12)
A, B, C, D, E = (0, 12), (0, 0), (24, 0), (24, 12), (12, 17)
egal("figure : AB", d(A, B), "12"); egal("figure : BC", d(B, C), "24"); egal("figure : CD", d(C, D), "12")
egal("figure : DE", d(D, E), "13"); egal("figure : EA", d(E, A), "13")
vrai("figure : angle droit en B", perp(A, B, C)); vrai("figure : angle droit en C", perp(B, C, D))
calc("12 + 24 + 12 + 13 + 13", "74"); calc("74/10", "7,4")
calc("2*(7,5 + 4,2)", "23,4"); calc("4*6,5", "26"); calc("2*3,14*5", "31,4"); calc("3,14*12", "37,68")
# évaluation
calc("34/4", "8,5"); calc("3,14*40", "125,6")

# II. Aires
ex(2)
calc("8*12", "96"); calc("2*(16+4)", "40"); calc("16*4", "64")
# unités d'aire
calc("3,5*10000", "35000"); calc("7*100", "700"); calc("4,2*10000", "42000"); calc("650/100", "6,5")
calc("100*100", "10000")
# formules, exemples
calc("6*4", "24"); calc("6*4/2", "12"); calc("7*7", "49")
# figure du triangle : A(0;0) B(6;0) C(2;4) H(2;0)
vrai("figure triangle : CH perpendiculaire à AB", perp((2, 4), (2, 0), (6, 0)))
egal("figure triangle : hauteur", d((2, 4), (2, 0)), "4"); egal("figure triangle : base", d((0, 0), (6, 0)), "6")
# figure composée : carré (0;0)-(3;3), sommet E(1,5;7), pied K(1,5;3)
egal("figure composée : côté", d((0, 0), (3, 0)), "3")
egal("figure composée : hauteur", d((nb("1,5"), 7), (nb("1,5"), 3)), "4")
vrai("figure composée : hauteur perpendiculaire", perp((nb("1,5"), 7), (nb("1,5"), 3), (3, 3)))
calc("3*3 + 3*4/2", "15"); calc("9 + 6", "15")
calc("7*4", "28"); calc("8*5/2", "20"); calc("(9+5)*4/2", "28"); calc("3,14*3*3", "28,26")
vrai("erreur citée : 3,14*3*2 différent de 28,26", nb("3,14*3*2") != nb("28,26"))
# devoir
calc("12*12", "144"); calc("3,14*2*2", "12,56"); calc("144 - 12,56", "131,44")
approx("131,44/25", "5,26", 0.005)
vrai("5 sacs ne suffisent pas, 6 suffisent", 5*25 < nb("131,44") <= 6*25)

# III. Synthèse, évaluation, soutien
ex(3)
calc("96/10", "9,6"); vrai("10 sacs suffisent", 9*10 < 96 <= 10*10)
calc("2*(9+6)", "30"); calc("9*6", "54")
calc("2*3,14*4", "25,12"); calc("3,14*4*4", "50,24")
calc("3,5*10000", "35000"); calc("4,2*10000", "42000")
calc("8*5/2", "20"); calc("(7+3)*4/2", "20")
calc("5*2,8", "14"); calc("0,9*2,1", "1,89"); calc("14 - 1,89", "12,11")
calc("54/9", "6"); calc("2*(9+6)", "30")
calc("3,14*15*15", "706,5"); calc("2*3,14*10*10", "628"); calc("706,5 - 628", "78,5")
calc("30/2", "15"); calc("20/2", "10")

sys.exit(fin("f08"))
