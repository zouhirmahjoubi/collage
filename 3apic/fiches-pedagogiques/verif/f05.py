# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-5 : Théorème de Pythagore (fiches/f05.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *


def d2(P, Q):
    """Carré de la distance entre deux points (coordonnées exactes)."""
    return (nb(P[0]) - nb(Q[0]))**2 + (nb(P[1]) - nb(Q[1]))**2


def perp(A, S, B):
    """L'angle ASB est droit (produit scalaire nul)."""
    u = (nb(A[0]) - nb(S[0]), nb(A[1]) - nb(S[1]))
    v = (nb(B[0]) - nb(S[0]), nb(B[1]) - nb(S[1]))
    return sp.simplify(u[0]*v[0] + u[1]*v[1]) == 0


# I. Théorème direct
ex(1)
calc("3^2 + 4^2", "25"); calc("5^2", "25")
# figure de la propriété 1 : A(0;0), B(0;3), C(4;0)
A, B, C = (0, 0), (0, 3), (4, 0)
vrai("figure P1 : angle droit en A", perp(B, A, C))
egal("figure P1 : BC", sp.sqrt(d2(B, C)), "5")
# exemple EFG
calc("5^2 + 3^2", "34"); egal("FG", sp.sqrt(34), "sqrt(34)")
# échelle
calc("5^2 - 1,4^2", "23,04"); calc("25 - 1,96", "23,04"); calc("sqrt(23,04)", "4,8")
O, P, H = (0, 0), (nb("1,4"), 0), (0, nb("4,8"))
egal("figure échelle : longueur", sp.sqrt(d2(P, H)), "5")
vrai("figure échelle : angle droit", perp(P, O, H))
# devoir : isocèle rectangle
calc("sqrt(4^2 + 4^2)", "sqrt(32)"); calc("sqrt(32)", "4sqrt(2)")
calc("4sqrt(2)/2", "2sqrt(2)"); calc("16 - (2sqrt(2))^2", "8"); calc("sqrt(8)", "2sqrt(2)")

# II. Réciproque
ex(2)
calc("0,6^2 + 0,8^2", "1"); calc("0,36 + 0,64", "1"); calc("1^2", "1")
calc("6^2 + 8^2", "10^2")
G, F, E = (0, 0), (8, 0), (0, 6)
vrai("figure EFG : angle droit en G", perp(E, G, F))
egal("figure EFG : EF", sp.sqrt(d2(E, F)), "10")
calc("36 + 64", "100")
calc("(sqrt(3))^2 + (sqrt(5))^2", "8"); calc("(2sqrt(2))^2", "8")
vrai("2sqrt(2) est le plus grand côté", nb("2sqrt(2)") > nb("sqrt(5)") > nb("sqrt(3)"))
calc("4^2 + 5^2", "41"); calc("6^2", "36"); vrai("36 != 41", 36 != 41)

# III. Relations métriques (activité : 6, 8, 10)
ex(3)
calc("6*8/2", "24"); calc("2*24/10", "4,8")
calc("36 - 4,8^2", "12,96"); calc("sqrt(12,96)", "3,6"); calc("10 - 3,6", "6,4")
calc("3,6*10", "36"); calc("6,4*10", "64"); calc("3,6*6,4", "23,04"); calc("4,8^2", "23,04")
# figure : B(0;0), C(10;0), A(3,6;4,8), H(3,6;0)
B, C, A, H = (0, 0), (10, 0), (nb("3,6"), nb("4,8")), (nb("3,6"), 0)
vrai("figure : angle droit en A", perp(B, A, C))
vrai("figure : AH perpendiculaire à BC", perp(A, H, C))
egal("figure : AB", sp.sqrt(d2(A, B)), "6"); egal("figure : AC", sp.sqrt(d2(A, C)), "8")
# exercice BH = 4, CH = 9
calc("sqrt(4*9)", "6"); calc("4 + 9", "13")
calc("sqrt(4*13)", "2sqrt(13)"); calc("sqrt(9*13)", "3sqrt(13)")
calc("2sqrt(13)*3sqrt(13)", "78"); calc("6*13", "78")
calc("(2sqrt(13))^2 + (3sqrt(13))^2", "13^2")      # cohérence avec Pythagore

# IV. Évaluation et soutien
ex(4)
calc("sqrt(5^2 + 12^2)", "13")
calc("sqrt(7^2 - 3^2)", "sqrt(40)"); calc("sqrt(40)", "2sqrt(10)")
calc("9^2 + 12^2", "225"); calc("15^2", "225")
calc("5^2 + 6^2", "61"); calc("8^2", "64")
calc("sqrt(1,8*5)", "3")
calc("sqrt(1^2 + 1^2)", "sqrt(2)")
calc("7^2 + 24^2", "625"); calc("25^2", "625")
ident("(a^2 + b^2) + (a^2 + c^2) - (b + c)^2", "2a^2 - 2b c")   # a = AH, b = BH, c = CH
vrai("sqrt(3^2+4^2) != 3+4", nb("sqrt(3^2+4^2)") != 7)

sys.exit(fin("f05"))
