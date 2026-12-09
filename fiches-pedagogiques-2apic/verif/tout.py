# -*- coding: utf-8 -*-
"""Lance toutes les vérifications verif/fNN.py et fait le bilan.   python verif/tout.py"""
import runpy
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ici = Path(__file__).resolve().parent
sys.path.insert(0, str(ici))
import outils  # noqa: E402

ok = ko = 0
for f in sorted(ici.glob("f[0-9][0-9].py")):
    outils.reinitialiser()
    try:
        runpy.run_path(str(f), run_name="verif")
    except SystemExit:
        pass
    r = outils.resultat()
    ok += r["ok"]
    ko += len(r["ko"])
    print(f"{f.stem} : {r['ok']} justes, {len(r['ko'])} erreurs")
    for e in r["ko"]:
        print("   ERREUR", e)
print(f"TOTAL : {ok} vérifications justes, {ko} erreurs")
sys.exit(1 if ko else 0)
