"""Contenu de chaque séance du cahier de textes (rempli « comme le professeur »).

Séance de cours : titre du chapitre, puis le plan détaillé du passage traité : I., 1), a)
et, dans chacun, ses éléments dans l'ordre (Définition, Propriété, Règle, Remarque,
Exemple, Exercice d'application...), chacun avec son icône. Jamais les activités.
Plans : plans/plan-<niveau>.json (1APIC : cours steinmaths ; 3APIC : cahier de cours).

Planification :
- début d'année : prise de contact, test diagnostique, révision et soutien, correction du test ;
- devoirs (note 192) : DM corrigé le lundi, DS le jeudi des semaines 5 et 10, DS 3 dans la
  semaine des derniers contrôles (décision 047.26), correction la semaine suivante ; les
  jalons réels du professeur (JALONS) remplacent ces dates ;
- chapitres : au prorata des heures, par segments (SEGMENTS : chapitres faits avant une date,
  par niveau ; les chapitres restants suivent).
"""
import json
import math
import re
from datetime import date, timedelta
from pathlib import Path

ICI = Path(__file__).resolve().parent
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
PLURIEL = {"Définition": "Définitions", "Propriété": "Propriétés", "Règle": "Règles",
           "Remarque": "Remarques", "Exemple": "Exemples", "Théorème": "Théorèmes",
           "Méthode": "Méthodes", "Exercice d'application": "Exercices d'application",
           "Application": "Applications", "Cas particulier": "Cas particuliers"}
ICONE = {"definition": "definition", "propriete": "propriete", "regle": "regle", "remarque": "remarque",
         "theoreme": "theoreme", "reciproque": "theoreme", "consequence": "propriete", "methode": "methode",
         "vocabulaire": "vocabulaire", "notation": "definition", "cas-particulier": "remarque",
         "exemple": "exemple", "application": "exercice", "exercice": "exercice"}
TITRES = {"section": 0, "sous-section": 1, "sous-sous-section": 2}

# ---------------------------------------------------------------- jalons réels (le professeur)
JALONS = {  # (semestre, n° du devoir) : dates réelles
    # Le professeur, 6 décembre 2026 : DS 2 passé le vendredi 4 décembre (1APIC et 3APIC) ;
    # les séances d'avant (jeudi 3 décembre, après la correction du DM 2) : révision seulement.
    ("1", 2): {"dm_donne": date(2026, 11, 26), "dm_corr": [date(2026, 12, 1), date(2026, 12, 2)],
               "revision": [date(2026, 12, 3)], "ds": date(2026, 12, 4)},
}
# chapitres réellement faits, par niveau et par semestre : [(avant cette date, [n° des chapitres])...] ;
# les autres chapitres du semestre suivent, dans l'ordre des numéros.
# Le professeur, 2 décembre 2026 : devoir 1 sur les chapitres 1 à 3 (1APIC : entiers et décimaux,
# fractions, décimaux relatifs ; 3APIC : racines carrées, identités remarquables, puissances, que le
# DM 1 contient), devoir 2 sur les chapitres 4 à 6 (1APIC : relatifs +/-, relatifs ×/÷, puissances ;
# 3APIC : Thalès, Pythagore, ordre et opérations). Le cahier s'arrête là (ARRET dans generer.py).
_FAITS_S1 = [(date(2026, 10, 8), [1, 2, 3]),     # avant le DS 1 du jeudi 8 octobre
             (date(2026, 12, 1), [4, 5, 6])]     # avant la correction du DM 2 (1er et 2 décembre)
SEGMENTS = {"1APIC": {"1": _FAITS_S1}, "3APIC": {"1": _FAITS_S1}}
FIN_CHAP_S1 = {"1APIC": date(2027, 1, 22), "3APIC": date(2027, 1, 8)}

# exercices et situations-problèmes des fiches pédagogiques (9 déc. 2026 : « عمر دفتر النصوص
# انطلاقا من الجذاذات » ; choix du professeur : les titres et les exercices, pas les activités)
EXOS = json.loads((ICI / "plans" / "exercices-fiches.json").read_text(encoding="utf-8"))
EXO_PAR_SEANCE = 2  # exercices réservés par séance d'exercices d'application
EXO_COURS = 2       # au plus, dans une séance de cours


