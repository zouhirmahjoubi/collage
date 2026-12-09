# -*- coding: utf-8 -*-
"""Contrôles de forme sur toutes les sources : nombre d'exercices, niveaux, tirets, macros interdites.

    python outils/lint.py
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from generer import lire_source  # noqa: E402

problemes = 0
for src in sorted((RACINE / "sources").glob("ch[0-9][0-9].tex")):
    ch = lire_source(src)
    texte = src.read_text(encoding="utf-8")
    nb = len(ch["exos"])
    niv = [sum(1 for e in ch["exos"] if e["niveau"] == k) for k in (1, 2, 3)]
    msgs = []
    if not 20 <= nb <= 25:
        msgs.append(f"{nb} exercices (attendu 20 à 25)")
    if min(niv) < 4:
        msgs.append(f"niveaux déséquilibrés {niv}")
    for motif, nom in [("\u2014", "tiret cadratin"), ("\u2013", "tiret demi-cadratin"),
                       (r"\\newcommand|\\renewcommand(?!\{\\arraystretch\}|\{\\tabcolsep\})|\\def\\", "définition de macro"),
                       (r"\\color\{orange\}|text=orange", "texte orange"),
                       ("--- ", "tiret LaTeX ---")]:
        n = len(re.findall(motif, texte))
        if n:
            msgs.append(f"{n} × {nom}")
    for i, e in enumerate(ch["exos"], 1):
        sol = "\n".join(e["sol"])
        sol_sans_math = re.sub(r"!\d|!\w+!|\\!", "", re.sub(r"\$[^$]*\$", "", sol))
        if "!" in sol_sans_math.replace("\\!", ""):
            msgs.append(f"exercice {i} : point d'exclamation dans le corrigé")
        if "\\rep{" not in sol and "\\vf{" not in sol and "tikzpicture" not in sol:
            msgs.append(f"exercice {i} : pas de \\rep ni \\vf ni figure dans le corrigé")
    etat = "OK" if not msgs else "À VOIR"
    print(f"ch{ch['chapitre']:02d} {etat:7s} {nb} exos {niv}  {ch['titre']}")
    for m in msgs:
        print("     ", m)
    problemes += len(msgs)
print("problèmes :", problemes)
