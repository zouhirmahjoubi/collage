"""Vérification indépendante des dates imprimées dans le cahier de textes.

Usage : python verifier.py   (après python generer.py)
Les données officielles sont saisies ici une seconde fois, sans importer generer.py,
puis comparées aux fichiers gen/*.tex lus comme du texte.
"""
import re
import sys
from datetime import date, timedelta
from pathlib import Path

GEN = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "gen"
ERREURS = []


def erreur(msg):
    ERREURS.append(msg)


# --- décision n° 047.26 du 3 juillet 2026, annexes 1 et 2 (jours de semaine tels qu'imprimés)
IMPRIME = {  # date : jour imprimé dans la décision (0 = lundi)
    date(2026, 9, 1): 1, date(2026, 9, 2): 2, date(2026, 9, 3): 3, date(2026, 9, 4): 4,
    date(2026, 9, 5): 5, date(2026, 9, 7): 0,
    date(2026, 10, 18): 6, date(2026, 10, 25): 6, date(2026, 10, 31): 5, date(2026, 11, 6): 4,
    date(2026, 11, 18): 2, date(2026, 12, 6): 6, date(2026, 12, 13): 6, date(2027, 1, 1): 4,
    date(2027, 1, 11): 0, date(2027, 1, 14): 3, date(2027, 1, 24): 6, date(2027, 1, 31): 6,
    date(2027, 3, 21): 6, date(2027, 3, 28): 6, date(2027, 5, 1): 5, date(2027, 5, 9): 6,
    date(2027, 5, 16): 6,
}
for d, j in IMPRIME.items():
    if d.weekday() != j:
        erreur(f"décision : {d} n'est pas le jour imprimé ({j})")

VACANCES = [(date(2026, 10, 18), date(2026, 10, 25)), (date(2026, 12, 6), date(2026, 12, 13)),
            (date(2027, 1, 24), date(2027, 1, 31)), (date(2027, 3, 21), date(2027, 3, 28)),
            (date(2027, 5, 9), date(2027, 5, 16))]
FERIES = {date(2026, 10, 31), date(2026, 11, 6), date(2026, 11, 18), date(2027, 1, 1),
          date(2027, 1, 11), date(2027, 1, 14), date(2027, 5, 1),
          date(2027, 3, 9), date(2027, 3, 10), date(2027, 3, 11),        # aïd al-fitr prévu
          date(2027, 5, 16), date(2027, 5, 17), date(2027, 5, 18),       # aïd al-adha prévu
          date(2027, 6, 6)}                                              # 1er moharram prévu
POSSIBLES = {date(2027, 3, 8), date(2027, 6, 7)}
EXAMENS_3 = {date(2027, 1, 18), date(2027, 1, 19), date(2027, 6, 23), date(2027, 6, 24)}
DEBUT = date(2026, 9, 10)   # début réel des leçons (le professeur), cours officiels le 7
FIN = {"1APIC": date(2027, 6, 25), "3APIC": date(2027, 6, 18)}  # dernier jour de classe
RAMADAN = (date(2027, 2, 8), date(2027, 3, 9))
DEBUT_S2 = date(2027, 2, 1)
# le professeur, 2 décembre 2026 : le cahier se remplit jusqu'à la correction du DM 2 (1er et 2 décembre),
# pas toute l'année. DS 1 le jeudi 8 octobre sur les chapitres 1 à 3 (en 3APIC, les puissances comprises),
# DS 2 sur les chapitres 4 à 6, dans l'ordre des numéros, aux deux niveaux.
# Le professeur, 6 décembre 2026 : DS 2 passé le vendredi 4 décembre aux deux niveaux ; le jeudi 3,
# après la correction du DM 2, révision seulement. Le cahier se remplit jusqu'au DS 2.
ARRET = date(2026, 12, 4)
DS1, DS2 = date(2026, 10, 8), date(2026, 12, 4)
DM2_CORR = [date(2026, 12, 1), date(2026, 12, 2)]
REVISION_DS2 = [date(2026, 12, 3)]
CHAPITRES_AVANT_DS1, CHAPITRES_APRES_DS1 = {1, 2, 3}, {4, 5, 6}
DEVOIRS_ECRITS = {("1", "1", "Correction du devoir à la maison"), ("1", "1", "Devoir surveillé"),
                  ("1", "1", "Correction du devoir surveillé"), ("1", "2", "Correction du devoir à la maison"),
                  ("1", "2", "Devoir surveillé")}

# --- emploi du temps lu sur la photo (jour -> heure de début)
EDT = {"1APIC1": {0: 15, 1: 11, 2: 15, 3: 10, 4: 17}, "1APIC2": {0: 17, 1: 10, 2: 17, 3: 11, 4: 16},
       "3APIC1": {0: 14, 1: 8, 2: 16, 3: 9, 4: 15}, "3APIC2": {0: 16, 1: 9, 2: 14, 3: 8, 4: 14}}