OPERATEURS = {"+", "−", "-", "×", "÷", "=", "≤", "≥", "//", "≠", "≈"}


def insecable(texte):
    """Espaces insécables autour des opérateurs et devant « ; » et « : », pour que la coupure
    de ligne (physiques) tombe entre deux calculs, jamais au milieu d'une expression."""
    t = texte.split(" ")
    out = t[:1]
    for a, b in zip(t, t[1:]):
        colle = a in OPERATEURS or b in OPERATEURS or b in (";", ":", "?")
        out.append((" " if colle else " ") + b)
    return "".join(out)


def cle_section(sect):
    """« II. Ordre et opérations » -> « II » ; titre sans numéro -> « P »."""
    m = re.match(r"([IVX]+)\.", sect or "")
    return m.group(1) if m else ("P" if sect else "")

# ---------------------------------------------------------------- mesure (police du cahier)
MAXL = 6            # lignes de contenu par bloc
MAX_SYNTHESE = 3    # séances « Exercices de synthèse » de suite, au plus, en fin de chapitre
LARG = 91.0         # largeur utile (mm)
RETRAIT = 3.4       # retrait par niveau (mm)
_FIRA = Path.home() / "AppData/Local/Programs/MiKTeX/fonts/opentype/public/fira"
try:  # mêmes graisses que \li et \et dans le .tex (un cran plus gras pour l'impression, 2 déc. 2026)
    from PIL import ImageFont
    _BOOK = ImageFont.truetype(str(_FIRA / "FiraSans-Regular.otf"), 78)    # \FBook 7,8 pt x10
    _MED = ImageFont.truetype(str(_FIRA / "FiraSans-SemiBold.otf"), 78)    # \FSemi (niveau 0)
    _ET = ImageFont.truetype(str(_FIRA / "FiraSans-Medium.otf"), 68)    # étiquettes 6,8 pt
except Exception:  # noqa: BLE001
    _BOOK = _MED = _ET = None


def mm(police, s):
    if police is None:
        return len(s) * 1.45
    return police.getlength(s) / 10 * 0.35278


def largeur_et(lab):        # espace + icône + écart + libellé
    return 1.8 + 2.6 + 0.7 + mm(_ET, lab)


def tex(s):
    for a, b in (("&", "\\&"), ("%", "\\%"), ("#", "\\#"), ("_", "\\_")):
        s = s.replace(a, b)
    return s


def jour_mois(d):
    j = "1\\textsuperscript{er}" if d.day == 1 else str(d.day)
    return f"{JOURS[d.weekday()]} {j} {MOIS[d.month - 1]}"


# ---------------------------------------------------------------- plan -> lignes
def etiquettes(items):
    """Éléments dans l'ordre ; deux identiques qui se suivent -> pluriel."""
    out = []
    for it in items:
        lab = it["titre"].strip() or "Exercice"
        typ = ICONE.get(it["type"], "remarque")
        if out and out[-1][1] == lab:
            out[-1][2] += 1
        else:
            out.append([typ, lab, 1])
    return [(t, PLURIEL.get(l, l + "s") if n > 1 and " " not in l else l) for t, l, n in out]


def logiques(plan):
    """Lignes logiques du chapitre : (niveau, titre, section, [(icône, libellé)])."""
    res, section = [], ""
    for it in plan:
        t = it["type"]
        if t in TITRES:
            num = it.get("num", "")
            titre = (f"{num}. {it['titre']}" if t == "section" else f"{num}) {it['titre']}") if num else it["titre"]
            if t == "section":
                section = titre
            res.append([TITRES[t], titre, section, []])
        elif t != "activite":
            if not res:
                res.append([0, "", section, []])
            res[-1][3].append(it)
    return [(n, ti, s, etiquettes(labs)) for n, ti, s, labs in res]


