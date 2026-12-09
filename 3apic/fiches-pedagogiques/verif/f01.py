# -*- coding: utf-8 -*-
"""Vérification exacte des calculs de la fiche S1-1 : Les racines carrées (fiches/f01.tex).
Les numéros ex() suivent les parties de la fiche (I = 1, II = 2, ...)."""
import sys
from outils import *

# I. Situation de départ et rappels
ex(1)
calc("5^2 + 5^2", "50")
vrai("7 < sqrt(50) < 7,1", 7 < nb("sqrt(50)") < nb("7,1"))
calc("7,1^2", "50,41")
calc("(-6)^2", "36"); calc("0,3^2", "0,09"); calc("(2/3)^2", "4/9")
# exemples de la définition
calc("sqrt(49)", "7"); calc("sqrt(0,25)", "0,5"); calc("sqrt(9/16)", "3/4")
calc("sqrt(1,44)", "1,2"); calc("sqrt(7)^2", "7"); calc("sqrt((-5)^2)", "5")
# application
calc("sqrt(81)", "9"); calc("sqrt(0,09)", "0,3"); calc("sqrt(25/36)", "5/6")
calc("sqrt(3^2)", "3"); calc("sqrt((-6)^2)", "6"); calc("sqrt(11)^2", "11"); calc("(2*sqrt(5))^2", "20")
approx("sqrt(50)", "7,07", 0.005)
approx("sqrt(30)", "5,5", 0.05)

# II. Équation x² = a
ex(2)
solutions("x^2 = 16", "4 ; -4"); solutions("x^2 = 0", "0"); solutions("x^2 = -25", "")
solutions("x^2 = 7", "sqrt(7) ; -sqrt(7)"); solutions("x^2 = -9", "")
solutions("(x-1)^2 = 9", "4 ; -2"); solutions("x^2 = 100", "10 ; -10")
solutions("x^2 = 25", "5 ; -5"); solutions("x^2 = 13", "sqrt(13) ; -sqrt(13)")
solutions("x^2 + 4 = 0", ""); solutions("2x^2 = 18", "3 ; -3")
solutions("x^2 - 5 = 0", "sqrt(5) ; -sqrt(5)"); solutions("(x+2)^2 = 16", "2 ; -6")
solutions("x^2 = 64", "8 ; -8"); solutions("x^2 = 49", "7 ; -7"); solutions("x^2 = -1", "")

# III. Produit
ex(3)
calc("sqrt(4*9)", "6"); calc("sqrt(4)*sqrt(9)", "6"); calc("sqrt(9+16)", "5"); calc("sqrt(9)+sqrt(16)", "7")
calc("sqrt(16*25)", "sqrt(16)*sqrt(25)")
calc("sqrt(2)*sqrt(8)", "4"); calc("sqrt(3)*sqrt(12)", "6"); calc("sqrt(5)*sqrt(20)", "10")
calc("sqrt(2)*sqrt(18)", "6")
calc("sqrt(50)", "5sqrt(2)"); calc("sqrt(12)", "2sqrt(3)"); calc("sqrt(72)", "6sqrt(2)"); calc("sqrt(75)", "5sqrt(3)")
calc("3sqrt(2) + sqrt(8) - sqrt(50)", "0")
calc("sqrt(18)", "3sqrt(2)"); calc("sqrt(27) + sqrt(12)", "5sqrt(3)"); calc("2sqrt(20) - sqrt(45)", "sqrt(5)")
calc("sqrt(5)*sqrt(20)", "10"); calc("2sqrt(3)*5sqrt(6)", "30sqrt(2)")
calc("sqrt(48)", "4sqrt(3)"); calc("sqrt(98)", "7sqrt(2)"); calc("sqrt(200)", "10sqrt(2)")
calc("sqrt(32) - 3sqrt(8) + sqrt(2)", "-sqrt(2)")

# IV. Quotient
ex(4)
calc("sqrt(36/4)", "3"); calc("sqrt(36)/sqrt(4)", "3"); calc("sqrt(100/25)", "sqrt(100)/sqrt(25)")
calc("sqrt(16/25)", "4/5"); calc("sqrt(3/4)", "sqrt(3)/2"); calc("sqrt(50)/sqrt(2)", "5"); calc("sqrt(0,49)", "0,7")
calc("sqrt(27)/sqrt(3)", "3")
calc("sqrt(49/81)", "7/9"); calc("sqrt(72)/sqrt(8)", "3"); calc("sqrt(5/9)", "sqrt(5)/3")
calc("sqrt(1/100)", "1/10"); calc("sqrt(8/50)", "2/5")
calc("sqrt(0,64)", "0,8"); calc("sqrt(9/49)", "3/7"); calc("sqrt(45)", "3sqrt(5)"); calc("sqrt(12)/sqrt(3)", "2")

# V. Dénominateur rationnel
ex(5)
calc("1/sqrt(2)", "sqrt(2)/2"); approx("1,414/2", "0,707", 0.0005)
calc("6/sqrt(3)", "2sqrt(3)"); calc("5/(2sqrt(5))", "sqrt(5)/2")
ident("(a + sqrt(b))*(a - sqrt(b))", "a^2 - b")
calc("1/(sqrt(3)+1)", "(sqrt(3)-1)/2"); calc("2/(3-sqrt(5))", "(3+sqrt(5))/2")
calc("4/(sqrt(7)-sqrt(3))", "sqrt(7)+sqrt(3)")
calc("3/sqrt(6)", "sqrt(6)/2"); calc("10/sqrt(5)", "2sqrt(5)"); calc("1/(sqrt(2)-1)", "sqrt(2)+1")
calc("6/(sqrt(5)+sqrt(2))", "2(sqrt(5)-sqrt(2))")
calc("4/sqrt(2)", "2sqrt(2)"); calc("3/(2sqrt(3))", "sqrt(3)/2"); calc("2/(sqrt(3)-1)", "sqrt(3)+1")

# VI. Évaluation et soutien
ex(6)
calc("sqrt(48) - 2sqrt(27) + sqrt(75)", "3sqrt(3)")
calc("(sqrt(5)-2)(sqrt(5)+2)", "1")
solutions("x^2 = 12", "2sqrt(3) ; -2sqrt(3)")
calc("1/(sqrt(5)-2)", "sqrt(5)+2")
calc("sqrt((-7)^2)", "7"); calc("sqrt(8) + sqrt(18)", "5sqrt(2)")
calc("1/(sqrt(2)+1) + 1/(sqrt(2)-1)", "2sqrt(2)")
calc("sqrt(72)", "2sqrt(18)")   # écriture juste mais non simplifiée (erreur citée dans la fiche)
vrai("sqrt(9+16) != 7", nb("sqrt(9+16)") != 7)

sys.exit(fin("f01"))
