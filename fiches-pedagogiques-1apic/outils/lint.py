# -*- coding: utf-8 -*-
"""Contrôle de forme des fiches (sans compiler).

    python outils/lint.py            # toutes les fiches présentes
    python outils/lint.py 4 12       # fiches f04 et f12

Vérifie : en-tête conforme au plan 1APIC (semestre, numéro, titre, heures), blocs obligatoires
dans l'ordre, somme des durées des étapes = volume horaire, somme de chaque partie = ligne
correspondante de la répartition horaire, types d'étapes connus, pas de tiret long ni de
tiret moyen, fichier de vérification verif/fNN.py présent.
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PLAN = Path(r"E:\1apic\cahier-de-textes\plans\plan-1APIC.json")
TYPES = {"situation", "rappel", "decouverte", "institution", "application", "evaluation",
         "soutien", "synthese", "devoir", "sommative"}
ORDRE = [r"\begin{fiche}", r"\cadre{", r"\ouverture{", r"\difficultes{", r"\begin{deroulement}",
         r"\end{deroulement}", r"\bilan", r"\end{fiche}"]


def chapitres():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    ch = sorted(plan["chapitres"], key=lambda c: (c["semestre"], c["numero"]))
    return {i + 1: c for i, c in enumerate(ch)}


def heures(txt):
    return float(txt.replace(",", ".").strip())


def controler(n, chap):
    f = RACINE / "fiches" / f"f{n:02d}.tex"
    pb = []
    s = f.read_text(encoding="utf-8")
    m = re.search(r"\\begin\{fiche\}\{(\d)\}\{(\d+)\}\{([^}]*)\}\{(\d+)\}", s)
    if not m:
        return [f"f{n:02d} : \\begin{{fiche}}{{sem}}{{num}}{{titre}}{{heures}} introuvable"]
    sem, num, titre, h = int(m[1]), int(m[2]), m[3], int(m[4])
    if (sem, num, h) != (chap["semestre"], chap["numero"], chap["heures"]):
        pb.append(f"en-tête {sem}/{num}/{h} h, plan {chap['semestre']}/{chap['numero']}/{chap['heures']} h")
    if titre.strip() != chap["titre"].strip():
        pb.append(f"titre « {titre} » différent du plan « {chap['titre']} » (accepté si voulu)")
    pos = [s.find(o) for o in ORDRE]
    for o, p in zip(ORDRE, pos):
        if p < 0:
            pb.append(f"bloc manquant : {o}")
    if all(p >= 0 for p in pos) and pos != sorted(pos):
        pb.append("blocs dans le mauvais ordre (cadre, ouverture, difficultes, deroulement, bilan)")
    # étapes et parties
    corps = s[s.find(r"\begin{deroulement}"):s.find(r"\end{deroulement}")]
    jetons = re.findall(r"\\partie\{([^}]*)\}|\\phase\{(\w+)\}\{(\d+)\}", corps)
    parties, total = [], 0
    for p, t, mnt in jetons:
        if p:
            parties.append(0)
            continue
        if t not in TYPES:
            pb.append(f"type d'étape inconnu : {t}")
        total += int(mnt)
        if not parties:
            pb.append("étape avant la première \\partie")
            parties.append(0)
        parties[-1] += int(mnt)
    if total != h * 60:
        pb.append(f"somme des étapes {total} min, attendu {h * 60} min")
    rh = re.findall(r"\\rh\{[^}]*\}\{(?:[^{}]|\{[^{}]*\})*\}\{([\d,\.]+)\}", s)
    if abs(sum(heures(x) for x in rh) - h) > 1e-9:
        pb.append(f"répartition horaire : total {sum(heures(x) for x in rh)} h, attendu {h} h")
    if len(rh) != len(parties):
        pb.append(f"{len(rh)} lignes \\rh mais {len(parties)} \\partie")
    else:
        for i, (a, b) in enumerate(zip(rh, parties), 1):
            if abs(heures(a) * 60 - b) > 1e-9:
                pb.append(f"partie {i} : étapes {b} min, répartition {a} h")
    for car, nom in (("—", "tiret long"), ("–", "tiret moyen"), (r"\textemdash", "tiret long"),
                     (r"\textendash", "tiret moyen"), ("---", "tiret long")):
        if car in s:
            pb.append(f"{nom} interdit ({s.count(car)} fois)")
    if not (RACINE / "verif" / f"f{n:02d}.py").exists():
        pb.append(f"verif/f{n:02d}.py absent")
    return pb


def main():
    ch = chapitres()
    demandes = [int(a) for a in sys.argv[1:]] or sorted(
        int(p.stem[1:]) for p in (RACINE / "fiches").glob("f[0-9][0-9].tex"))
    total = 0
    for n in demandes:
        pb = controler(n, ch[n])
        total += len(pb)
        etat = "ok" if not pb else f"{len(pb)} problème(s)"
        print(f"f{n:02d} {ch[n]['titre']} : {etat}")
        for p in pb:
            print("   -", p)
    print(f"bilan : {total} problème(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
