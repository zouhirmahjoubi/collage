# -*- coding: utf-8 -*-
"""Génère les fichiers LaTeX du livre d'exercices 1APIC à partir de sources/chNN.tex.

Format d'une source (une directive par ligne, commençant par @) :

    @chapitre 1
    @titre Opérations sur les nombres entiers et décimaux
    @semestre 1
    @domaine num            (num | geo | stat)
    @objectifs
    \\item ...
    @essentiel
    ... LaTeX libre ...
    @exo 1 | Titre court de l'exercice      (le premier nombre est le niveau 1, 2 ou 3)
    ... énoncé ...
    @sol
    ... corrigé complet ...
    @exo 2 | ...

Les exercices doivent être rangés par niveau croissant. Ils sont numérotés
automatiquement (1, 2, 3...) dans l'ordre du fichier.

Usage :
    python generer.py                 -> gen/ pour tout le livre
    python generer.py --test 5 6      -> build/test-ch05.tex (chapitres 5 et 6 seuls)
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent
SOURCES = RACINE / "sources"
GEN = RACINE / "gen"
BUILD = RACINE / "build"

DOMAINES = {
    "num": ("marine", "Activités numériques"),
    "geo": ("sarcelle", "Géométrie"),
    "stat": ("prune", "Graphiques et statistiques"),
}


class ErreurSource(Exception):
    pass


def lire_source(chemin: Path) -> dict:
    ch = {"objectifs": [], "essentiel": [], "exos": []}
    zone = None
    exo = None
    for num_ligne, ligne in enumerate(chemin.read_text(encoding="utf-8").splitlines(), 1):
        if ligne.startswith("@"):
            m = re.match(r"@(\w+)\s*(.*)$", ligne)
            if not m:
                raise ErreurSource(f"{chemin.name}:{num_ligne}: directive illisible")
            cle, val = m.group(1), m.group(2).strip()
            if cle in ("chapitre", "titre", "semestre", "domaine"):
                ch[cle] = val
                zone = None
            elif cle in ("objectifs", "essentiel"):
                zone = cle
            elif cle == "exo":
                m2 = re.match(r"([123])\s*\|\s*(.+)$", val)
                if not m2:
                    raise ErreurSource(f"{chemin.name}:{num_ligne}: @exo attend 'niveau | titre'")
                exo = {"niveau": int(m2.group(1)), "titre": m2.group(2).strip(),
                       "enonce": [], "sol": [], "ligne": num_ligne}
                ch["exos"].append(exo)
                zone = "enonce"
            elif cle == "sol":
                if exo is None or zone != "enonce":
                    raise ErreurSource(f"{chemin.name}:{num_ligne}: @sol sans @exo avant")
                zone = "sol"
            else:
                raise ErreurSource(f"{chemin.name}:{num_ligne}: directive inconnue @{cle}")
            continue
        if zone in ("objectifs", "essentiel"):
            ch[zone].append(ligne)
        elif zone in ("enonce", "sol"):
            exo[zone].append(ligne)
        elif ligne.strip() and not ligne.lstrip().startswith("%"):
            raise ErreurSource(f"{chemin.name}:{num_ligne}: texte hors bloc : {ligne[:60]}")
    for cle in ("chapitre", "titre", "semestre", "domaine"):
        if cle not in ch:
            raise ErreurSource(f"{chemin.name}: @{cle} manque")
    if ch["domaine"] not in DOMAINES:
        raise ErreurSource(f"{chemin.name}: domaine inconnu {ch['domaine']}")
    niveaux = [e["niveau"] for e in ch["exos"]]
    if niveaux != sorted(niveaux):
        raise ErreurSource(f"{chemin.name}: exercices non rangés par niveau croissant {niveaux}")
    for i, e in enumerate(ch["exos"], 1):
        if not "".join(e["enonce"]).strip():
            raise ErreurSource(f"{chemin.name}: exercice {i} sans énoncé")
        if not "".join(e["sol"]).strip():
            raise ErreurSource(f"{chemin.name}: exercice {i} sans corrigé")
        texte = "\n".join(e["enonce"] + e["sol"])
        if "\u2014" in texte or "\u2014" in e["titre"]:
            raise ErreurSource(f"{chemin.name}: tiret cadratin dans l'exercice {i}")
    ch["chapitre"] = int(ch["chapitre"])
    ch["semestre"] = int(ch["semestre"])
    return ch


def bloc(lignes):
    """Retire les lignes vides de début et de fin."""
    while lignes and not lignes[0].strip():
        lignes = lignes[1:]
    while lignes and not lignes[-1].strip():
        lignes = lignes[:-1]
    return "\n".join(lignes)


def ecrire_chapitre(ch: dict) -> str:
    n = ch["chapitre"]
    couleur, domaine = DOMAINES[ch["domaine"]]
    out = [f"% Fichier généré par generer.py depuis sources/ch{n:02d}.tex : ne pas modifier",
           f"\\debutchapitre{{{n}}}{{{ch['titre']}}}{{{ch['semestre']}}}{{{couleur}}}{{{domaine}}}"]
    if bloc(ch["objectifs"]):
        out += ["\\begin{objectifs}", "\\begin{itemize}", bloc(ch["objectifs"]),
                "\\end{itemize}", "\\end{objectifs}"]
    if bloc(ch["essentiel"]):
        out += ["\\begin{essentiel}", bloc(ch["essentiel"]), "\\end{essentiel}"]
    out.append("\\clearpage")
    niveau = 0
    for i, e in enumerate(ch["exos"], 1):
        if e["niveau"] != niveau:
            niveau = e["niveau"]
            out.append(f"\\partieniveau{{{niveau}}}")
        out += [f"\\begin{{exercice}}{{{n}}}{{{i}}}{{{e['niveau']}}}{{{e['titre']}}}",
                bloc(e["enonce"]), "\\end{exercice}"]
    out.append("\\debutcorriges")
    for i, e in enumerate(ch["exos"], 1):
        out += [f"\\begin{{corrige}}{{{n}}}{{{i}}}{{{e['niveau']}}}{{{e['titre']}}}",
                bloc(e["sol"]), "\\end{corrige}"]
    return "\n".join(out) + "\n"


def ecrire_sommaire(chs) -> str:
    out = ["% Fichier généré par generer.py"]
    sem = None
    for ch in chs:
        if ch["semestre"] != sem:
            sem = ch["semestre"]
            out.append(f"\\sommairesemestre{{{sem}}}")
        couleur, _ = DOMAINES[ch["domaine"]]
        out.append(f"\\lignesommaire{{{ch['chapitre']}}}{{{ch['titre']}}}{{{len(ch['exos'])}}}{{{couleur}}}")
    return "\n".join(out) + "\n"


def charger(numeros=None):
    chs = []
    for f in sorted(SOURCES.glob("ch[0-9][0-9].tex")):
        ch = lire_source(f)
        if numeros and ch["chapitre"] not in numeros:
            continue
        chs.append(ch)
    chs.sort(key=lambda c: c["chapitre"])
    return chs


def main(argv):
    GEN.mkdir(exist_ok=True)
    BUILD.mkdir(exist_ok=True)
    test = "--test" in argv
    numeros = [int(a) for a in argv if a.isdigit()]
    chs = charger(numeros or None)
    if not chs:
        print("Aucun chapitre trouvé.")
        return 1
    for ch in chs:
        (GEN / f"ch{ch['chapitre']:02d}.tex").write_text(ecrire_chapitre(ch), encoding="utf-8")
    total = sum(len(c["exos"]) for c in chs)
    stats = {c["chapitre"]: {"exos": len(c["exos"]),
                             "niveaux": [sum(1 for e in c["exos"] if e["niveau"] == k) for k in (1, 2, 3)]}
             for c in chs}
    if test:
        nom = "test-" + "-".join(f"ch{c['chapitre']:02d}" for c in chs)
        corps = "\n".join(f"\\input{{gen/ch{c['chapitre']:02d}.tex}}" for c in chs)
        (BUILD / f"{nom}.tex").write_text(
            "\\documentclass[11pt,a4paper,oneside,openany]{book}\n"
            "\\input{preambule.tex}\n\\begin{document}\n" + corps + "\n\\end{document}\n",
            encoding="utf-8")
        print(f"build/{nom}.tex écrit ({total} exercices)")
    else:
        (GEN / "sommaire.tex").write_text(ecrire_sommaire(chs), encoding="utf-8")
        lignes = []
        sem = None
        for c in chs:
            if c["semestre"] != sem:
                sem = c["semestre"]
                du_sem = [x for x in chs if x["semestre"] == sem]
                nb_sem = sum(len(x["exos"]) for x in du_sem)
                lignes.append(f"\\pagesemestre{{{sem}}}{{{du_sem[0]['chapitre']}}}"
                              f"{{{du_sem[-1]['chapitre']}}}{{{nb_sem}}}")
            lignes.append(f"\\input{{gen/ch{c['chapitre']:02d}.tex}}")
        # liste des chapitres pour la couverture (LuaLaTeX) et les pages de semestre
        (GEN / "listechap.tex").write_text(
            "\n".join(f"\\chapliste{{{c['chapitre']}}}{{{c['titre']}}}{{{c['semestre']}}}{{{len(c['exos'])}}}"
                      for c in chs) + "\n", encoding="utf-8")
        (GEN / "chapitres.tex").write_text("\n".join(lignes) + "\n", encoding="utf-8")
        (GEN / "stats.tex").write_text(
            f"\\newcommand{{\\nbexercices}}{{{total}}}\n\\newcommand{{\\nbchapitres}}{{{len(chs)}}}\n",
            encoding="utf-8")
        print(f"gen/ écrit : {len(chs)} chapitres, {total} exercices")
    (GEN / "stats.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
    for c in chs:
        nv = stats[c["chapitre"]]["niveaux"]
        print(f"  ch{c['chapitre']:02d} {len(c['exos']):3d} exos (niveaux {nv[0]}/{nv[1]}/{nv[2]})  {c['titre']}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except ErreurSource as err:
        print("ERREUR :", err)
        sys.exit(2)