# un professeur ne peut pas être dans deux classes à la fois
for j in range(5):
    heures = [EDT[c][j] for c in EDT]
    if len(set(heures)) != len(heures):
        erreur(f"emploi du temps : deux classes à la même heure le jour {j}")

JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]


def en_vacances(d):
    return any(a <= d <= b for a, b in VACANCES)


def jour_de_classe(d, niveau):
    return (DEBUT <= d <= FIN[niveau] and d.weekday() < 5 and not en_vacances(d)
            and d not in FERIES and not (niveau == "3APIC" and d in EXAMENS_3))


def date_de(jj, mois):
    m = MOIS.index(mois) + 1
    return date(2026 if m >= 9 else 2027, m, int(jj))


# --- séances de chaque classe
re_seance = re.compile(r"\\seance\{(\w+)\}\{(\d+)\}\{([^}]+)\}\{([^}]*)\}\{(\d+)\}\{([^}]*)\}$")
re_pas = re.compile(r"\\pasdecours\{(\w+)\}\{(\d+)\}\{([^}]+)\}\{([^}]+)\}\{([^}]*)\}\{([^}]*)\}$")
for classe, edt in EDT.items():
    niveau = classe[:5]
    lignes = (GEN / f"semaines-{classe}.tex").read_text(encoding="utf-8").splitlines()
    vues, attendu_n, sem_courant, num_sem = set(), 1, None, {"1": 0, "2": 0}
    contenu_en_attente, chap_vus, devoirs, remplies = None, {"1": [], "2": []}, {}, 0
    revisions = []
    for ligne in lignes:
        # un \contenu doit être suivi de sa \seance : sinon le .tex le garde en mémoire et
        # l'imprime sur la séance suivante, peut-être une séance censée rester vierge
        if contenu_en_attente is not None and ligne.strip() and not ligne.startswith("\\seance{"):
            erreur(f"{classe} : contenu sans séance, suivi de « {ligne[:40]} » ({contenu_en_attente[:40]})")
            contenu_en_attente = None
        if ligne.startswith("\\contenu{"):
            contenu_en_attente = ligne
            continue
        if ligne.startswith("\\semaine{"):
            m = re.match(r"\\semaine\{(\d+)\}\{(.*?)\}\{([12])\}\{", ligne)
            n, sem = int(m.group(1)), m.group(3)
            num_sem[sem] += 1
            if n != num_sem[sem]:
                erreur(f"{classe} : semaine {n} du semestre {sem} attendue {num_sem[sem]}")
            sem_courant = sem
        elif ligne.startswith("\\seance{"):
            m = re_seance.match(ligne)
            if not m:
                erreur(f"{classe} : séance illisible « {ligne[:60]} »")
                contenu_en_attente = None
                continue
            jour, jj, mois, hr, n, note = m.groups()
            d = date_de(jj, mois)
            vues.add(d)
            if JOURS[d.weekday()] != jour:
                erreur(f"{classe} : {d} imprimé {jour}, c'est un {JOURS[d.weekday()]}")
            if not jour_de_classe(d, niveau):
                erreur(f"{classe} : séance le {d}, qui n'est pas un jour de classe")
            h = edt[d.weekday()]
            attendu_hr = "" if RAMADAN[0] <= d <= RAMADAN[1] else f"{h}h–{h + 1}h"
            if hr != attendu_hr:
                erreur(f"{classe} : {d} horaire « {hr} » au lieu de « {attendu_hr} »")
            if int(n) != attendu_n:
                erreur(f"{classe} : séance n° {n} au lieu de {attendu_n} ({d})")
            attendu_n += 1
            if (d in POSSIBLES) != bool(note):
                erreur(f"{classe} : note « {note} » inattendue le {d}")
            if (sem_courant == "1") != (d < DEBUT_S2):
                erreur(f"{classe} : {d} rangé au semestre {sem_courant}")
            # contenu écrit : chaque séance jusqu'au DS 2 du 4 décembre en a un, les suivantes restent vierges
            if d > ARRET:
                if contenu_en_attente is not None:
                    erreur(f"{classe} : séance du {d} remplie, après le {ARRET}")
            elif contenu_en_attente is None:
                erreur(f"{classe} : séance du {d} sans contenu")
            else:
                remplies += 1
                ml = re.match(r"\\contenu\{([^}]*)\}", contenu_en_attente)
                lecon = ml.group(1) if ml else ""
                n_li = contenu_en_attente.count("\\li{")
                if not lecon or n_li == 0:
                    erreur(f"{classe} : {d} contenu vide ou illisible ({contenu_en_attente[:60]})")
                if n_li > 6:
                    erreur(f"{classe} : {d} {n_li} lignes de contenu (6 au plus)")
                # début d'année : prise de contact, test, révision, correction du test
                rang = attendu_n - 2        # attendu_n est déjà passé à la séance suivante
                debut = ["Prise de contact", "Test diagnostique", "Révision et soutien",
                         "Correction du test diagnostique"]
                if rang < 4 and lecon != debut[rang]:
                    erreur(f"{classe} : séance {rang + 1} « {lecon} » au lieu de « {debut[rang]} »")
                if rang == 4 and not lecon.startswith("Chapitre 1 :"):
                    erreur(f"{classe} : le cours ne commence pas à la séance 5 ({lecon})")
                if re.search(r"<[a-zA-Z/]", contenu_en_attente) or "Activit" in contenu_en_attente:
                    erreur(f"{classe} : {d} contenu suspect ({contenu_en_attente[:60]})")
                mc = re.match(r"Chapitre (\d+) :", lecon)
                if mc:
                    chap_vus[sem_courant].append((int(mc.group(1)), d))
                mdv = re.match(r"(Correction du devoir à la maison|Devoir surveillé|Correction du devoir surveillé) n° (\d)", lecon)
                if mdv:
                    devoirs.setdefault((sem_courant, mdv.group(2), mdv.group(1)), []).append((d, num_sem[sem_courant]))
                if lecon.startswith("Révision : préparation du devoir surveillé"):
                    revisions.append((d, lecon, contenu_en_attente))
            contenu_en_attente = None
        elif ligne.startswith("\\pasdecours{"):
            m = re_pas.match(ligne)
            if not m:
                erreur(f"{classe} : jour sans cours illisible « {ligne[:60]} »")
                continue
            jour, jj, mois, genre, lab, ar = m.groups()
            d = date_de(jj, mois)
            vues.add(d)
            if JOURS[d.weekday()] != jour:
                erreur(f"{classe} : {d} imprimé {jour}, c'est un {JOURS[d.weekday()]}")
            if jour_de_classe(d, niveau):
                erreur(f"{classe} : {d} marqué « {genre} » alors que c'est un jour de classe")
            ok = {"Jour férié": d in FERIES, "Vacances": en_vacances(d),
                  "Examen": niveau == "3APIC" and d in EXAMENS_3,
                  "Pas de cours": d < DEBUT or d > FIN[niveau]}[genre]
            if not ok:
                erreur(f"{classe} : {d} marqué « {genre} » à tort")
    if contenu_en_attente is not None:
        erreur(f"{classe} : contenu sans séance en fin de fichier ({contenu_en_attente[:40]})")
    # devoirs écrits : DM 1 corrigé, DS 1 le 8 octobre (semaine 5 ou 6) puis sa correction ;
    # DM 2 corrigé les 1er et 2 décembre, révision le 3, DS 2 le vendredi 4 ; rien d'autre
    # (la correction du DS 2, après les vacances, vient après l'arrêt)
    for cle in sorted(set(devoirs) ^ DEVOIRS_ECRITS):
        erreur(f"{classe} : {cle[2]} n° {cle[1]} (S{cle[0]}) {'en trop' if cle in devoirs else 'manquant'}")
    if DEVOIRS_ECRITS <= set(devoirs):
        dm1, ds1, corr1, dm2, ds2 = (devoirs[c] for c in (
            ("1", "1", "Correction du devoir à la maison"), ("1", "1", "Devoir surveillé"),
            ("1", "1", "Correction du devoir surveillé"), ("1", "2", "Correction du devoir à la maison"),
            ("1", "2", "Devoir surveillé")))
        if [d for d, _ in ds1] != [DS1] or not 5 <= ds1[0][1] <= 6:
            erreur(f"{classe} : DS 1 le {[str(d) for d, _ in ds1]}, attendu le {DS1} en semaine 5 ou 6")
        if not max(d for d, _ in dm1) < DS1 < min(d for d, _ in corr1):
            erreur(f"{classe} : l'ordre DM 1 corrigé, DS 1, DS 1 corrigé n'est pas respecté")
        if [d for d, _ in dm2] != DM2_CORR:
            erreur(f"{classe} : DM 2 corrigé le {[str(d) for d, _ in dm2]} au lieu des 1er et 2 décembre")
        if [d for d, _ in ds2] != [DS2]:
            erreur(f"{classe} : DS 2 le {[str(d) for d, _ in ds2]} au lieu du vendredi 4 décembre")
    # révision seulement entre la correction du DM 2 et le DS 2, sur les chapitres 4 à 6
    if [d for d, _, _ in revisions] != REVISION_DS2:
        erreur(f"{classe} : révisions le {[str(d) for d, _, _ in revisions]} au lieu du {REVISION_DS2}")
    for d, lecon, brut in revisions:
        if lecon != "Révision : préparation du devoir surveillé n° 2" or not all(
                f"Ch. {n} :" in brut for n in CHAPITRES_APRES_DS1):
            erreur(f"{classe} : révision du {d} « {lecon} » sans les chapitres 4 à 6")
    if any(DM2_CORR[-1] < d < DS2 for _, d in chap_vus["1"]):
        erreur(f"{classe} : cours écrit entre la correction du DM 2 et le DS 2 (révision attendue)")
    # chapitres : 1 à 6 dans l'ordre des numéros, chacun d'un seul tenant ; 1 à 3 avant le DS 1, 4 à 6 après
    vus = [c for c, _ in chap_vus["1"]]
    blocs = [c for k, c in enumerate(vus) if k == 0 or c != vus[k - 1]]
    if blocs != [1, 2, 3, 4, 5, 6]:
        erreur(f"{classe} : S1 chapitres {blocs} au lieu de 1 à 6, dans l'ordre et d'un seul tenant")
    avant = {c for c, d in chap_vus["1"] if d < DS1}
    apres = {c for c, d in chap_vus["1"] if d > DS1}
    if avant != CHAPITRES_AVANT_DS1 or apres != CHAPITRES_APRES_DS1:
        erreur(f"{classe} : chapitres {sorted(avant)} avant le DS 1 et {sorted(apres)} après")
    if chap_vus["2"]:
        erreur(f"{classe} : chapitres écrits au semestre 2 : {sorted({c for c, _ in chap_vus['2']})}")
    # chaque jour de classe du créneau doit avoir sa séance, une seule fois
    d = DEBUT
    while d <= FIN[niveau]:
        if jour_de_classe(d, niveau) and d not in vues:
            erreur(f"{classe} : séance manquante le {d}")
        d += timedelta(days=1)
    print(f"{classe} : {attendu_n - 1} séances vérifiées, {remplies} remplies jusqu'au {ARRET}")