def physiques(niveau, titre, ets, icone="", genre="t"):
    """Découpe une ligne logique en lignes du bloc : [(niveau, icône, titre, ets, genre)].
    genre : S grand titre (stylo rouge), s petit titre (vert), t texte et éléments (noir)."""
    police = _MED if niveau == 0 else _BOOK
    dispo = LARG - RETRAIT * niveau - (3.3 if icone else 0)
    morceaux, cur = [], ""
    for mot in titre.split(" "):
        essai = f"{cur} {mot}".strip()
        if cur and mm(police, essai) > dispo:
            morceaux.append(cur)
            cur = mot
        else:
            cur = essai
    morceaux.append(cur)
    lignes = [[niveau, icone if k == 0 else "", m, [], genre] for k, m in enumerate(morceaux)]
    reste = dispo - mm(police, morceaux[-1])
    for e in ets:
        w = largeur_et(e[1])
        if w > reste:
            lignes.append([niveau + 1, "", "", [], "t"])
            reste = LARG - RETRAIT * (niveau + 1) - 1.8
        lignes[-1][3].append(e)
        reste -= w
    return lignes


def genre_de(x):
    """Ligne logique -> encre : section (I.) rouge, sous-titres (1), a)) vert, sinon noir."""
    if not x[1]:
        return "t"
    return "S" if x[0] == 0 else "s"


def paquets(lg, n_voulu, n_max):
    """Lignes logiques -> séances (MAXL lignes au plus), le moins de séances possible à partir
    de n_voulu. Une séance qui reprend une section commence par « I. ... (suite) »."""
    def essai(n, forcer=False):
        out, i = [], 0
        for k in range(n):
            if i >= len(lg):
                break
            cible = math.ceil((len(lg) - i) / (n - k))
            lignes, pris = [], 0
            sect = lg[i][2]
            if lg[i][0] > 0 and sect:
                lignes += physiques(0, f"{sect} (suite)" if i > 0 and lg[i - 1][2] == sect else sect, [], "", "S")
            while i < len(lg) and pris < cible:
                if lg[i][0] == 0 and pris > 0 and lg[i][2] != sect and len(lignes) >= MAXL - 2:
                    break
                ph = physiques(*lg[i][:2], lg[i][3], "", genre_de(lg[i]))
                if pris > 0 and len(lignes) + len(ph) > MAXL:
                    break
                lignes += ph
                sect = lg[i][2]
                i += 1
                pris += 1
            out.append((lignes, sect))
        if i < len(lg):
            if not forcer:
                return None
            out[-1][0].extend(ph for x in lg[i:] for ph in physiques(*x[:2], x[3], "", genre_de(x)))
        return out
    n0 = max(1, min(n_voulu, len(lg)))
    for n in range(n0, max(n0, n_max) + 1):
        p = essai(n)
        if p is not None:
            return p
    return essai(max(n0, n_max), forcer=True)


