# -*- coding: utf-8 -*-
"""Lance toutes les vérifications verif/chNN.py et contrôle que chaque exercice
de sources/chNN.tex est vérifié (ou déclaré sans calcul).

    python verif/tout.py          (tous les chapitres présents)
    python verif/tout.py 5 6      (chapitres 5 et 6)
"""
import importlib.util
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(RACINE))
import outils  # noqa: E402
from generer import lire_source  # noqa: E402


def main(argv):
    numeros = [int(a) for a in argv if a.isdigit()]
    total_ok = 0
    erreurs = 0
    for src in sorted((RACINE / "sources").glob("ch[0-9][0-9].tex")):
        n = int(src.stem[2:])
        if numeros and n not in numeros:
            continue
        ch = lire_source(src)
        nb_exos = len(ch["exos"])
        script = ICI / f"ch{n:02d}.py"
        if not script.exists():
            print(f"ch{n:02d} : PAS DE SCRIPT DE VÉRIFICATION")
            erreurs += 1
            continue
        outils.reinitialiser()
        spec = importlib.util.spec_from_file_location(f"verif_ch{n:02d}", script)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        r = outils.resultat()
        manquants = sorted(set(range(1, nb_exos + 1)) - r["exos"])
        en_trop = sorted(r["exos"] - set(range(1, nb_exos + 1)))
        etat = "OK" if not r["ko"] and not manquants and not en_trop else "À REVOIR"
        print(f"ch{n:02d} {etat:8s} {r['ok']:4d} vérifications, {len(r['ko'])} erreurs, "
              f"{nb_exos} exercices, sans calcul : {sorted(r['sans'])}")
        for k in r["ko"]:
            print("     ERREUR", k)
        if manquants:
            print("     exercices non vérifiés :", manquants)
        if en_trop:
            print("     numéros inconnus dans le script :", en_trop)
        total_ok += r["ok"]
        erreurs += len(r["ko"]) + len(manquants) + len(en_trop)
    print(f"TOTAL : {total_ok} vérifications justes, {erreurs} problèmes")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
