# -*- coding: utf-8 -*-
"""Vérification exacte des calculs et des figures de la fiche S1-8 : Angles inscrits et angles au centre
(fiches/f08.tex). Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...).
Les points des figures sont sur un cercle de centre O, repérés par leur angle polaire (degrés)."""
import sys
import sympy as sp
from outils import *


def P(a, r=nb("1,5")):
    t = sp.rad(a)
    return (r * sp.cos(t), r * sp.sin(t))


def angle(A, S, B):
    """Mesure exacte en degrés de l'angle ASB."""
    u = sp.Matrix([A[0] - S[0], A[1] - S[1]])
    v = sp.Matrix([B[0] - S[0], B[1] - S[1]])
    return sp.nsimplify(sp.N(sp.deg(sp.acos(u.dot(v) / (u.norm() * v.norm()))), 30), tolerance=1e-20, rational=True)


O = (0, 0)

# I. Rappels
ex(1)
calc("(180 - 40)/2", "70")
calc("180 - 65", "115"); calc("(180 - 100)/2", "40")
# figure P5 : (d) y = 0,6 ; (d') y = -0,9 ; sécante passant par J(1;-0,9) et I(1,9;0,6)
J, I = (1, nb("-0,9")), (nb("1,9"), nb("0,6"))
pente = (I[1] - J[1]) / (I[0] - J[0])
egal("sécante : point bas x", J[0] + (nb("-1,5") - J[1]) / pente, "0,64")
egal("sécante : point haut x", I[0] + (nb("1,2") - I[1]) / pente, "2,26")
vrai("alternes-internes égaux (figure)", angle((3, J[1]), J, I) == angle((0, I[1]), I, J))
# figure P4 : tangente horizontale en A(0;-1,2) perpendiculaire à [OA] (vertical)
vrai("tangente ⟂ rayon (figure)", angle(O, (0, nb("-1,2")), (nb("1,4"), nb("-1,2"))) == 90)

# II. Définitions, figure commune : B 220°, C 330°, A 110°, D 60°
ex(2)
A, B, C, D = P(110), P(220), P(330), P(60)
egal("angle BOC (figure)", angle(B, O, C), "110")
egal("angle BAC (figure)", angle(B, A, C), "55")
egal("angle BDC (figure)", angle(B, D, C), "55")
# A et D sur le grand arc BC (pas sur l'arc 220° -> 330°)
vrai("A, D hors de l'arc BC intercepté", all(not (220 < a < 330) for a in (110, 60)))
egal("angle AOD = angle au centre de l'arc AD", angle(A, O, D), "50")
egal("angle ABD = moitié de AOD", angle(A, B, D), "25")

# III. Angle inscrit et angle au centre associé
ex(3)
A3, C3, B3 = P(180), P(0), P(60)
egal("activité : angle BAC", angle(C3, A3, B3), "30")
egal("activité : angle OBA", angle(O, B3, A3), "30")
egal("activité : angle AOB", angle(A3, O, B3), "120")
egal("activité : angle BOC", angle(B3, O, C3), "60")
calc("180 - 2*30", "120"); calc("180 - 120", "60")
calc("110/2", "55")
egal("cas particulier : angle BAC (A à 120°)", angle(P(180), P(120), P(0)), "90")
calc("2*42", "84")      # question de contrôle
calc("2*35", "70"); calc("(180 - 70)/2", "55"); calc("90 - 32", "58")
calc("140/2", "70")

# IV. Deux angles inscrits interceptant le même arc
ex(4)
egal("situation : angle PM1Q (M1 à 60°)", angle(P(220), P(60), P(330)), "55")
egal("situation : angle PM2Q (M2 à 110°)", angle(P(220), P(110), P(330)), "55")
egal("situation : angle PM3Q (M3 à 160°)", angle(P(220), P(160), P(330)), "55")
egal("situation : angle POQ", angle(P(220), O, P(330)), "110")
# tangente : A à 270°, B à 350° (angle AOB = 80°), tangente horizontale en A, M à 150°
At, Bt, Mt = P(270), P(350), P(150)
egal("angle AOB (tangente)", angle(At, O, Bt), "80")
egal("angle xAB (x sur la tangente)", angle((At[0] + 1, At[1]), At, Bt), "40")
egal("angle AMB", angle(At, Mt, Bt), "40")
# quadrilatère inscrit : B 220, D 60 de part et d'autre de [AC] avec A 110, C 330
Aq, Bq, Cq, Dq = P(110), P(220), P(330), P(30)
egal("ABC + ADC (quadrilatère inscrit)", angle(Aq, Bq, Cq) + angle(Aq, Dq, Cq), "180")
calc("2*48", "96")
# exercice : A, B, C, D dans cet ordre ; ABD = 30 → arc AD = 60 ; BDC = 40 → arc BC = 80
Ae, Be, Ce, De = P(0), P(100), P(180), P(300)        # dans cet ordre ; arc DA = 60°, arc BC = 80°
egal("exercice : angle ABD", angle(Ae, Be, De), "30")
egal("exercice : angle ACD", angle(Ae, Ce, De), "30")
egal("exercice : angle BDC", angle(Be, De, Ce), "40")
egal("exercice : angle BAC", angle(Be, Ae, Ce), "40")

# V. Évaluation : B 205°, C 335°, A 110°, D 60°, E 25° (antipode de B)
ex(5)
A, B, C, D, E = P(110), P(205), P(335), P(60), P(25)
egal("BOC", angle(B, O, C), "130")
egal("BAC", angle(B, A, C), "65"); egal("BDC", angle(B, D, C), "65")
egal("OBC", angle(O, B, C), "25"); calc("(180 - 130)/2", "25")
vrai("[BE] diamètre", sp.simplify(B[0] + E[0]) == 0 and sp.simplify(B[1] + E[1]) == 0)
egal("BCE", angle(B, C, E), "90"); egal("BEC", angle(B, E, C), "65")
calc("2*27", "54")
egal("équilatéral inscrit : BOC", angle(P(210), O, P(330)), "120")
egal("équilatéral inscrit : BAC", angle(P(210), P(90), P(330)), "60")

sys.exit(fin("f08"))