def seances_chapitre(ch, n):
    lg = logiques(ch["plan"])
    sections = list(dict.fromkeys(x[2] for x in lg))
    n_cours = max(1, min(len(lg), n, max(len(sections), round(n * 0.7))))
    p = paquets(lg, n_cours, n) if lg else []
    n_exo = n - len(p)
    lecon = f"Chapitre {ch['numero']} : {ch.get('court') or ch['titre']}"
    # séances d'exercices d'application après chaque section : une entre deux sections (tant qu'il
    # reste une séance de synthèse) ; au-delà de MAX_SYNTHESE séances de synthèse, le surplus va
    # aux sections à tour de rôle, la dernière comprise (chapitre court au plan bref)
    bornes = [j for j, (_, sect) in enumerate(p) if sect and j + 1 < len(p) and p[j + 1][1] != sect]
    appli = dict.fromkeys(bornes, 0)
    for j in bornes:
        if n_exo > 1:
            appli[j] += 1
            n_exo -= 1
    tour = bornes + ([len(p) - 1] if p and p[-1][1] else [])
    k = 0
    while n_exo > MAX_SYNTHESE and tour:
        j = tour[k % len(tour)]
        appli[j] = appli.get(j, 0) + 1
        n_exo -= 1
        k += 1
    # exercices des fiches pédagogiques (plans/exercices-fiches.json), numérotés dans le chapitre :
    # d'abord réservés aux séances d'exercices d'application (2 par séance), le surplus va aux
    # séances de cours qui ont de la place ; les séances de synthèse prennent la liste « synthese »
    # puis les restes. Sans données (chapitres non faits) : les libellés génériques d'avant.
    ex = EXOS.get(ch.get("niveau", ""), {}).get(str(ch["numero"]), {})
    pools = {k: list(v) for k, v in ex.items() if k not in ("situation", "synthese")}
    synth = list(ex.get("synthese", []))
    reserve = {}
    for j, nb in appli.items():
        c = cle_section(p[j][1])
        reserve[c] = reserve.get(c, 0) + EXO_PAR_SEANCE * nb
    titres_sect = [s for s in sections if s]
    num = [0]

    def decaler(lignes):
        """Lignes de suite alignées sur le texte, après l'icône."""
        for li in lignes[1:]:
            li[0] += 1
        return lignes

    def lignes_exo(texte, k):
        return decaler(physiques(1, f"Exercice {k} : {insecable(texte)}", [], "exercice"))

    def remplir(lignes, sources, maxi, garder=None):
        """Ajoute des exercices pris dans les listes sources (dans l'ordre) tant que le bloc a de
        la place ; garder[i] = nombre d'exercices à laisser dans sources[i]."""
        pris = 0
        while pris < maxi:
            i = next((i for i, s in enumerate(sources) if len(s) > (garder[i] if garder else 0)), None)
            if i is None:
                break
            ph = lignes_exo(sources[i][0], num[0] + 1)
            if len(lignes) + len(ph) > MAXL:
                break
            sources[i].pop(0)
            num[0] += 1
            lignes += ph
            pris += 1
        return pris

    def sections_du_bloc(lignes):
        out = []
        for n_, _, t, _, g in lignes:
            t = t.replace(" (suite)", "")
            if n_ == 0 and g == "S" and t:
                s = next((s for s in titres_sect if s.startswith(t)), None)
                if s and cle_section(s) not in out:
                    out.append(cle_section(s))
        return out

    sortie = []
    for j, (lignes, sect) in enumerate(p):
        lignes = list(lignes)
        if j == 0 and ex.get("situation"):
            sit = decaler(physiques(0, f"Situation-problème : {insecable(ex['situation'])}", [], "exemple", "t"))
            if len(lignes) + len(sit) <= MAXL:
                lignes = sit + lignes
        cles = [c for c in sections_du_bloc(lignes) if c in pools]
        remplir(lignes, [pools[c] for c in cles], EXO_COURS, [reserve.get(c, 0) for c in cles])
        sortie.append({"lecon": lecon, "lignes": lignes, "cases": "C"})
        for x in range(appli.get(j, 0)):
            li = physiques(0, "Exercices d'application" + (" (suite)" if x else ""), [], "exercice") + \
                physiques(1, sect, [], "", "S")
            c = cle_section(sect)
            src = [pools.get(c, [])] + [v for k_, v in pools.items() if k_ != c] + [synth]
            remplir(li, src[:1] if pools.get(c) else src, EXO_PAR_SEANCE + 1)
            sortie.append({"lecon": lecon, "cases": "E", "lignes": li})
    for k in range(n_exo):
        li = physiques(0, "Exercices de synthèse" + (" (suite)" if k else ""), [], "exercice")
        if not remplir(li, list(pools.values()) + [synth], EXO_PAR_SEANCE + 1):
            li += physiques(1, "Série d'exercices du chapitre", [])
        sortie.append({"lecon": lecon, "cases": "E", "lignes": li})
    return sortie


def bloc(lecon, textes, cases, icone):
    lignes = []
    for k, t in enumerate(textes):
        lignes += physiques(0 if k == 0 else 1, t, [], icone if k == 0 else "")
    return {"lecon": lecon, "lignes": lignes, "cases": cases}


