# -*- coding: utf-8 -*-
"""Vérification du chapitre 11 : calcul littéral, développement et factorisation."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from outils import *  # noqa: F401,F403
from outils import _norm, _TRANSF, sp, parse_expr  # noqa: E402


def val(expr, **v):
    """Valeur exacte d'une expression littérale pour des valeurs données des lettres."""
    loc = {k: sp.Symbol(k) for k in v}
    e = parse_expr(_norm(expr), transformations=_TRANSF, local_dict=loc)
    return e.subs({sp.Symbol(k): nb(str(x)) for k, x in v.items()})


ex(1)
ident("3 × x", "3x"); ident("x × 5", "5x"); ident("a × b", "ab"); ident("1 × y", "y")
ident("x × x", "x²"); ident("4 × a × a", "4a²"); ident("2 × (x + 1)", "2(x+1)"); ident("y × y × y", "y³")
ident("7ab", "7 × a × b"); ident("5x²", "5 × x × x"); ident("3(a+2)", "3 × (a + 2)")

ex(2)
for x, a, b, c in [("2", "11", "8", "4"), ("5", "20", "35", "16"), ("1,5", "9,5", "5,25", "2")]:
    egal(f"A({x})", val("3x + 5", x=x), a)
    egal(f"B({x})", val("x² + 2x", x=x), b)
    egal(f"C({x})", val("4(x − 1)", x=x), c)
calc("2,25 + 3", "5,25"); calc("4 × 0,5", "2")

ex(3)
for e, r in [("2x", "20"), ("3x + 4", "34"), ("x²", "100"), ("5(x + 7)", "85"), ("x − 9", "1"), ("x² + 2x", "120")]:
    egal(f"{e} pour x=10", val(e, x=10), r)
vrai("5(x+7) diffère de 5x+7", val("5(x+7)", x=10) != val("5x+7", x=10))

ex(4)
ident("2(L + l)", "2L + 2l", "L l"); ident("c × c", "c²", "c")
calc("4 × 4,5", "18"); calc("4,5 × 4,5", "20,25")
calc("2 × (8 + 5,5)", "27"); calc("8 + 5,5", "13,5"); calc("8 × 5,5", "44")

ex(5)
ident("5x + 3x", "8x"); ident("9a − 4a", "5a"); ident("2x + 7 + 4x", "6x + 7")
ident("6y + 3 − 2y + 5", "4y + 8"); ident("x + x + x", "3x"); ident("3x² + 5x²", "8x²")
ident("4x + 2x² + x + 3x²", "5x² + 5x"); ident("7a + 2 − a − 2", "6a")

ex(6)
ident("3 × 4x", "12x"); ident("2x × 5", "10x"); ident("4a × 3a", "12a²"); ident("x × 6x", "6x²")
ident("2x × 3y", "6xy"); ident("0,5 × 8y", "4y"); ident("5x × x × 2", "10x²"); ident("3a × 2a × a", "6a³")

ex(7)
ident("x + (3 + y)", "x + y + 3"); ident("5 + (x − 2)", "x + 3"); ident("10 − (x + 4)", "6 − x")
ident("8 − (x − 3)", "11 − x"); ident("2x − (x − 7)", "x + 7"); ident("(4a + 1) − (a + 1)", "3a")

ex(8)
ident("3(x + 2)", "3x + 6"); ident("5(2a − 1)", "10a − 5"); ident("4(3 + y)", "12 + 4y")
ident("7(x − 4)", "7x − 28"); ident("x(x + 3)", "x² + 3x"); ident("2a(a + 5)", "2a² + 10a")
ident("0,5(4x + 6)", "2x + 3")

ex(9)
ident("5x + 15", "5(x + 3)"); ident("7a − 14", "7(a − 2)"); ident("12y + 8", "4(3y + 2)")
ident("3x + 3y", "3(x + y)"); ident("x² + 4x", "x(x + 4)"); ident("6a² − 9a", "3a(2a − 3)")

ex(10)
ident("(x + 2)(x + 5)", "x² + 7x + 10"); ident("(a + 3)(2a + 1)", "2a² + 7a + 3")
ident("(x + 4)(y + 1)", "xy + x + 4y + 4"); ident("(2x + 1)(3x + 2)", "6x² + 7x + 2")
ident("(x − 2)(x + 7)", "x² + 5x − 14"); ident("x(x + 7) − 2(x + 7)", "x² + 7x − 2x − 14")

ex(11)
ident("3(x + 4) + 2(x + 1)", "5x + 14"); ident("5(2x + 3) − 4x", "6x + 15")
ident("2(3a + 1) + 4(a − 2)", "10a − 6"); ident("6(x + 2) − 2(x + 5)", "4x + 2")
egal("A(2)", val("3(x + 4) + 2(x + 1)", x=2), "24"); egal("5x+14 pour x=2", val("5x + 14", x=2), "24")

