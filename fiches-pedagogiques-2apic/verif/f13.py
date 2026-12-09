# -*- coding: utf-8 -*-
"""Vérification exacte des figures et des réponses de la fiche S2-13 : Vecteurs et translation
(fiches/f13.tex). Les vecteurs sont représentés par leurs composantes dans un repère du
quadrillage ; les identités générales (Chasles, parallélogramme) sont vérifiées avec des points
symboliques. Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
import sympy as sp
from outils import *


def P(x, y):
    return sp.Matrix([nb(x), nb(y)])


def V(a, b):
    """vecteur AB"""
    return b - a


def norme(u):
    return sp.sqrt(u.dot(u))


def colin(u, v):
    return sp.simplify(u[0] * v[1] - u[1] * v[0]) == 0


def meme_sens(u, v):
    return colin(u, v) and sp.simplify(u.dot(v)) > 0


def parallelogramme(a, b, c, d):
    """ABCD (dans cet ordre) est un parallélogramme : diagonales [AC] et [BD] de même milieu"""
    return sp.simplify((a + c) / 2 - (b + d) / 2) == sp.zeros(2, 1)


# points symboliques pour les identités générales
xs = sp.symbols("a1 a2 b1 b2 c1 c2 d1 d2 m1 m2")
A_, B_, C_, D_, M_ = (sp.Matrix([xs[2 * i], xs[2 * i + 1]]) for i in range(5))
Z = sp.zeros(2, 1)

# I. Notion de vecteur
ex(1)
# situation : P(0;1), T(1;4), M(2;2) ; saut de 4 à droite et 2 vers le haut
Pp, T, M = P(0, 1), P(1, 4), P(2, 2)
s = P(4, 2)
P1, T1, M1 = Pp + s, T + s, M + s
vrai("situation : P' = (4 ; 3), T' = (5 ; 6), M' = (6 ; 4)", (P1, T1, M1) == (P(4, 3), P(5, 6), P(6, 4)))
vrai("situation : PT = P'T', PM = P'M', TM = T'M'",
     norme(V(Pp, T)) == norme(V(P1, T1)) and norme(V(Pp, M)) == norme(V(P1, M1)) and norme(V(T, M)) == norme(V(T1, M1)))
vrai("situation : figure dans le quadrillage 7 x 6", all(0 <= q[0] <= 7 and 0 <= q[1] <= 6 for q in (Pp, T, M, P1, T1, M1)))
# activité 1 : flèches du quadrillage 10 x 5
AB = V(P(0, 0), P(3, 1)); CD = V(P(4, 2), P(7, 3)); EF = V(P(10, 1), P(7, 0))
GH = V(P(0, 3), P(6, 5)); KL = V(P(8, 3), P(9, 5))
vrai("activité 1 : même direction que AB : CD, EF, GH", colin(AB, CD) and colin(AB, EF) and colin(AB, GH))
vrai("activité 1 : KL pas la même direction", not colin(AB, KL))
vrai("activité 1 : même sens : CD, GH ; pas EF", meme_sens(AB, CD) and meme_sens(AB, GH) and not meme_sens(AB, EF))
vrai("activité 1 : même longueur : CD, EF", norme(CD) == norme(AB) == norme(EF))
egal("activité 1 : GH deux fois plus longue", norme(GH) / norme(AB), "2")
vrai("activité 1 : seul CD est égal à AB", CD == AB and EF != AB and GH != AB and KL != AB)
# figure de la définition : A(0;0), B(3;1), droite (AB) de (-0,6;-0,2) à (3,9;1,3)
vrai("figure définition : prolongements sur (AB)", colin(AB, P("-0,6", "-0,2")) and colin(AB, P("3,9", "1,3")))
# exercice 1 : parallélogramme ABCD (coordonnées d'exemple)
A, B, C, D = P(0, 0), P(4, 0), P(5, 2), P(1, 2)
vrai("exercice 1 : ABCD parallélogramme", parallelogramme(A, B, C, D))
vrai("exercice 1 : DC, CD, BA de même direction que AB",
     colin(V(A, B), V(D, C)) and colin(V(A, B), V(C, D)) and colin(V(A, B), V(B, A)))
vrai("exercice 1 : DC de même sens ; BA, CD de sens contraire, même norme",
     meme_sens(V(A, B), V(D, C)) and not meme_sens(V(A, B), V(B, A)) and not meme_sens(V(A, B), V(C, D))
     and norme(V(B, A)) == norme(V(C, D)) == norme(V(A, B)))
# exercice 2 : triangle équilatéral de côté 4
Mm, Nn, Pq = P(0, 0), P(4, 0), sp.Matrix([2, 2 * sp.sqrt(3)])
vrai("exercice 2 : MN = MP = 4, directions différentes",
     norme(V(Mm, Nn)) == 4 and sp.simplify(norme(V(Mm, Pq)) - 4) == 0 and not colin(V(Mm, Nn), V(Mm, Pq)))
# évaluation : AB = CD (longueurs) sans même direction
vrai("évaluation 4) : contre-exemple (3;1) et (1;3) de même norme", norme(P(3, 1)) == norme(P(1, 3)))
vrai("évaluation 4) : (3;1) et (1;3) non colinéaires", not colin(P(3, 1), P(1, 3)))

# II. Vecteurs égaux, vecteurs opposés
ex(2)
A, B, C = P(0, 0), P(3, 1), P(1, 2)
D = C + V(A, B)
vrai("activité 2 : D = (4 ; 3)", D == P(4, 3))
vrai("activité 2 : ABDC parallélogramme", parallelogramme(A, B, D, C))
vrai("activité 2 : milieu commun I = (2 ; 1,5)", (A + D) / 2 == (B + C) / 2 == P(2, "1,5"))
vrai("figure : dans le quadrillage 4 x 3", all(0 <= q[0] <= 4 and 0 <= q[1] <= 3 for q in (A, B, C, D)))
# propriété : AB = CD <=> [AD] et [BC] de même milieu (identité générale)
vrai("propriété : AB = CD équivaut à milieu(AD) = milieu(BC)",
     sp.simplify((V(A_, B_) - V(C_, D_)) - ((A_ + D_) - (B_ + C_)) * (-1)) == Z)
# méthode au compas : CD = AB et BD = AC dans l'exemple
vrai("méthode : CD = AB et BD = AC", norme(V(C, D)) == norme(V(A, B)) and norme(V(B, D)) == norme(V(A, C)))
# milieu : I milieu de [AB] <=> AI = IB
I_ = (A_ + B_) / 2
vrai("milieu : AI = IB", sp.simplify(V(A_, I_) - V(I_, B_)) == Z)
# exercice 1 : parallélogramme ABCD de centre O
A, B, C, D = P(0, 0), P(4, 0), P(5, 2), P(1, 2)
O = (A + C) / 2
vrai("exercice 1 : AB = DC", V(A, B) == V(D, C)); vrai("exercice 1 : AD = BC", V(A, D) == V(B, C))
vrai("exercice 1 : AO = OC", V(A, O) == V(O, C)); vrai("exercice 1 : OB = DO", V(O, B) == V(D, O))
vrai("exercice 1 : BA = CD", V(B, A) == V(C, D)); vrai("exemple : CD = -AB", V(C, D) == -V(A, B))
vrai("exemple : BO = OD", V(B, O) == V(O, D))
# exercice 2 : BD = AC et CE = AB donnent D = E
Dg = B_ + V(A_, C_); Eg = C_ + V(A_, B_)
vrai("exercice 2 : D = E", sp.simplify(Dg - Eg) == Z)
vrai("exercice 2 : ACDB et ABEC parallélogrammes", parallelogramme(A_, C_, Dg, B_) and parallelogramme(A_, B_, Eg, C_))
# évaluation : MN = QP => MNPQ parallélogramme
M2, N2, Q2 = A_, B_, C_
P2 = Q2 + V(M2, N2)
vrai("évaluation : MNPQ parallélogramme", parallelogramme(M2, N2, P2, Q2))

# III. Translation
ex(3)
vrai("activité 3 : PP' = TT' = MM'", V(Pp, P1) == V(T, T1) == V(M, M1))
vrai("activité 3 : PP'T'T, PP'M'M, TT'M'M parallélogrammes",
     parallelogramme(Pp, P1, T1, T) and parallelogramme(Pp, P1, M1, M) and parallelogramme(T, T1, M1, M))
# figure de la définition : A(0;0), B(2;1), M(0,5;2,2) -> M'(2,5;3,2), N(3;1,5) sur (AB) -> N'(5;2,5)
A, B = P(0, 0), P(2, 1)
M, Mp, N, Np = P("0,5", "2,2"), P("2,5", "3,2"), P(3, "1,5"), P(5, "2,5")
vrai("figure : MM' = AB", V(M, Mp) == V(A, B)); vrai("figure : NN' = AB", V(N, Np) == V(A, B))
vrai("figure : N sur (AB), M hors de (AB)", colin(V(A, B), V(A, N)) and not colin(V(A, B), V(A, M)))
vrai("figure : ABM'M parallélogramme", parallelogramme(A, B, Mp, M))
vrai("figure : droite (AB) prolongée de (-0,4;-0,2) à (5,6;2,8)",
     colin(V(A, B), P("-0,4", "-0,2")) and colin(V(A, B), P("5,6", "2,8")))
vrai("image de A par la translation A -> B : B", A + V(A, B) == B)
# conservation des longueurs (identité générale)
u = V(A_, B_)
vrai("conservation : M'N' = MN", sp.simplify(V(M_ + u, C_ + u) - V(M_, C_)) == Z)
# exercice 1
Dg = C_ + V(A_, B_); Eg = B_ + V(A_, B_)
vrai("exercice 1 : ABDC parallélogramme", parallelogramme(A_, B_, Dg, C_))
vrai("exercice 1 : B milieu de [AE]", sp.simplify((A_ + Eg) / 2 - B_) == Z)
# exercice 2 : déplacement (5 ; 1)
R, S, T2 = P(0, 0), P(3, 2), P(1, 4)
w = P(5, 1)
vrai("exercice 2 : mêmes côtés", norme(V(R + w, S + w)) == norme(V(R, S)) and norme(V(S + w, T2 + w)) == norme(V(S, T2)))
# évaluation : t transforme R en S
U = B_ + V(A_, B_)
vrai("évaluation : S milieu de [RU]", sp.simplify((A_ + U) / 2 - B_) == Z)
vrai("évaluation : l'antécédent de S est R", sp.simplify(A_ + V(A_, B_) - B_) == Z)

# IV. Somme de vecteurs, relation de Chasles
ex(4)
P0, P1b, P2b = P(0, 1), P(4, 3), P(6, 0)
vrai("activité 4 : PP' = (4 ; 2), P'P'' = (2 ; -3)", V(P0, P1b) == P(4, 2) and V(P1b, P2b) == P(2, -3))
vrai("activité 4 : PP'' = (6 ; -1) = somme", V(P0, P2b) == P(6, -1) == V(P0, P1b) + V(P1b, P2b))
vrai("activité 4 : PP' + P'P'' > PP''", norme(V(P0, P1b)) + norme(V(P1b, P2b)) > norme(V(P0, P2b)))
vrai("activité 4 : figure dans le quadrillage 6 x 3", all(0 <= q[0] <= 6 and 0 <= q[1] <= 3 for q in (P0, P1b, P2b)))
vrai("Chasles : AB + BC = AC", sp.simplify(V(A_, B_) + V(B_, C_) - V(A_, C_)) == Z)
vrai("AB + BA = 0", sp.simplify(V(A_, B_) + V(B_, A_)) == Z)
vrai("figure Chasles : A(0;0), B(3;2), C(5;0)", V(P(0, 0), P(3, 2)) + V(P(3, 2), P(5, 0)) == V(P(0, 0), P(5, 0)))
# règle du parallélogramme : A(0;0), B(3;0), C(4;2), D(1;2)
A, B, C, D = P(0, 0), P(3, 0), P(4, 2), P(1, 2)
vrai("figure parallélogramme : ABCD", parallelogramme(A, B, C, D))
vrai("règle : AB + AD = AC", V(A, B) + V(A, D) == V(A, C))
# exercice 1 (points quelconques)
E_, F_, G_ = A_, B_, C_
vrai("ex1 a) MN + NP = MP", sp.simplify(V(A_, B_) + V(B_, C_) - V(A_, C_)) == Z)
vrai("ex1 b) AB + BC + CD = AD", sp.simplify(V(A_, B_) + V(B_, C_) + V(C_, D_) - V(A_, D_)) == Z)
vrai("ex1 c) RS + TR = TS", sp.simplify(V(A_, B_) + V(C_, A_) - V(C_, B_)) == Z)       # R=A, S=B, T=C
vrai("ex1 d) EF + FG + GE = 0", sp.simplify(V(E_, F_) + V(F_, G_) + V(G_, E_)) == Z)
vrai("ex1 c) RS + TR != RR (erreur)", sp.simplify(V(A_, B_) + V(C_, A_)) != Z)
# exercice 2
vrai("ex2 : AC = AB + BC ; KL = KM + ML ; UV = UW + WV",
     sp.simplify(V(A_, B_) + V(B_, C_) - V(A_, C_)) == Z and sp.simplify(V(A_, M_) + V(M_, B_) - V(A_, B_)) == Z)
# exercice 3 : parallélogramme ABCD de centre O
A, B, C, D = P(0, 0), P(4, 0), P(5, 2), P(1, 2)
O = (A + C) / 2
vrai("ex3 : AB + AD = AC", V(A, B) + V(A, D) == V(A, C))
vrai("ex3 : BA + BC = BD", V(B, A) + V(B, C) == V(B, D))
vrai("ex3 : OA + OC = 0 et OC = AO", V(O, A) + V(O, C) == Z and V(O, C) == V(A, O))
# exercice 4 : u (3 ; 1), v (-1 ; 3)
vrai("ex4 : u + v = (2 ; 4)", P(3, 1) + P(-1, 3) == P(2, 4))
# exercice 5 : ABCD parallélogramme, CE = BC
A, B, C, D = P(0, 0), P(4, 0), P(5, 2), P(1, 2)
E = C + V(B, C)
vrai("ex5 : AD = CE", V(A, D) == V(C, E)); vrai("ex5 : ADEC parallélogramme", parallelogramme(A, D, E, C))
vrai("ex5 : AC + CE = AE", V(A, C) + V(C, E) == V(A, E))
# évaluation
vrai("éval : IJ + JK + KL = IL", sp.simplify(V(A_, B_) + V(B_, C_) + V(C_, D_) - V(A_, D_)) == Z)
vrai("éval : AB + CA = CB", sp.simplify(V(A_, B_) + V(C_, A_) - V(C_, B_)) == Z)
vrai("éval : MN = MP + PN", sp.simplify(V(A_, C_) + V(C_, B_) - V(A_, B_)) == Z)

# V. Synthèse, évaluation, soutien
ex(5)
A, B, C, D = P(0, 0), P(4, 0), P(5, 2), P(1, 2)
O = (A + C) / 2
vrai("sommative 1 : AB = DC, BC = AD, CD = -AB", V(A, B) == V(D, C) and V(B, C) == V(A, D) and V(C, D) == -V(A, B))
vrai("sommative 2 : AB + BC + CA = 0", sp.simplify(V(A_, B_) + V(B_, C_) + V(C_, A_)) == Z)
H = C_ + V(A_, B_); K = B_ + V(A_, B_)              # E = A_, F = B_, G = C_
vrai("sommative 3 : EFHG parallélogramme", parallelogramme(A_, B_, H, C_))
vrai("sommative 3 : F milieu de [EK]", sp.simplify((A_ + K) / 2 - B_) == Z)
vrai("sommative 4 : AB + AD = AC ; OA + OC = 0", V(A, B) + V(A, D) == V(A, C) and V(O, A) + V(O, C) == Z)
# soutien : translation (2 ; 3) ; ABC'C parallélogramme
Cc = P(5, 1); Ccp = Cc + P(2, 3)
vrai("soutien : ABC'C parallélogramme", parallelogramme(P(0, 0), P(2, 3), Ccp, Cc))
vrai("approfondissement : AB + CD = AD + CB",
     sp.simplify(V(A_, B_) + V(C_, D_) - V(A_, D_) - V(C_, B_)) == Z)

sys.exit(fin("f13"))