# ---------------------------------------------------------------- planification
def planifier(niveau, seances, semaine_de, fenetres, chapitres, examens):
    par_semaine = {}
    for d in seances:
        par_semaine.setdefault(semaine_de(d), []).append(d)
    semaines = sorted(par_semaine)
    entree, devoirs = {}, []
    prev = "6e année du primaire" if niveau == "1APIC" else "2e année du collège"

    # début d'année
    debut = [
        bloc("Prise de contact", ["Présentation du professeur et des élèves",
             "Programme de l'année, méthode de travail et règles de la classe",
             "Matériel : cahier, instruments de géométrie, calculatrice",
             "Organisation des devoirs et des évaluations"], "A", "contact"),
        bloc("Test diagnostique", ["Évaluation diagnostique des acquis",
             f"Pré-requis de la {prev}"], "V", "diagnostic"),
        bloc("Révision et soutien", ["Exercices de révision sur les pré-requis",
             "Soutien et remédiation selon les besoins repérés"], "ES", "soutien"),
        bloc("Correction du test diagnostique", ["Correction collective du test",
             "Analyse des erreurs fréquentes et remédiation"], "R", "correction"),
    ]
    for d, e in zip(seances, debut):
        entree[d] = e

    def suivante(cle):
        apres = [c for c in semaines if c > cle]
        return apres[0] if apres else None

    for s in ("1", "2"):
        cles = []
        for num in (5, 10):
            cle = (s, num)
            while cle is not None and len(par_semaine.get(cle, [])) < 4:
                cle = suivante(cle)
            cles.append(cle)
        a, b = fenetres[s]
        cles.append(next(c for c in semaines if c[0] == s and any(a <= d <= b for d in par_semaine[c])))
        for k, cle in enumerate(cles, start=1):
            j = JALONS.get((s, k), {})
            jours = par_semaine[semaine_de(j["ds"])] if "ds" in j else par_semaine[cle]
            dm_corr = j.get("dm_corr", [jours[0]])
            ds = j.get("ds", jours[3] if len(jours) > 3 else jours[-1])
            suiv = suivante(semaine_de(ds))
            if suiv is not None and suiv[0] == s:
                j2 = par_semaine[suiv]
                corr = j2[1] if len(j2) > 1 and k < 3 else j2[0]
            else:
                corr = jours[-1] if jours[-1] > ds else None
            duree = "2 h" if (k == 3 and niveau == "3APIC") else "1 h"
            for x, d in enumerate(dm_corr):
                entree[d] = bloc(f"Correction du devoir à la maison n° {k}" + (" (suite)" if x else ""),
                                 ["Correction collective et remédiation"], "R", "correction")
            revision = j.get("revision", [])
            for d in revision:  # lignes : les chapitres évalués, plus bas
                entree[d] = {"lecon": f"Révision : préparation du devoir surveillé n° {k}",
                             "lignes": [], "cases": "ES"}
            entree[ds] = {"lecon": f"Devoir surveillé n° {k} ({duree})", "lignes": [], "cases": "V"}
            if corr is not None:
                entree[corr] = bloc(f"Correction du devoir surveillé n° {k}",
                                    ["Correction collective et remédiation"], "R", "correction")
            donne = j.get("dm_donne", seances[max(0, seances.index(dm_corr[0]) - 5)])
            devoirs.append({"semestre": s, "k": k, "dm_donne": donne, "dm_corr": dm_corr[0],
                            "ds": ds, "corr": corr, "duree": duree, "revision": revision})

    ds3 = {dv["semestre"]: dv["ds"] for dv in devoirs if dv["k"] == 3}
    libres = lambda cond: [d for d in seances if d not in entree and cond(d)]
    fin_s1 = FIN_CHAP_S1[niveau]
    if niveau == "3APIC":
        l1, l2 = examens["local"]
        for d in libres(lambda d: fin_s1 < d < l1):
            entree[d] = bloc("Révision : préparation de l'examen local",
                             ["Exercices sur les chapitres du semestre 1"], "S", "soutien")
        for x, d in enumerate(libres(lambda d: l2 < d and semaine_de(d)[0] == "1")):
            entree[d] = (bloc("Correction de l'examen local", ["Correction et remédiation"], "R", "correction")
                         if x == 0 else bloc("Soutien et remédiation", ["Bilan du semestre 1"], "S", "soutien"))
        derniere = par_semaine[[c for c in semaines if c[0] == "2"][-1]]
        for d in [d for d in derniere if d not in entree]:
            entree[d] = bloc("Révision : préparation de l'examen régional",
                             ["Exercices sur les chapitres du semestre 2"], "S", "soutien")
    for d in libres(lambda d: semaine_de(d)[0] == "2" and d > ds3["2"]):
        entree[d] = bloc("Soutien et remédiation (fin d'année)", ["Exercices de révision de l'année"], "S", "soutien")

    # chapitres, par segments
    dates_chap = []
    for s in ("1", "2"):
        chs = [c for c in chapitres if str(c["semestre"]) == s]
        fin = fin_s1 if s == "1" else ds3["2"]
        dispo = libres(lambda d: semaine_de(d)[0] == s and d <= fin and (s == "1" or d < fin))
        segs, debut, reste = [], None, list(chs)
        for lim, nums in SEGMENTS.get(niveau, {}).get(s, []):
            segs.append(([d for d in dispo if (debut is None or d >= debut) and d < lim],
                         [c for c in chs if c["numero"] in nums]))
            reste = [c for c in reste if c["numero"] not in nums]
            debut = lim
        segs.append(([d for d in dispo if debut is None or d >= debut], reste))
        for places, groupe in segs:
            if not groupe:
                continue
            if not places:
                raise ValueError(f"{niveau} S{s} : aucune séance libre pour les chapitres "
                                 f"{[c['numero'] for c in groupe]}")
            total = sum(c["heures"] for c in groupe)
            brut = [len(places) * c["heures"] / total for c in groupe]
            n = [max(2, math.floor(x)) for x in brut]
            ordre = sorted(range(len(groupe)), key=lambda i: brut[i] - math.floor(brut[i]), reverse=True)
            i = 0
            while sum(n) < len(places):
                n[ordre[i % len(groupe)]] += 1
                i += 1
            while sum(n) > len(places):
                n[max(range(len(groupe)), key=lambda i: n[i])] -= 1
            pos = 0
            for c, nc in zip(groupe, n):
                mes = places[pos:pos + nc]
                for d, e in zip(mes, seances_chapitre(c, nc)):
                    entree[d] = e
                dates_chap.append({"chapitre": c, "seances": nc, "debut": mes[0], "fin": mes[-1], "dates": mes})
                pos += nc

    for dv in devoirs:
        avant = [x["ds"] for x in devoirs if x["semestre"] == dv["semestre"] and x["ds"] < dv["ds"]]
        depuis = max(avant, default=date(2000, 1, 1))
        dv["chapitres"] = [dc["chapitre"] for dc in dates_chap
                           if str(dc["chapitre"]["semestre"]) == dv["semestre"]
                           and sum(1 for d in dc["dates"] if depuis < d < dv["ds"]) >= min(2, dc["seances"])]
        noms = [f"Ch. {c['numero']} : {c.get('court') or c['titre']}" for c in dv["chapitres"]]
        lignes = [x for t in noms for x in physiques(1, t, [])]
        if len(lignes) > MAXL - 1:
            lignes = physiques(1, "Chapitres " + ", ".join(str(c["numero"]) for c in dv["chapitres"]), [])
        entree[dv["ds"]]["lignes"] = physiques(0, "Chapitres évalués", [], "evaluation") + lignes
        for d in dv["revision"]:
            entree[d]["lignes"] = physiques(0, "Exercices de révision", [], "exercice") + lignes
        e = entree.get(dv["dm_donne"])
        if e is not None and "travail" not in e:
            e["travail"] = f"Devoir à la maison n° {dv['k']}"
            e["pourle"] = jour_mois(dv["dm_corr"])
        veille = entree.get(seances[seances.index(dv["ds"]) - 1])
        if veille is not None and "travail" not in veille:
            veille["travail"] = f"Réviser pour le devoir surveillé n° {dv['k']}"
            veille["pourle"] = jour_mois(dv["ds"])
    return entree, devoirs, dates_chap


def charger_plan(niveau):
    chs = json.loads((ICI / "plans" / f"plan-{niveau}.json").read_text(encoding="utf-8"))["chapitres"]
    for c in chs:
        c["niveau"] = niveau
    return chs
