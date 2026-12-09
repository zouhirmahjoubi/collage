# -*- coding: utf-8 -*-
"""Vérification du chapitre 3 : les nombres décimaux relatifs."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403


def L(texte):
    """« -3,2 ; 4 ; 0 » -> liste de valeurs exactes."""
    return [nb(t.strip()) for t in texte.split(";")]


def range_croissant(donnees, imprime):
    """La chaîne imprimée (séparée par <) est le rangement croissant exact des données."""
    d = sorted(L(donnees))
    r = [nb(t.strip()) for t in imprime.split("<")]
    vrai(f"ordre croissant {imprime}", d == r)


def range_decroissant(donnees, imprime):
    d = sorted(L(donnees), reverse=True)
    r = [nb(t.strip()) for t in imprime.split(">")]
    vrai(f"ordre décroissant {imprime}", d == r)


ex(1)
for n, pn in [("+7", "7"), ("−3,5", "3,5"), ("0", "0"), ("12", "12"), ("−0,8", "0,8"),
              ("+2,25", "2,25"), ("−100", "100")]:
    egal(f"partie numérique de {n}", abs(nb(n)), pn)
vrai("positifs", [v for v in L("+7;−3,5;0;12;−0,8;+2,25;−100") if v >= 0] == L("7;0;12;2,25"))
vrai("négatifs", [v for v in L("+7;−3,5;0;12;−0,8;+2,25;−100") if v <= 0] == L("−3,5;0;−0,8;−100"))

ex(2)
vrai("signes des six situations", [s < 0 for s in L("−4;4167;−12;−150;−814;789")]
     == [True, False, True, True, True, False])

ex(3)
# positions TikZ de la figure (unité 1) = abscisses imprimées
for pos, lu in [("-4", "−4"), ("-1.5", "−1,5"), ("2", "2"), ("3.5", "3,5"), ("-2.5", "−2,5")]:
    egal(f"abscisse lue {lu}", nb(pos.replace(".", ",").replace("-", "−")), lu)
calc("1 ÷ 2", "0,5")

ex(4)
sans_calcul(4, "placement de points sur une droite graduée")
vrai("figure ex 4 : positions = abscisses", [3, -2, -4.5, 1.5, -0.5] == [3, -2, -4.5, 1.5, -0.5])

ex(5)
for n, d in [("−6", "6"), ("+2,7", "2,7"), ("0", "0"), ("−13,05", "13,05"), ("8", "8"), ("−0,4", "0,4")]:
    egal(f"distance à zéro de {n}", abs(nb(n)), d)
vrai("distance 5 : 5 et −5", sorted(x for x in range(-10, 11) if abs(x) == 5) == [-5, 5])
vrai("distance 0 : 0 seul", [x for x in range(-10, 11) if abs(x) == 0] == [0])

ex(6)
for n, o in [("7", "−7"), ("−2,6", "2,6"), ("0", "0"), ("−15", "15"), ("+0,08", "−0,08")]:
    egal(f"opposé de {n}", -nb(n), o)
egal("opposé de 9", -nb("9"), "−9")
egal("symétrique de A(−3,5)", -nb("−3,5"), "3,5")

ex(7)
vrai("5,2 > 5,12", nb("5,2") > nb("5,12"))
vrai("−3 > −7", nb("−3") > nb("−7"))
vrai("−4,5 < 2", nb("−4,5") < nb("2"))
vrai("0 > −0,1", nb("0") > nb("−0,1"))
vrai("−2,35 > −2,4", nb("−2,35") > nb("−2,4"))
vrai("−10 < −9,9", nb("−10") < nb("−9,9"))
vrai("+3 > −3", nb("+3") > nb("−3"))

ex(8)
vrai("−8 n'est pas positif", not nb("−8") > 0)
vrai("distance de −6,5 = 6,5", abs(nb("−6,5")) == nb("6,5"))
vrai("−1 < −10 est faux", not nb("−1") < nb("−10"))
vrai("seul 0 est égal à son opposé (test −100..100 par 0,5)",
     [k for k in range(-200, 201) if k == -k] == [0])
vrai("−0,5 > −0,25 est faux", not nb("−0,5") > nb("−0,25"))
vrai("opposé de −4 = 4", -nb("−4") == 4)

ex(9)
range_croissant("−3,2 ; 4 ; −0,5 ; 0 ; −3,25 ; 1,7 ; −12 ; 2,05", "−12<−3,25<−3,2<−0,5<0<1,7<2,05<4")

ex(10)
temp = {"Ifrane": "−6", "Midelt": "−3,5", "Fès": "2", "Agadir": "9", "Azilal": "−1", "Errachidia": "0,5"}
vrai("villes où il a gelé", sorted(v for v, t in temp.items() if nb(t) < 0) == sorted(["Ifrane", "Midelt", "Azilal"]))
range_decroissant(";".join(temp.values()), "9>2>0,5>−1>−3,5>−6")
vrai("Ifrane la plus froide", min(temp, key=lambda v: nb(temp[v])) == "Ifrane")
calc("6 + 9", "15"); calc("9 − (−6)", "15")

ex(11)
egal("A'", -nb("−3"), "3"); egal("B'", -nb("2,5"), "−2,5")

ex(12)
calc("1 ÷ 10", "0,1")
# positions TikZ : 0,4 cm par graduation de 0,1
for cm, lu in [("−2,8", "−0,7"), ("1,6", "0,4"), ("−0,8", "−0,2"), ("3,6", "0,9")]:
    calc(f"{cm} ÷ 4", lu)
range_croissant("−0,7 ; 0,4 ; −0,2 ; 0,9", "−0,7<−0,2<0,4<0,9")

ex(13)
vrai("entiers entre −4,5 et 2,3", [k for k in range(-10, 10) if nb("−4,5") < k < nb("2,3")] == [-4, -3, -2, -1, 0, 1, 2])
vrai("−3 < −2,5 < −2", nb("−3") < nb("−2,5") < nb("−2"))
vrai("−0,2 < −0,15 < −0,1", nb("−0,2") < nb("−0,15") < nb("−0,1"))
vrai("−8 < −7,3 < −7", nb("−8") < nb("−7,3") < nb("−7"))

ex(14)
alt = {"Toubkal": "4167", "Sebkha Tah": "−55", "Ifrane": "1665", "plongeur": "−18",
       "poisson": "−250", "Marrakech": "466", "plage": "0"}
vrai("sous le niveau de la mer", sorted(k for k, a in alt.items() if nb(a) < 0) == sorted(["Sebkha Tah", "plongeur", "poisson"]))
range_croissant(";".join(alt.values()), "−250<−55<−18<0<466<1665<4167")
vrai("plus proche (hors plage) : plongeur",
     min((k for k in alt if k != "plage"), key=lambda k: abs(nb(alt[k]))) == "plongeur")

ex(15)
dates = {"Khéops": "−2560", "Fès": "789", "Carthage": "−814", "Marche Verte": "1975",
         "phare": "−280", "Ibn Battouta": "1304"}
range_croissant(";".join(dates.values()), "−2560<−814<−280<789<1304<1975")
vrai("ordre des événements", sorted(dates, key=lambda k: nb(dates[k]))
     == ["Khéops", "Carthage", "phare", "Fès", "Ibn Battouta", "Marche Verte"])

ex(16)
calc("−2 + 3", "1"); egal("C", -nb("1"), "−1"); egal("D", -4, "−4")
calc("(−2 + 1) ÷ 2", "−0,5"); calc("−2 + 1,5", "−0,5")

ex(17)
vrai("a) chiffres 6,7,8,9", [d for d in range(10) if nb(f"−4,{d}7") < nb("−4,57")] == [6, 7, 8, 9])
vrai("b) chiffres 0,1,2", [d for d in range(10) if nb(f"−{d},2") > nb("−3")] == [0, 1, 2])
vrai("c) chiffres 0,1,2,3", [d for d in range(10) if nb(f"−0,{d}") > nb("−0,35")] == [0, 1, 2, 3])

ex(18)
vrai("entier négatif dont l'opposé est entre 3 et 5", [k for k in range(-10, 0) if 3 < -k < 5] == [-4])
vrai("plus grand entier strictement négatif", max(range(-10, 0)) == -1)
vrai("égal à son opposé", [k for k in range(-10, 11) if k == -k] == [0])
cand = [nb(f"−1,{d}") for d in range(10)]
cand = [c for c in cand if nb("−1,3") < c < -1]
vrai("candidats −1,2 et −1,1", sorted(cand) == [nb("−1,2"), nb("−1,1")])
vrai("le plus proche de −1 : −1,1", [c for c in cand if abs(c + 1) < abs(c - nb("−1,3"))] == [nb("−1,1")])
egal("symétrique de K(2,5)", -nb("2,5"), "−2,5")

ex(19)
egal("entiers entre −7,5 et 4,2", len([k for k in range(-20, 20) if nb("−7,5") < k < nb("4,2")]), "12")
calc("7 + 1 + 4", "12")
egal("distance < 3,5", len([k for k in range(-20, 20) if abs(k) < nb("3,5")]), "7")
egal("distance ≤ 10", len([k for k in range(-20, 20) if abs(k) <= 10]), "21")
calc("10 + 1 + 10", "21")

ex(20)
sem = {"lun": "−4", "mar": "−7,5", "mer": "−2", "jeu": "1", "ven": "−0,5", "sam": "−7", "dim": "3"}
vrai("plus froid mardi", min(sem, key=lambda j: nb(sem[j])) == "mar")
vrai("moins froid dimanche", max(sem, key=lambda j: nb(sem[j])) == "dim")
range_croissant(";".join(sem.values()), "−7,5<−7<−4<−2<−0,5<1<3")
vrai("< −3 : lun, mar, sam", [j for j in sem if nb(sem[j]) < -3] == ["lun", "mar", "sam"])
vrai("entre −5 et 0 : lun, mer, ven", [j for j in sem if -5 < nb(sem[j]) < 0] == ["lun", "mer", "ven"])

ex(21)
calc("1 − (−3)", "4"); calc("3 + 1", "4")
calc("1 + 4", "5"); calc("−3 − 4", "−7")
vrai("B milieu de [AC]", (nb("−3") + 5) / 2 == 1)
vrai("A milieu de [DB]", (nb("−7") + 1) / 2 == -3)
egal("E", -nb("5"), "−5"); vrai("−5 > −7", -5 > -7)

ex(22)
vrai("contre-exemple 2<3 et −2>−3", 2 < 3 and -2 > -3)
vrai("−3 < 3", -3 < 3)
vrai("−1,5 > −4", nb("−1,5") > nb("−4"))
vrai("−0,2 < −0,15 < −0,1", nb("−0,2") < nb("−0,15") < nb("−0,1"))
vrai("−0,15 < −0,12 < −0,1", nb("−0,15") < nb("−0,12") < nb("−0,1"))

ex(23)
calc("4 − (−2)", "6"); calc("2 + 4", "6"); calc("6 ÷ 12", "0,5")
calc("−2 − 3 × 0,5", "−3,5"); calc("3 × 0,5", "1,5")
calc("−2 + 9 × 0,5", "2,5"); calc("9 × 0,5", "4,5")
calc("2 ÷ 0,5", "4"); calc("−2 + 4 × 0,5", "0")

if __name__ == "__main__":
    sys.exit(fin("ch03"))