ex(12)
ident("4x + 8y + 12", "4(x + 2y + 3)"); ident("5a² + 10a", "5a(a + 2)")
ident("2x(x + 1) + 3(x + 1)", "(x + 1)(2x + 3)"); ident("7(y − 2) + y(y − 2)", "(y − 2)(7 + y)")
ident("x(x + 5) + (x + 5)", "(x + 5)(x + 1)"); ident("(x + 1)(2x + 3)", "2x² + 5x + 3")

ex(13)
for x, a, b in [(0, "1", "6"), (1, "0", "8"), (2, "3", "10"), (3, "10", "12"), (4, "21", "14")]:
    egal(f"A({x})", val("2x² − 3x + 1", x=x), a)
    egal(f"B({x})", val("3(x + 2) − x", x=x), b)
ident("3(x + 2) − x", "2x + 6")

ex(14)
ident("2(x + x + 3)", "4x + 6"); ident("x(x + 3)", "x² + 3x")
egal("P(5)", val("4x + 6", x=5), "26"); egal("A(5)", val("x² + 3x", x=5), "40")
egal("P(2,5)", val("4x + 6", x="2,5"), "16"); egal("A(2,5)", val("x(x + 3)", x="2,5"), "13,75")

ex(15)
calc("(5 + 4) × 3 − 12", "15"); calc("(2,5 + 4) × 3 − 12", "7,5")
ident("3(x + 4) − 12", "3x"); calc("51 ÷ 3", "17"); calc("(17 + 4) × 3 − 12", "51")

ex(16)
vrai("3x+2 ≠ 5x pour x=2", val("3x+2", x=2) == 8 and val("5x", x=2) == 10)
vrai("x×x ≠ 2x pour x=3", val("x*x", x=3) == 9 and val("2x", x=3) == 6)
ident("2(x + 3)", "2x + 6"); ident("5x − x", "4x"); ident("x + x", "2x"); ident("4(x + 1)", "4x + 4")
vrai("4(x+1) ≠ 4x+1 pour x=0", val("4(x+1)", x=0) == 4 and val("4x+1", x=0) == 1)
vrai("5x−x ≠ 5 pour x=1", val("5x − x", x=1) == 4)

ex(17)
ident("(x + 3)²", "x² + 6x + 9"); ident("(a − 5)²", "a² − 10a + 25"); ident("(x + 4)(x − 4)", "x² − 16")
ident("(2y + 1)²", "4y² + 4y + 1"); ident("(3x − 2)²", "9x² − 12x + 4")
vrai("(x+3)² ≠ x²+9", sp.expand(sp.Symbol('x')**2 + 6*sp.Symbol('x') + 9 - sp.Symbol('x')**2 - 9) != 0)

ex(18)
calc("101²", "10 201"); calc("10000 + 200 + 1", "10 201")
calc("99²", "9 801"); calc("10000 − 200 + 1", "9 801")
calc("49 × 51", "2 499"); calc("102 × 98", "9 996"); calc("31²", "961"); calc("105²", "11 025")

ex(19)
calc("13 × 12 − 10 × 15", "6"); calc("7 × 6 − 4 × 9", "6"); calc("13 × 12", "156")
ident("(x + 3)(x + 2) − x(x + 5)", "6"); ident("(x + 3)(x + 2)", "x² + 5x + 6")
calc("1003 × 1002 − 1000 × 1005", "6")

ex(20)
calc("(3 + 5) × 4 − 8", "24"); calc("(3 × 2 + 6) × 2", "24")
calc("(7 + 5) × 4 − 8", "40"); calc("(7 × 2 + 6) × 2", "40")
ident("4(x + 5) − 8", "4x + 12"); ident("2(2x + 6)", "4x + 12")
solution("4x + 12 = 100", "22"); calc("(100 − 12) ÷ 4", "22")

ex(21)
ident("x² + 2x + 2x + 4", "(x + 2)²"); ident("x × 2", "2x")
calc("(3 + 2)²", "25"); calc("3² + 4 × 3 + 4", "25"); calc("52²", "2 704"); calc("2500 + 200 + 4", "2704")

ex(22)
ident("n + (n + 1) + (n + 2)", "3(n + 1)"); calc("17 + 18 + 19", "54"); calc("3 × 18", "54")
ident("(n + 1)² − n(n + 2)", "1"); calc("2027² − 2026 × 2028", "1")

ex(23)
ident("(a + b)(a − b)", "a² − b²"); calc("1001² − 999²", "4 000"); calc("2000 × 2", "4000")
calc("57² − 43²", "1 400"); calc("100 × 14", "1400"); calc("2026² − 2025²", "4 051")
ident("x² − 49", "(x + 7)(x − 7)")

ex(24)
ident("(x + 3)(x + 2)", "x² + 5x + 6"); ident("x² + 5x + 6 − x²", "5x + 6")
calc("8²", "64"); calc("11 × 10", "110"); egal("aire nouvelle x=8", val("x² + 5x + 6", x=8), "110")
egal("augmentation x=8", val("5x + 6", x=8), "46"); calc("110 − 64", "46")
solution("5x + 6 = 56", "10")

if __name__ == "__main__":
    sys.exit(fin("ch11"))
