"""Fusionne les plans transcrits du cahier 3APIC (plan_A/B/C.json) dans
E:\\1apic\\cahier-de-textes\\plans\\plan-3APIC.json (titres, heures et domaines conservés)."""
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
CIBLE = Path(r"E:\1apic\cahier-de-textes\plans\plan-3APIC.json")
GARDER = {"section", "sous-section", "sous-sous-section", "definition", "propriete", "regle",
          "remarque", "theoreme", "reciproque", "consequence", "methode", "vocabulaire",
          "notation", "cas-particulier"}
CERCLES = dict(zip("①②③④⑤⑥⑦⑧⑨", "123456789"))

base = json.loads(CIBLE.read_text(encoding="utf-8"))
transcrits = {}
for f in ("plan_A.json", "plan_B.json", "plan_C.json"):
    p = ICI / f
    if not p.exists():
        print("absent :", f)
        continue
    for ch in json.loads(p.read_text(encoding="utf-8"))["chapitres"]:
        transcrits[(int(ch["semestre"]), int(ch["numero"]))] = ch

def propre(t):
    t = "".join(CERCLES.get(c, c) for c in t)
    t = re.sub(r"\s+", " ", t).strip(" :")
    t = re.sub(r"^[-–]\s*", "", t)
    t = re.sub(r"\+ ou -$", "+ ou −", re.sub(r"\+ et -$", "+ et −", t))
    # lapsus du cahier : « d'un angle droit » pour un angle aigu (rapports trigonométriques)
    t = t.replace("d'un angle droit", "d'un angle aigu")
    return t


def titre_sous_section(t):
    """« Propriété 1 : la relation entre ... » -> « La relation entre ... » (le libellé suit)."""
    m = re.match(r"^Propriété \d+ ?: ?(.+)$", t)
    return m.group(1)[0].upper() + m.group(1)[1:] if m else t

incertains = []
for ch in base["chapitres"]:
    tr = transcrits.get((ch["semestre"], ch["numero"]))
    if tr is None:
        continue
    plan = []
    section, apres_autre = "", False
    GENERIQUE = {"theoreme": "Théorème", "reciproque": "Réciproque", "propriete": "Propriété",
                 "definition": "Définition", "regle": "Règle"}
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("é", "e").replace("è", "e"))
    for it in tr["plan"]:
        if it.get("type") == "autre":           # « Techniques et astuces », « Résultat »...
            apres_autre = True
            continue
        if it.get("type") in ("section", "sous-section"):
            apres_autre = False
        if it.get("type") not in GARDER:
            continue
        if it["type"] == "sous-sous-section" and apres_autre:
            continue                            # sous-titres d'un encadré hors plan
        e = {"type": it["type"], "titre": propre(it.get("titre", ""))}
        titre_long = re.match(r"^Propri[ée]t[ée] \d+ ?: ?(.{15,})$", e["titre"])
        if e["type"] in ("sous-section", "sous-sous-section") and not titre_long:
            # le cahier numérote souvent les libellés : « 1) Définition », « a- Propo 1 », « b- Exemples »
            if re.match(r"^(Exemples?|Exercices?|Applications?|Activit[ée]s?|Solutions?|Correction|"
                        r"Figure|R[ée]ponse)\b", e["titre"], re.I):
                continue
            # « I- Rappel » des statistiques : liste de termes, pas des titres -> un seul libellé
            if norm(section) == norm("Rappel") and (ch["semestre"], ch["numero"]) == (2, 7):
                if not plan or plan[-1].get("titre") != "Vocabulaire statistique":
                    plan.append({"type": "vocabulaire", "titre": "Vocabulaire statistique"})
                continue
            for motif, typ in ((r"^D[ée]finitions?\b", "definition"), (r"^Propri[ée]t[ée]s?\b", "propriete"),
                               (r"^R[èe]gles?\b", "regle"), (r"^Remarques?\b", "remarque"),
                               (r"^M[ée]thodes?\b", "methode"), (r"^Th[ée]or[èe]me\b", "theoreme"),
                               (r"^Vocabulaire\b", "vocabulaire"), (r"^Cas particuliers?\b", "cas-particulier"),
                               (r"^Cons[ée]quences?\b", "consequence"), (r"^Notations?\b", "notation")):
                if re.match(motif, e["titre"], re.I):
                    e["type"] = typ
                    break
        if e["type"] == "section":
            section = e["titre"]
        if e["type"] == "sous-section":
            e["titre"] = titre_sous_section(e["titre"])
            if norm(e["titre"]) == norm(section):
                continue                        # même titre que la section : redondant
        if e["type"] in GENERIQUE and norm(e["titre"]) == norm(section):
            e["titre"] = GENERIQUE[e["type"]]
        if it.get("num") and e["type"] in ("section", "sous-section", "sous-sous-section"):
            e["num"] = propre(str(it["num"]))
        if it.get("incertain"):
            incertains.append((ch["semestre"], ch["numero"], e["titre"]))
        plan.append(e)
    ch["plan"] = plan
    ch["source"] = f"Cahier de cours 3APIC (manuscrit), p. {tr.get('pages', ['?', '?'])[0]}-{tr.get('pages', ['?', '?'])[-1]}"

CIBLE.write_text(json.dumps(base, ensure_ascii=False, indent=1), encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
for ch in base["chapitres"]:
    print(f"\n== S{ch['semestre']} Ch.{ch['numero']} {ch['titre']} ({len(ch['plan'])} éléments)")
    for it in ch["plan"]:
        ind = {"section": "", "sous-section": "   ", "sous-sous-section": "      "}.get(it["type"], "         ")
        print(ind + (it.get("num", "") + " " if it.get("num") else "") + it["titre"])
print("\nincertains :", incertains)
