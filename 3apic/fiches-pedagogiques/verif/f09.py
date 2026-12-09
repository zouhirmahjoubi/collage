# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-9 :
Triangles isométriques et triangles semblables (fiches/f09.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *


def d(P, Q):
    return sp.sqrt((sp.nsimplify(P[0]) - sp.nsimplify(Q[0]))**2 + (sp.nsimplify(P[1]) - sp.nsimplify(Q[1]))**2)


def angle(V, P, Q):
    """mesure en degrés de l'angle PVQ"""
    u = (P[0] - V[0], P[1] - V[1]); v = (Q[0] - V[0], Q[1] - V[1])
    c = (u[0]*v[0] + u[1]*v[1]) / (sp.sqrt(u[0]**2 + u[1]**2) * sp.sqrt(v[0]**2 + v[1]**2))
    return float(sp.deg(sp.acos(c)))


def triangle_ok(a, b, c):
    return a + b > c and a + c > b and b + c > a


# I. Situation, définition, propriété 1
ex(1)
# figure : A(0;0), B(6;0), C(2,25 ; sqrt(10,9375)) -> AB = 6, AC = 4, BC = 5
A = (0, 0); B = (6, 0); C = (sp.Rational(9, 4), sp.sqrt(sp.Rational(109375, 10000)))
egal("figure AB", d(A, B), "6"); egal("figure AC", d(A, C), "4"); egal("figure BC", d(B, C), "5")
# EFG = image par la rotation de 180° (isométrie) : mêmes longueurs, vérifié sur les coordonnées
E = (sp.Rational(27, 2), C[1]); F = (sp.Rational(27, 2) - 6, C[1]); G = (sp.Rational(27, 2) - sp.Rational(9, 4), 0)
egal("figure EF", d(E, F), "6"); egal("figure EG", d(E, G), "4"); egal("figure FG", d(F, G), "5")
vrai("largeur figure I <= 45 mm", 13.5 * 2.7 <= 45)
# situation : rapports du carreau de l'affiche
calc("9/6", "1,5"); calc("6/4", "1,5"); calc("7,5/5", "1,5")
# angles mesurés : environ 56°, 41°, 83°
vrai("angle A ≈ 56°", abs(angle(A, B, C) - 56) < 0.5)
vrai("angle B ≈ 41°", abs(angle(B, A, C) - 41) < 0.5)
vrai("angle C ≈ 83°", abs(angle(C, A, B) - 83) < 0.5)
# rappel
calc("180 - 70 - 45", "65"); calc("180 - 38 - 90", "52")
# application : angles D, E, F
egal("angle F", 180 - 70 - 45, "65")

# II. Cas d'isométrie
ex(2)
# figure cas 1 : AB = 4, AC = 3, angle A = 50°
A2 = (0, 0); B2 = (4, 0); C2 = (3*sp.cos(sp.rad(50)), 3*sp.sin(sp.rad(50)))
egal("cas 1 AB", d(A2, B2), "4"); approx(d(A2, C2), "3", 1e-9)
vrai("cas 1 angle A = 50°", abs(angle(A2, B2, C2) - 50) < 1e-9)
vrai("largeur figure cas 1 <= 45 mm", (6.2 + 4) * 3.0 <= 45)
# figure cas 2 : BC = 5, angle B = 40°, angle C = 60° -> angle A = 80°
egal("angle A (cas 2)", 180 - 40 - 60, "80")
# intersection des demi-droites B + t(cos40, sin40) et C + s(cos120, sin120)
t, s = sp.symbols("t s")
sol = sp.solve([t*sp.cos(sp.rad(40)) - (5 + s*sp.cos(sp.rad(120))), t*sp.sin(sp.rad(40)) - s*sp.sin(sp.rad(120))], [t, s])
vrai("cas 2 : le sommet A est sur les deux demi-droites (t, s > 0)", float(sol[t]) > 0 and float(sol[s]) > 0)
vrai("cas 2 : longueurs des segments tracés (6) suffisantes", float(sol[t]) < 6 and float(sol[s]) < 6)
Acas2 = (float(sol[t]) * float(sp.cos(sp.rad(40))), float(sol[t]) * float(sp.sin(sp.rad(40))))
vrai("cas 2 : angle en A = 80°", abs(angle(Acas2, (0, 0), (5, 0)) - 80) < 1e-6)
# découverte : trois angles 50 + 60 + 70
calc("50 + 60 + 70", "180")
# évaluation c) : triangles 50, 60, 70
calc("180 - 50 - 60", "70")

# III. Triangles semblables
ex(3)
k = sp.Rational(3, 2)
for a, b in ((6, 9), (4, 6), (5, "7,5")):
    egal(f"agrandissement {a}", k * a, str(b))
# figure : A'B'C' = image de ABC par l'homothétie de rapport 1,5 (même angles)
vrai("largeur figure III <= 45 mm", (10 + 9) * 1.8 <= 45)
calc("9/6", "1,5")
calc("10/4", "2,5")
# application 1
calc("6/4", "1,5"); calc("1,5*6", "9"); calc("1,5*5", "7,5")
vrai("triangle 4, 6, 5 constructible", triangle_ok(4, 6, 5))
# application 2 : MN
calc("2/5*7,5", "3")
# évaluation : 3, 4, 5 et k = 2
calc("2*3", "6"); calc("2*4", "8"); calc("2*5", "10"); calc("3+4+5", "12"); calc("6+8+10", "24")
# devoir : angles
calc("180 - 35 - 105", "40"); calc("180 - 35 - 40", "105")

# IV. Cas de similitude
ex(4)
calc("180 - 40 - 75", "65")
calc("6/4", "1,5"); calc("9/6", "1,5"); calc("12/8", "1,5")
vrai("2,3,4 et 4,6,9 non proportionnels", sp.Rational(9, 4) != 2)
# cas 3 : figure A(0,0), B(4,0), C = 6(cos45, sin45) ; D, E, F à l'échelle 1,5
A3 = (0, 0); B3 = (4, 0); C3 = (6*sp.cos(sp.rad(45)), 6*sp.sin(sp.rad(45)))
egal("cas 3 AB", d(A3, B3), "4"); egal("cas 3 AC", d(A3, C3), "6")
D3 = (0, 0); E3 = (6, 0); F3 = (9*sp.cos(sp.rad(45)), 9*sp.sin(sp.rad(45)))
egal("cas 3 DE", d(D3, E3), "6"); egal("cas 3 DF", d(D3, F3), "9")
vrai("cas 3 : angles A et D = 45°", abs(angle(A3, B3, C3) - 45) < 1e-9 and abs(angle(D3, E3, F3) - 45) < 1e-9)
vrai("largeur figure cas 3 <= 45 mm", (7 + 9*0.7072) * 2.2 <= 45)
# application : triangle rectangle et hauteur
calc("sqrt(6^2 + 8^2)", "10")
calc("6*6/10", "3,6"); calc("6*8/10", "4,8")
# figure : B(0,0), C(10,0), A(3,6 ; 4,8), H(3,6 ; 0)
Bh = (0, 0); Ch = (10, 0); Ah = (sp.Rational(18, 5), sp.Rational(24, 5)); Hh = (sp.Rational(18, 5), 0)
egal("figure AB", d(Ah, Bh), "6"); egal("figure AC", d(Ah, Ch), "8"); egal("figure BH", d(Bh, Hh), "3,6")
egal("figure AH", d(Ah, Hh), "4,8")
vrai("figure : angle BAC droit", (Bh[0]-Ah[0])*(Ch[0]-Ah[0]) + (Bh[1]-Ah[1])*(Ch[1]-Ah[1]) == 0)
vrai("largeur figure hauteur <= 45 mm", 10 * 3.2 <= 45)
# rapports HB/AB = HA/AC = BA/BC
calc("3,6/6", "6/10"); calc("4,8/8", "6/10")
# cas 3 sans parallèles
calc("3/9", "1/3"); calc("2/6", "1/3"); calc("1/3*7,5", "2,5")
vrai("triangle 6, 9, 7,5 constructible", triangle_ok(6, 9, 7.5))
# évaluation
calc("180 - 50 - 60", "70")
calc("6/3", "2"); calc("10/5", "2"); calc("12/6", "2")
calc("4/2", "2"); calc("6/3", "2"); vrai("9/4 != 2", sp.Rational(9, 4) != 2)
calc("6/4", "1,5"); calc("9/6", "1,5")
# devoir : trapèze
calc("10/4", "2,5"); calc("2,5*3", "7,5")

# V. Synthèse, évaluation, soutien
ex(5)
calc("3/9", "1/3"); calc("4/12", "1/3"); calc("sqrt(9^2 + 12^2)", "15"); calc("1/3*15", "5")
calc("sqrt(3^2 + 4^2)", "5")
# sommative
calc("8/4", "2"); calc("12/6", "2"); calc("14/7", "2")
vrai("triangle 4, 6, 7 constructible", triangle_ok(4, 6, 7))
calc("9*9/15", "5,4"); calc("9*12/15", "7,2"); calc("15 - 5,4", "9,6")
calc("7,2^2", "51,84"); calc("5,4*9,6", "51,84")
calc("10/5", "2"); calc("14/7", "2"); calc("16/8", "2")

sys.exit(fin("f09"))
