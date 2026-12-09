# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S1-3 : Les nombres décimaux relatifs (fiches/f03.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
from outils import *


def croissant(desc, liste):
    v = [nb(x) for x in liste]
    vrai(desc, all(a < b for a, b in zip(v, v[1:])))


def est_entier(x):
    return nb(x).q == 1


# I. Introduction
ex(1)
liste = ["-5", "13,5", "-1,5", "-2", "-3", "0", "12", "+1", "6", "-0,5"]
neg = [x for x in liste if nb(x) <= 0]
pos = [x for x in liste if nb(x) >= 0]
ent = [x for x in liste if est_entier(x)]
vrai("négatifs", neg == ["-5", "-1,5", "-2", "-3", "0", "-0,5"])
vrai("positifs", set(pos) == {"13,5", "12", "+1", "6", "0"})
vrai("entiers relatifs", ent == ["-5", "-2", "-3", "0", "12", "+1", "6"])
vrai("-3,2 et 5,4 non entiers", not est_entier("-3,2") and not est_entier("5,4"))
vrai("2022 et -5 entiers", est_entier("2022") and est_entier("-5"))
vrai("-0,7 négatif", nb("-0,7") < 0)

# II. Droite graduée
ex(2)
vrai("A(2) à 2 unités à droite, B(-4) à 4 unités à gauche", nb("2") - 0 == 2 and 0 - nb("-4") == 4)
pts = {"A": -4, "B": nb("-2,5"), "O": 0, "I": 1, "C": 4}   # figure de l'institutionnalisation
vrai("abscisses de la figure", pts == {"A": -4, "B": nb("-2.5"), "O": 0, "I": 1, "C": 4})
lect = {"E": -3, "F": nb("-1,5"), "G": 2, "H": nb("3,5")}    # figure de l'application
vrai("lecture E F G H", lect == {"E": nb("-3"), "F": nb("-1.5"), "G": nb("2"), "H": nb("3.5")})
calc("(-3 + -2)/2", "-2,5"); calc("(1 + 2)/2", "1,5")
vrai("F n'est pas en -2,5", lect["F"] != nb("-2,5"))
calc("0 - 3,5", "-3,5")

# III. Distance à zéro et opposé
ex(3)
calc("-(2)", "-2"); calc("-(-4)", "4"); calc("Abs(-4)", "4"); calc("Abs(4)", "4"); calc("Abs(2)", "2"); calc("Abs(-2)", "2")
calc("-(3,5)", "-3,5")
calc("Abs(-3)", "3"); calc("Abs(3,5)", "3,5"); calc("Abs(-1,3)", "1,3")
calc("-(2)", "-2"); calc("-(-1)", "1"); calc("-(0)", "0"); calc("-(-7)", "7"); calc("Abs(-12)", "12")
vrai("-3 et 3 opposés", nb("-3") + nb("3") == 0 and abs(nb("-3")) == abs(nb("3")))
vrai("A(-3) et C(3) opposés", nb("-3") == -nb("3"))
for x, d, o in [("-7", "7", "7"), ("4,5", "4,5", "-4,5"), ("-0,8", "0,8", "0,8"), ("0", "0", "0")]:
    calc(f"Abs({x})", d); calc(f"-({x})", o)
vrai("distance à zéro 6 : 6 et -6", {abs(nb("6")), abs(nb("-6"))} == {6})
calc("-(-9,5)", "9,5"); calc("-(12)", "-12")
vrai("figure : -3 et 3 à 3 unités de O", abs(nb("-3")) == 3 and abs(nb("3")) == 3)

# IV. Comparaison
ex(4)
for a, s, b in [("0", "<", "2"), ("2", "<", "5"), ("5", ">", "1"), ("1", ">", "-5"), ("-5", "<", "-2"), ("-2", "<", "0"),
                ("-4", "<", "-1"),
                ("32", ">", "13"), ("31,63", ">", "15,57"), ("1,07", "<", "107"),
                ("-2,5", ">", "-7"), ("-0,2", ">", "-2000"), ("-2,7", "<", "-2"), ("-0,0047", "<", "-0,004"),
                ("4,27", ">", "-427"), ("6", ">", "-7"), ("-3", "<", "5"), ("-17,1", "<", "17,01"),
                ("-9", "<", "-4"),
                ("-2022", "<", "-1011"), ("53", ">", "-11"), ("-11,3033", "<", "-11,303"), ("-3", "<", "0"),
                ("99,9999", ">", "-100")]:
    vrai(f"{a} {s} {b}", nb(a) < nb(b) if s == "<" else nb(a) > nb(b))
vrai("erreur citée : -11,3033 > -11,303 est faux", not nb("-11,3033") > nb("-11,303"))
croissant("rangement du cours", ["-9", "-7", "-5", "-4,3", "-4,02", "4,2", "5", "14,5"])
vrai("même liste", sorted(["-4,3", "4,2", "-5", "-4,02", "5", "-7", "-9", "14,5"], key=nb) ==
     ["-9", "-7", "-5", "-4,3", "-4,02", "4,2", "5", "14,5"])
croissant("ranger -6 ; -1 ; 3", ["-6", "-1", "3"])
l2 = ["-3", "-1,5", "3,2", "-2", "0", "2", "1,6", "-16", "-1", "-2,2"]
vrai("rangement de l'application", sorted(l2, key=nb) == ["-16", "-3", "-2,2", "-2", "-1,5", "-1", "0", "1,6", "2", "3,2"])
croissant("situation : Midelt, Ifrane, Fès, Essaouira", ["-5", "-3", "2", "9"])
vrai("-4 < -3,7 < -3", nb("-4") < nb("-3,7") < nb("-3"))

# V. Évaluation et soutien
ex(5)
l = ["-4", "7,5", "0", "-0,3", "+12", "-8"]
vrai("éval 1 négatifs", [x for x in l if nb(x) <= 0] == ["-4", "0", "-0,3", "-8"])
vrai("éval 1 positifs", [x for x in l if nb(x) >= 0] == ["7,5", "0", "+12"])
vrai("éval 1 entiers", [x for x in l if est_entier(x)] == ["-4", "0", "+12", "-8"])
calc("-(3)", "-3"); calc("Abs(-3,5)", "3,5")
calc("Abs(-6,5)", "6,5"); calc("-(-6,5)", "6,5"); calc("Abs(4)", "4"); calc("-(4)", "-4")
vrai("-8 > -11", nb("-8") > nb("-11")); vrai("-0,5 < 0,2", nb("-0,5") < nb("0,2"))
vrai("rangement éval", sorted(["-2,5", "3", "-4", "0", "1,5", "-1"], key=nb) == ["-4", "-2,5", "-1", "0", "1,5", "3"])
vrai("barème sur 10", 2 + 3 + 2 + 3 == 10)
vrai("-6 < -2", nb("-6") < nb("-2"))
vrai("soutien rangement", sorted(["-1,5", "-1,05", "-1,55"], key=nb) == ["-1,55", "-1,5", "-1,05"])
ent = [k for k in range(-10, 10) if nb("-3,5") < k < nb("2,1")]
vrai("entiers entre -3,5 et 2,1", ent == [-3, -2, -1, 0, 1, 2] and len(ent) == 6)

sys.exit(fin("f03"))