# --- calendrier mensuel : colonne = jour de la semaine, styles des vacances et fêtes
re_cj = re.compile(r"\\cj\{(\d)\}\{(\d)\}\{(\d+)\}\{(\w)\}\{([01])\}")
mois_courant = None
for ligne in (GEN / "calendrier.tex").read_text(encoding="utf-8").splitlines():
    m = re.match(r"\\minimois\{(\w+) (\d{4})\}", ligne)
    if m:
        mois_courant = (int(m.group(2)), [x.capitalize() for x in MOIS].index(m.group(1)) + 1)
        continue
    m = re_cj.match(ligne)
    if m:
        col, _, jj, st, ram = m.groups()
        d = date(mois_courant[0], mois_courant[1], int(jj))
        if int(col) != d.weekday():
            erreur(f"calendrier : {d} en colonne {col}")
        if d in FERIES and st not in "fp":
            erreur(f"calendrier : {d} férié non marqué ({st})")
        if en_vacances(d) and d not in FERIES and st != "v":
            erreur(f"calendrier : {d} de vacances non marqué ({st})")
        if (RAMADAN[0] <= d <= RAMADAN[1]) != (ram == "1"):
            erreur(f"calendrier : ramadan mal marqué le {d}")

# --- page des dates clés : jour de la semaine écrit en toutes lettres
for ligne in (GEN / "evenements.tex").read_text(encoding="utf-8").splitlines():
    m = re.search(r"\{(Lundi|Mardi|Mercredi|Jeudi|Vendredi|Samedi|Dimanche) (\d+)(?:\\textsuperscript\{er\})? (\w+) (\d{4})\}", ligne)
    if m:
        d = date(int(m.group(4)), MOIS.index(m.group(3)) + 1, int(m.group(2)))
        if JOURS[d.weekday()] != m.group(1).lower():
            erreur(f"dates clés : {d} écrit {m.group(1)}")

# --- aucun tiret cadratin dans ce qui est imprimé
for f in list(GEN.glob("*.tex")) + [Path(__file__).resolve().parent / "cahier-de-textes-2026-2027.tex"]:
    if "—" in f.read_text(encoding="utf-8"):
        erreur(f"tiret cadratin dans {f.name}")

if ERREURS:
    print(f"\n{len(ERREURS)} ERREUR(S) :")
    for e in ERREURS:
        print("  -", e)
    sys.exit(1)
print("\nAucune erreur : dates, jours, horaires, numéros, fêtes, devoirs et chapitres concordent ;"
      f" contenu écrit jusqu'au {ARRET} seulement.")
