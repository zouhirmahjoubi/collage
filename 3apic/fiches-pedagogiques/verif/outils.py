# -*- coding: utf-8 -*-
"""Outils de vérification exacte des réponses du livre (sympy, rationnels exacts).

Dans verif/chNN.py :

    from outils import *
    ex(3)                                   # exercice courant
    calc("47,8 + 125,36", "173,16")         # expression écrite à la française -> résultat imprimé
    egal("aire", 12*7/2, "42")              # valeur calculée en Python -> résultat imprimé
    ident("3(x+2) - x", "2x + 6")           # identité algébrique
    solution("3x + 5 = 20", "5")            # la valeur imprimée vérifie l'équation (et est la seule)
    vrai("angle droit", 35 + 55 == 90)      # test booléen quelconque
    sans_calcul(7, "construction à la règle et au compas")
    fin()                                   # bilan ; code de sortie 1 si une erreur

Écriture française acceptée : virgule décimale, ×, ÷, −, crochets [ ], ^ pour puissance,
espaces fines dans les milliers ("12 500"), fractions a/b, et multiplication implicite
pour ident/solution (2x, 3(x+1)).
"""
import sys
import sympy as sp
from sympy.parsing.sympy_parser import (parse_expr, standard_transformations,
                                        implicit_multiplication_application,
                                        convert_xor)

_TRANSF = standard_transformations + (implicit_multiplication_application, convert_xor)
_etat = {"ex": None, "ok": 0, "ko": [], "exos": set(), "sans": {}}


def _norm(s: str) -> str:
    s = str(s)
    rempl = {"×": "*", "÷": "/", "−": "-", "–": "-", "[": "(", "]": ")", "{": "(", "}": ")",
             " ": "", " ": "", "·": "*", "²": "^2", "³": "^3", "√": "sqrt"}
    for a, b in rempl.items():
        s = s.replace(a, b)
    # espaces entre chiffres (milliers) : "12 500" -> "12500"
    import re
    s = re.sub(r"(?<=\d) (?=\d{3}\b)", "", s)
    s = re.sub(r"(?<=\d),(?=\d)", ".", s)
    # décimaux exacts (pas de flottants) : 1.60 -> Rational('1.60')
    s = re.sub(r"(?<![\w.])(\d+\.\d+)", r"Rational('\1')", s)
    return s


def nb(s):
    """Valeur exacte d'un nombre ou d'une expression numérique écrite à la française."""
    if isinstance(s, (int, sp.Basic)):
        return sp.nsimplify(s, rational=True)
    from fractions import Fraction
    if isinstance(s, Fraction):
        return sp.Rational(s.numerator, s.denominator)
    if isinstance(s, float):
        return sp.nsimplify(s, rational=True)
    return sp.nsimplify(parse_expr(_norm(s), transformations=_TRANSF, evaluate=True), rational=True)


def _expr(s, local=None):
    return parse_expr(_norm(s), transformations=_TRANSF, local_dict=local or {}, evaluate=True)


def ex(n):
    _etat["ex"] = n
    _etat["exos"].add(n)


def _bilan(ok, desc, detail=""):
    if ok:
        _etat["ok"] += 1
    else:
        _etat["ko"].append(f"exercice {_etat['ex']} : {desc} {detail}")


def calc(expression, attendu):
    """L'expression numérique (texte) vaut exactement la valeur imprimée."""
    a = nb(expression)
    b = nb(attendu)
    _bilan(sp.simplify(a - b) == 0, f"{expression} = {attendu}", f"(calcul : {a})")


def approx(expression, attendu, tol):
    """Valeur approchée : |valeur - attendu| <= tol."""
    a = nb(expression) if isinstance(expression, str) else sp.nsimplify(expression)
    b = nb(attendu)
    _bilan(abs(float(a) - float(b)) <= tol, f"{expression} ≈ {attendu}", f"(calcul : {float(a)})")


def egal(desc, valeur, attendu):
    a = nb(valeur) if not isinstance(valeur, str) else nb(valeur)
    b = nb(attendu)
    _bilan(sp.simplify(a - b) == 0, f"{desc} = {attendu}", f"(calcul : {a})")


def ident(gauche, droite, variables="x y z a b c n t"):
    loc = {v: sp.Symbol(v) for v in variables.split()}
    g = _expr(gauche, loc)
    d = _expr(droite, loc)
    _bilan(sp.expand(g - d) == 0, f"{gauche} = {droite}", f"(différence : {sp.expand(g - d)})")


def solution(equation, valeur, inconnue="x"):
    """valeur est l'unique solution de l'équation (équation du 1er degré)."""
    x = sp.Symbol(inconnue)
    g, d = equation.split("=")
    loc = {inconnue: x}
    eqn = sp.Eq(_expr(g, loc), _expr(d, loc))
    sols = sp.solve(eqn, x)
    v = nb(valeur)
    _bilan(len(sols) == 1 and sp.simplify(sols[0] - v) == 0, f"{equation} ⇒ {inconnue} = {valeur}",
           f"(sympy : {sols})")


def solutions(equation, valeurs, inconnue="x"):
    """Ensemble exact des solutions réelles. valeurs : "4 ; -4", ou "" si aucune solution.
    Accepte aussi les inéquations ? non : pour une inéquation, utiliser vrai()."""
    x = sp.Symbol(inconnue, real=True)
    g, d = equation.split("=")
    loc = {inconnue: x}
    eqn = sp.Eq(_expr(g, loc), _expr(d, loc))
    sols = set(sp.simplify(s) for s in sp.solve(eqn, x))
    att = set(sp.simplify(nb(v)) for v in valeurs.split(";") if v.strip())
    ok = len(sols) == len(att) and all(any(sp.simplify(a - s) == 0 for s in sols) for a in att)
    _bilan(ok, f"{equation} ⇒ {{{valeurs}}}", f"(sympy : {sols})")


def systeme(eq1, eq2, x_att, y_att):
    """Système de deux équations en x et y : unique solution (x_att ; y_att)."""
    x, y = sp.symbols("x y")
    loc = {"x": x, "y": y}
    eqs = []
    for e in (eq1, eq2):
        g, d = e.split("=")
        eqs.append(sp.Eq(_expr(g, loc), _expr(d, loc)))
    sol = sp.solve(eqs, [x, y], dict=True)
    ok = len(sol) == 1 and sp.simplify(sol[0][x] - nb(x_att)) == 0 and sp.simplify(sol[0][y] - nb(y_att)) == 0
    _bilan(ok, f"{eq1} ; {eq2} ⇒ ({x_att} ; {y_att})", f"(sympy : {sol})")


def vrai(desc, condition):
    _bilan(bool(condition), desc, "(faux)")


def sans_calcul(n, raison):
    _etat["sans"][n] = raison
    _etat["exos"].add(n)


def resultat():
    return dict(_etat)


def fin(nom=None):
    nom = nom or sys.argv[0]
    print(f"{nom} : {_etat['ok']} vérifications justes, {len(_etat['ko'])} erreurs, "
          f"{len(_etat['exos'])} exercices couverts")
    for k in _etat["ko"]:
        print("  ERREUR", k)
    if __name__ != "__main__" and "--silence" in sys.argv:
        pass
    return 1 if _etat["ko"] else 0


def reinitialiser():
    _etat.update({"ex": None, "ok": 0, "ko": [], "exos": set(), "sans": {}})
