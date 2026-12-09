"""Données datées du cahier de textes 2026/2027 (Mathématiques, Zouhir Mahjoubi).

Usage : python generer.py
Écrit dans gen/ les fichiers lus par cahier-de-textes-2026-2027.tex :
  gen/semaines-<classe>.tex  une page par semaine de cours, séances datées
  gen/calendrier.tex         les mois de septembre à juillet, vacances et jours fériés
  gen/evenements.tex         la liste datée des vacances, jours fériés et examens
  gen/edt.tex                la grille de l'emploi du temps
  gen/stats.tex              nombre de séances et de semaines par classe
  gen/progression-<niveau>.tex  lignes du tableau de progression annuelle
"""
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import contenu  # noqa: E402  (contenu des séances, même dossier)

ICI = Path(__file__).resolve().parent
GEN = ICI / "gen"

# ------------------------------------------------------------------ emploi du temps
# Lu sur le tableau « التنظيم التربوي 2026-2027 » de l'établissement.
# jour : 0 = lundi ... 4 = vendredi ; heure : début de la séance d'une heure.
CLASSES = [
    ("1APIC1", "1APIC", "cA", [(0, 15), (1, 11), (2, 15), (3, 10), (4, 17)]),
    ("1APIC2", "1APIC", "cB", [(0, 17), (1, 10), (2, 17), (3, 11), (4, 16)]),
    ("3APIC1", "3APIC", "cC", [(0, 14), (1, 8), (2, 16), (3, 9), (4, 15)]),
    ("3APIC2", "3APIC", "cD", [(0, 16), (1, 9), (2, 14), (3, 8), (4, 14)]),
]
# créneaux de la journée (matin 8h-12h, après-midi 14h-18h)
CRENEAUX = [8, 9, 10, 11, 14, 15, 16, 17]


def horaire(h):
    return f"{h}h–{h + 1}h"


# ------------------------------------------------------------------ calendrier
# Source : مقرر وزير التربية الوطنية والتعليم الأولي والرياضة رقم 047.26 بتاريخ 03 يوليوز 2026
# بشأن تنظيم السنة الدراسية 2026/2027 (annexe 1 : vacances et fêtes ; annexe 2 : collège).
# Dates lunaires : calcul astronomique (nouvelle lune + visibilité du croissant), à confirmer.
DEBUT_COURS = date(2026, 9, 7)          # art. 6 : début effectif des cours
DEBUT_LECONS = date(2026, 9, 10)        # début réel des leçons de ce professeur (jeudi)
# Le cahier est rempli jusqu'ici seulement (le professeur, 6 décembre 2026 : DS 2 passé le vendredi
# 4 décembre, révision le jeudi 3) ; après, les séances restent vierges, à écrire à la main.
ARRET = date(2026, 12, 4)
# sujets réellement donnés, envoyés par le professeur les 2 et 6 décembre 2026 (copiés dans sujets/) ;
# dm2-1APIC : la feuille « 2 en 1 » coupée en ses deux pages A5
SUJETS = {  # (niveau, semestre, n° du devoir) : {"ds" | "dm" : fichier}
    ("1APIC", "1", 1): {"ds": "sujets/ds1-1APIC.pdf", "dm": "sujets/dm1-1APIC.pdf"},
    ("3APIC", "1", 1): {"ds": "sujets/ds1-3APIC.pdf", "dm": "sujets/dm1-3APIC.pdf"},
    ("1APIC", "1", 2): {"ds": "sujets/ds2-1APIC.pdf", "dm": "sujets/dm2-1APIC.pdf"},
    ("3APIC", "1", 2): {"ds": "sujets/ds2-3APIC.pdf", "dm": "sujets/dm2-3APIC.pdf"},
}
TESTS = {"3APIC": "sujets/test-diagnostique-3APIC.pdf"}  # test diagnostique de début d'année
FIN_COURS = {"1APIC": date(2027, 6, 26),  # art. 8 : fin des cours au collège
             "3APIC": date(2027, 6, 19)}  # derniers contrôles 14-19 juin, examen régional 23-24 juin
DEBUT_S2 = date(2027, 2, 1)             # reprise après la mi-année (24-31 janvier)
VACANCES = [  # du dimanche au dimanche, premier et dernier jour inclus (annexe 1)
    (date(2026, 10, 18), date(2026, 10, 25), "Vacances, 1re période", "الفترة البينية الأولى"),
    (date(2026, 12, 6), date(2026, 12, 13), "Vacances, 2e période", "الفترة البينية الثانية"),
    (date(2027, 1, 24), date(2027, 1, 31), "Vacances de mi-année", "عطلة منتصف السنة الدراسية"),
    (date(2027, 3, 21), date(2027, 3, 28), "Vacances, 3e période", "الفترة البينية الثالثة"),
    (date(2027, 5, 9), date(2027, 5, 16), "Vacances, 4e période", "الفترة البينية الرابعة"),
]
FERIES = [  # (date, libellé, libellé arabe, date lunaire prévue ?)
    (date(2026, 10, 31), "Fête de l'Unité", "عيد الوحدة", False),
    (date(2026, 11, 6), "Marche verte", "ذكرى المسيرة الخضراء", False),
    (date(2026, 11, 18), "Fête de l'Indépendance", "عيد الاستقلال", False),
    (date(2027, 1, 1), "Nouvel an", "فاتح السنة الميلادية", False),
    (date(2027, 1, 11), "Manifeste de l'Indépendance", "ذكرى تقديم وثيقة الاستقلال", False),
    (date(2027, 1, 14), "Nouvel an amazigh", "فاتح السنة الأمازيغية", False),
    # Aïd al-Fitr : du 29 ramadan au 2 chawwal 1448 (3 ou 4 jours) ; aïd prévu le mercredi 10 mars
    (date(2027, 3, 9), "Aïd al-Fitr", "عيد الفطر", True),
    (date(2027, 3, 10), "Aïd al-Fitr", "عيد الفطر", True),
    (date(2027, 3, 11), "Aïd al-Fitr", "عيد الفطر", True),
    (date(2027, 5, 1), "Fête du Travail", "عيد الشغل", False),
    # Aïd al-Adha : du 9 au 11 dhou al-hijja 1448 ; aïd prévu le lundi 17 mai
    (date(2027, 5, 16), "Aïd al-Adha", "عيد الأضحى", True),
    (date(2027, 5, 17), "Aïd al-Adha", "عيد الأضحى", True),
    (date(2027, 5, 18), "Aïd al-Adha", "عيد الأضحى", True),
    (date(2027, 6, 6), "1er Moharram", "فاتح محرم", True),
]
# jours de classe qui peuvent devenir fériés selon l'observation du croissant
FERIE_POSSIBLE = {
    date(2027, 3, 8): "Aïd possible",       # si le ramadan commence le lundi 8 février
    date(2027, 6, 7): "Férié possible",     # si le 1er moharram tombe le lundi 7 juin
}
EXAMENS = [  # (premier jour, dernier jour, libellé, libellé arabe, niveau)
    (date(2027, 1, 18), date(2027, 1, 19), "Examen local", "الامتحان الموحد المحلي", "3APIC"),
    (date(2027, 6, 23), date(2027, 6, 24), "Examen régional", "الامتحان الموحد الجهوي", "3APIC"),
]
RAMADAN = (date(2027, 2, 8), date(2027, 3, 9))  # dates prévues : horaire aménagé, à écrire
ETIQUETTES = [  # semaines signalées dans l'en-tête : (début, fin, texte, niveau ou None)
    (date(2027, 1, 4), date(2027, 1, 9), "Derniers contrôles du semestre 1", None),
    (date(2027, 6, 14), date(2027, 6, 19), "Derniers contrôles du semestre 2", None),
    (date(2027, 6, 21), date(2027, 6, 26), "Activités parallèles et soutien", "1APIC"),
]
DATES_CLES = [  # (début, fin, libellé, libellé arabe, style) pour la page « Dates clés »
    (date(2026, 9, 2), None, "Rentrée des enseignants, PV de rentrée", "التحاق الأطر التربوية وتوقيع محاضر الدخول", "o"),
    (date(2026, 9, 3), None, "Accueil des élèves de 1re année", "التحاق تلاميذ السنة الأولى", "o"),
    (date(2026, 9, 5), None, "Accueil des élèves de 3e année", "التحاق تلاميذ السنة الثالثة", "o"),
    (date(2026, 9, 7), None, "Début effectif des cours", "الانطلاق الفعلي للدراسة", "r"),
    (date(2026, 10, 18), date(2026, 10, 25), "Vacances, 1re période", "الفترة البينية الأولى", "v"),
    (date(2026, 10, 31), None, "Fête de l'Unité", "عيد الوحدة", "f"),
    (date(2026, 11, 6), None, "Anniversaire de la Marche verte", "ذكرى المسيرة الخضراء", "f"),
    (date(2026, 11, 18), None, "Fête de l'Indépendance", "عيد الاستقلال", "f"),
    (date(2026, 12, 6), date(2026, 12, 13), "Vacances, 2e période", "الفترة البينية الثانية", "v"),
    (date(2027, 1, 1), None, "Nouvel an", "فاتح السنة الميلادية", "f"),
    (date(2027, 1, 4), date(2027, 1, 9), "Derniers contrôles continus du semestre 1", "إجراء آخر فروض المراقبة المستمرة", "d"),
    (date(2027, 1, 11), None, "Manifeste de l'Indépendance", "ذكرى تقديم وثيقة الاستقلال", "f"),
    (date(2027, 1, 14), None, "Nouvel an amazigh", "فاتح السنة الأمازيغية", "f"),
    (date(2027, 1, 16), None, "Fin de saisie des notes sur Massar", "انتهاء مسك النقط", "d"),
    (date(2027, 1, 18), date(2027, 1, 19), "Examen local 3APIC", "الامتحان الموحد المحلي", "e"),
    (date(2027, 1, 21), date(2027, 1, 22), "Conseils de classe", "مجالس الأقسام", "d"),
    (date(2027, 1, 23), None, "Remise des bulletins", "توزيع بيانات النقط", "d"),
    (date(2027, 1, 24), date(2027, 1, 31), "Vacances de mi-année", "عطلة منتصف السنة الدراسية", "v"),
    (date(2027, 2, 1), None, "Reprise des cours, semestre 2", "استئناف الدراسة، الأسدوس الثاني", "r"),
    (date(2027, 2, 8), date(2027, 3, 9), "Ramadan (dates prévues)", "شهر رمضان", "m"),
    (date(2027, 3, 9), date(2027, 3, 11), "Aïd al-Fitr (prévu ; lundi 8 possible)", "عيد الفطر", "p"),
    (date(2027, 3, 21), date(2027, 3, 28), "Vacances, 3e période", "الفترة البينية الثالثة", "v"),
    (date(2027, 5, 1), None, "Fête du Travail", "عيد الشغل", "f"),
    (date(2027, 5, 9), date(2027, 5, 16), "Vacances, 4e période", "الفترة البينية الرابعة", "v"),
    (date(2027, 5, 16), date(2027, 5, 18), "Aïd al-Adha (prévu)", "عيد الأضحى", "p"),
    (date(2027, 6, 6), None, "1er Moharram (prévu ; lundi 7 possible)", "فاتح محرم", "p"),
    (date(2027, 6, 14), date(2027, 6, 19), "Derniers contrôles continus du semestre 2", "إجراء آخر فروض المراقبة المستمرة", "d"),
    (date(2027, 6, 22), None, "Fin de saisie des notes sur Massar", "انتهاء مسك النقط", "d"),
    (date(2027, 6, 23), date(2027, 6, 24), "Examen régional 3APIC", "الامتحان الموحد الجهوي", "e"),
    (date(2027, 6, 26), None, "Fin des cours", "انتهاء الدراسة", "o"),
    (date(2027, 7, 1), date(2027, 7, 2), "Conseils de classe et d'orientation", "مجالس الأقسام والتوجيه", "d"),
    (date(2027, 7, 10), None, "PV de sortie des enseignants", "توقيع محاضر الخروج", "o"),
]

# progression : voir plans/plan-<niveau>.json (titres, heures, plan des chapitres)

# ------------------------------------------------------------------ outils
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]
MOIS_ABR = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.",
            "août", "sept.", "oct.", "nov.", "déc."]


def num_jour(d):
    return "1\\textsuperscript{er}" if d.day == 1 else str(d.day)


def date_fr(d, jour=True, annee=True):
    s = f"{num_jour(d)} {MOIS[d.month - 1]}"
    if jour:
        s = f"{JOURS[d.weekday()]} {s}"
    if annee:
        s += f" {d.year}"
    return s


def plage(lundi, vendredi):
    if lundi.year != vendredi.year:
        return f"du {date_fr(lundi)} au {date_fr(vendredi)}"
    if lundi.month != vendredi.month:
        return f"du {date_fr(lundi, annee=False)} au {date_fr(vendredi)}"
    return f"du lundi {num_jour(lundi)} au {date_fr(vendredi)}"


def tex(s):
    return s.replace("'", "'")


FERIE_PAR_DATE = {f[0]: f for f in FERIES}


def statut(d, niveau):
    """('cours'|'examen'|'ferie'|'vacances'|'avant'|'apres', libellé, libellé arabe)."""
    for a, b, lab, ar, niv in EXAMENS:
        if niv == niveau and a <= d <= b:
            return ("examen", f"{lab} {niveau}", ar)
    if d < DEBUT_COURS:
        return ("avant", "Avant le début des cours", "")
    if d < DEBUT_LECONS:
        return ("avant", "Leçons à partir du jeudi 10 septembre", "")
    if d > FIN_COURS[niveau]:
        return ("apres", "Fin des cours", "")
    for a, b, lab, ar in VACANCES:
        if a <= d <= b:
            return ("vacances", lab, ar)
    if d in FERIE_PAR_DATE:
        _, lab, ar, prevu = FERIE_PAR_DATE[d]
        return ("ferie", lab + (" (date prévue)" if prevu else ""), ar)
    return ("cours", "", "")


def en_ramadan(d):
    return RAMADAN[0] <= d <= RAMADAN[1]


def etiquette(lundi, niveau, ramadan):
    vendredi = lundi + timedelta(days=4)
    tags = [t for a, b, t, niv in ETIQUETTES
            if (niv is None or niv == niveau) and a <= vendredi and b >= lundi]
    if ramadan:
        tags.append("Ramadan · horaire aménagé")
    return " · ".join(tags)


# ------------------------------------------------------------------ semaines
GENRES = {"ferie": "Jour férié", "vacances": "Vacances", "examen": "Examen",
          "avant": "Pas de cours", "apres": "Pas de cours"}


def ligne_contenu(e):
    """\\contenu{leçon}{lignes}{travail}{pour le}{cases} : ce que le professeur écrit."""
    lig = "".join(f"\\li{{{n}}}{{{ico}}}{{{contenu.tex(t)}}}{{"
                  + "".join(f"\\et{{{ty}}}{{{contenu.tex(lb)}}}" for ty, lb in ets) + f"}}{{{g}}}"
                  for n, ico, t, ets, g in e.get("lignes", []))
    return (f"\\contenu{{{contenu.tex(e['lecon'])}}}{{{lig}}}{{{contenu.tex(e.get('travail', ''))}}}"
            f"{{{e.get('pourle', '')}}}{{{e['cases']}}}")


def semaines(nom, niveau, creneaux, entrees=None):
    """Une page par semaine de cours ; semaines numérotées dans chaque semestre (note 192)."""
    entrees = entrees or {}
    total_sem = {"1": 0, "2": 0}
    for s_, n_, l_ in semaines_scolaires(niveau):
        total_sem[s_] = max(total_sem[s_], n_)
    lignes = []
    lundi = DEBUT_COURS - timedelta(days=DEBUT_COURS.weekday())
    n_sem = 0
    n_par_sem = {"1": 0, "2": 0}
    n_seance = 0
    fin = FIN_COURS[niveau]
    while lundi <= fin:
        blocs = []
        for jour, h in sorted(creneaux):
            d = lundi + timedelta(days=jour)
            blocs.append((d, h, statut(d, niveau)))
        if any(st[0] == "cours" for _, _, st in blocs):
            n_sem += 1
            premier = n_seance + 1
            corps = []
            ramadan = False
            for d, h, (etat, lab, ar) in blocs:
                if etat == "cours":
                    n_seance += 1
                    hr = "" if en_ramadan(d) else horaire(h)
                    ramadan = ramadan or en_ramadan(d)
                    note = FERIE_POSSIBLE.get(d, "")
                    if d in entrees and d <= ARRET:      # après ARRET : séance vierge
                        corps.append(ligne_contenu(entrees[d]))
                    corps.append(f"\\seance{{{JOURS[d.weekday()]}}}{{{d.day}}}"
                                 f"{{{MOIS[d.month - 1]}}}{{{hr}}}{{{n_seance}}}{{{note}}}")
                else:
                    corps.append(f"\\pasdecours{{{JOURS[d.weekday()]}}}{{{d.day}}}"
                                 f"{{{MOIS[d.month - 1]}}}{{{GENRES[etat]}}}{{{tex(lab)}}}{{{ar}}}")
            dernier = n_seance
            seances = (f"Séance {premier}" if premier == dernier
                       else f"Séances {premier} et {dernier}" if dernier == premier + 1
                       else f"Séances {premier} à {dernier}")
            vendredi = lundi + timedelta(days=4)
            sem = "1" if lundi < DEBUT_S2 else "2"
            n_par_sem[sem] += 1
            signet = f"S{sem} · semaine {n_par_sem[sem]} · {lundi.day} {MOIS_ABR[lundi.month - 1]}"
            lignes.append(f"\\semaine{{{n_par_sem[sem]}}}{{{plage(lundi, vendredi)}}}{{{sem}}}"
                          f"{{{seances}}}{{{etiquette(lundi, niveau, ramadan)}}}{{{signet}}}{{{total_sem[sem]}}}")
            lignes.extend(corps)
            lignes.append("\\finsemaine")
        lundi += timedelta(days=7)
    return lignes, n_sem, n_seance


# ------------------------------------------------------------------ calendrier mensuel
def style_jour(d):
    for a, b, lab, ar, niv in EXAMENS:
        if a <= d <= b:
            return "e"
    if d in FERIE_PAR_DATE:
        return "p" if FERIE_PAR_DATE[d][3] else "f"
    for a, b, lab, ar in VACANCES:
        if a <= d <= b:
            return "v"
    if d == DEBUT_COURS:
        return "r"
    if d.weekday() >= 5:
        return "w"
    if d < DEBUT_COURS or d > max(FIN_COURS.values()):
        return "o"
    return "c"


def calendrier():
    out = []
    for k in range(10):  # septembre à juin
        a = DEBUT_COURS.year + (8 + k) // 12
        m = (8 + k) % 12 + 1
        premier = date(a, m, 1)
        suivant = date(a + (m == 12), m % 12 + 1, 1)
        out.append(f"\\minimois{{{MOIS[m - 1].capitalize()} {a}}}{{%")
        ligne = 0
        d = premier
        while d < suivant:
            ram = 1 if en_ramadan(d) else 0
            out.append(f"\\cj{{{d.weekday()}}}{{{ligne}}}{{{d.day}}}{{{style_jour(d)}}}{{{ram}}}%")
            if d.weekday() == 6:
                ligne += 1
            d += timedelta(days=1)
        out.append("}")
    return out


def quand(a, b):
    if b is None or a == b:
        return f"{JOURS[a.weekday()].capitalize()} {date_fr(a, jour=False)}"
    if a.month == b.month and a.year == b.year:
        return f"Du {num_jour(a)} au {date_fr(b, jour=False)}"
    return f"Du {date_fr(a, jour=False, annee=a.year != b.year)} au {date_fr(b, jour=False)}"


def evenements():
    return [f"\\evenement{{{st}}}{{{quand(a, b)}}}{{{tex(lab)}}}{{{ar}}}"
            for a, b, lab, ar, st in DATES_CLES]


def semaines_scolaires(niveau="1APIC"):
    """[(semestre, numéro, lundi)] des semaines qui comptent au moins un jour de cours."""
    res, n = [], {"1": 0, "2": 0}
    lundi = DEBUT_COURS - timedelta(days=DEBUT_COURS.weekday())
    while lundi <= FIN_COURS[niveau]:
        if any(statut(lundi + timedelta(days=k), niveau)[0] == "cours" for k in range(5)):
            s = "1" if lundi < DEBUT_S2 else "2"
            n[s] += 1
            res.append((s, n[s], lundi))
        lundi += timedelta(days=7)
    return res


def plage_courte(a, b):
    if a.month == b.month:
        return f"du {num_jour(a)} au {num_jour(b)} {MOIS[b.month - 1]}"
    return f"du {num_jour(a)} {MOIS[a.month - 1]} au {num_jour(b)} {MOIS[b.month - 1]}"


def reperes():
    """Devoirs surveillés : semaines 5 et 10 (note 192), derniers contrôles (décision 047.26)."""
    sem = semaines_scolaires()
    def semaine(s, n):
        lundi = next(l for ss, nn, l in sem if ss == s and nn == n)
        return f"Semaine {n} · {plage_courte(lundi, lundi + timedelta(days=4))}"
    out = []
    for s, (a, b), massar in (("1", (date(2027, 1, 4), date(2027, 1, 9)), "16 janvier"),
                              ("2", (date(2027, 6, 14), date(2027, 6, 19)), "22 juin")):
        out.append(f"\\repere{{{s}}}{{1}}{{{semaine(s, 5)}}}{{{semaine(s, 6)}}}{{1 h}}")
        out.append(f"\\repere{{{s}}}{{2}}{{{semaine(s, 10)}}}{{{semaine(s, 11)}}}{{1 h}}")
        out.append(f"\\repere{{{s}}}{{3}}{{Derniers contrôles · {plage_courte(a, b)}}}"
                   f"{{Avant le {massar}}}{{1 h ; 2 h en 3APIC}}")
    return out


def edt():
    out = []
    for nom, niveau, coul, creneaux in CLASSES:
        for jour, h in creneaux:
            out.append(f"\\edtcase{{{jour}}}{{{CRENEAUX.index(h)}}}{{{nom}}}{{{coul}}}")
    return out


FENETRES = {"1": (date(2027, 1, 4), date(2027, 1, 9)), "2": (date(2027, 6, 14), date(2027, 6, 19))}


def dates_seances(niveau, creneaux):
    """Jours de classe d'une classe (une séance par jour, du lundi au vendredi)."""
    jours = {j for j, h in creneaux}
    out, d = [], DEBUT_COURS
    while d <= FIN_COURS[niveau]:
        if d.weekday() in jours and statut(d, niveau)[0] == "cours":
            out.append(d)
        d += timedelta(days=1)
    return out


def jj_mm(d):
    return f"{d.day:02d}/{d.month:02d}"


def fait(d):
    """Date écrite seulement si elle n'est pas après ARRET (sinon : case vierge)."""
    return jj_mm(d) if d is not None and d <= ARRET else ""


def nb_pages(fichier):
    """Nombre de pages d'un sujet joint (le fichier doit exister : sinon, erreur)."""
    import fitz  # PyMuPDF
    chemin = ICI / fichier
    if not chemin.is_file():
        raise FileNotFoundError(f"sujet joint introuvable : {chemin}")
    with fitz.open(chemin) as d:
        return d.page_count


def riemann():
    """Couverture : fonction Z de Hardy le long de la droite critique Re(s) = 1/2 (mpmath).
    Z(t) est réelle et s'annule aux zéros non triviaux de zêta : la courbe coupe la droite
    critique exactement en ces points. Coordonnées en mm de la page (x à droite, y vers le bas)."""
    import mpmath
    pts = []
    for k in range(0, 511):
        t = k / 10
        z = float(mpmath.siegelz(t))
        pts.append(f"({152 + 4.2 * max(-4.5, min(4.5, z)):.2f},{-200 + 2.6 * t:.2f})")
    zeros = [float(mpmath.zetazero(n).imag) for n in range(1, 11)]
    lignes = ["\\draw[cB,line width=0.85pt,line join=round] plot coordinates {" + " ".join(pts) + "};"]
    for g in zeros:
        y = -200 + 2.6 * g
        lignes.append(f"\\fill[cC] (152,{y:.2f}) circle (1.15); \\fill[white] (152,{y:.2f}) circle (0.45);")
        lignes.append(f"\\node[anchor=west,inner sep=0,font=\\FBook\\fontsize{{5.6}}{{6}}\\selectfont,text=gris] "
                      f"at (175,{y:.2f}) {{{f'{g:.2f}'.replace('.', ',')}}};")
    return lignes


def plans_par_niveau():
    """Contenu de toutes les séances, une fois par niveau (les deux classes d'un niveau ont
    les mêmes jours de classe : une séance par jour)."""
    res = {}
    for niveau in ("1APIC", "3APIC"):
        nom, _, _, creneaux = next(c for c in CLASSES if c[1] == niveau)
        num = {lundi: (s, n) for s, n, lundi in semaines_scolaires(niveau)}
        semaine_de = lambda d, num=num: num[d - timedelta(days=d.weekday())]
        examens = {}
        if niveau == "3APIC":
            ex = {lab: (a, b) for a, b, lab, ar, niv in EXAMENS if niv == niveau}
            examens = {"local": ex["Examen local"], "regional": ex["Examen régional"]}
        seances = dates_seances(niveau, creneaux)
        chapitres = contenu.charger_plan(niveau)
        res[niveau] = contenu.planifier(niveau, seances, semaine_de, FENETRES, chapitres, examens) + (seances,)
    return res


def main():
    GEN.mkdir(exist_ok=True)
    plans = plans_par_niveau()
    stats = []
    for nom, niveau, coul, creneaux in CLASSES:
        entrees, devoirs, dates_chap, seances = plans[niveau]
        lignes, n_sem, n_seances = semaines(nom, niveau, creneaux, entrees)
        (GEN / f"semaines-{nom}.tex").write_text("\n".join(lignes) + "\n", encoding="utf-8")
        stats.append(f"\\expandafter\\def\\csname nbseances-{nom}\\endcsname{{{n_seances}}}")
        stats.append(f"\\expandafter\\def\\csname nbsemaines-{nom}\\endcsname{{{n_sem}}}")
        detail = " · ".join(f"{JOURS[j].capitalize()} {horaire(h)}" for j, h in creneaux)
        stats.append(f"\\expandafter\\def\\csname creneaux-{nom}\\endcsname{{{detail}}}")
        liste = "".join(f"\\creneau{{{k}}}{{{JOURS[j].capitalize()}}}{{{horaire(h)}}}"
                        for k, (j, h) in enumerate(sorted(creneaux)))
        stats.append(f"\\expandafter\\def\\csname creneauxliste-{nom}\\endcsname{{{liste}}}")
        # devoirs : suivi et pages des devoirs surveillés ; rien d'écrit après ARRET
        # (DM 2 donné le 26/11, corrigé les 1er et 2 décembre, DS 2 du 4 décembre : écrits ;
        # correction du DS 2, après les vacances : vierge)
        dv_lignes = []
        for dv in devoirs:
            cle = f"{nom}-{dv['semestre']}-{dv['k']}"
            nums = ", ".join(str(c["numero"]) for c in dv["chapitres"])
            court = contenu.tex("Ch. " + nums if nums else "")
            long = " ; ".join(f"Ch. {c['numero']} {c.get('court') or c['titre']}" for c in dv["chapitres"])
            if len(long) > 58:
                long = ("Chapitres " if "," in nums else "Chapitre ") + nums
            long = contenu.tex(long)
            ds_fait, dm_donne = dv["ds"] <= ARRET, dv["dm_donne"] <= ARRET
            dv_lignes.append(
                f"\\devoir{{{cle}}}{{{fait(dv['dm_donne'])}}}{{{fait(dv['dm_corr'])}}}{{{fait(dv['ds'])}}}"
                f"{{{fait(dv['corr'])}}}{{{dv['duree']}}}{{{court if ds_fait else ''}}}"
                f"{{{long if ds_fait else ''}}}{{{date_fr(dv['ds']) if ds_fait else ''}}}")
            dv_lignes.append(f"\\devoirdm{{{cle}}}{{{court if dm_donne else ''}}}{{{long if dm_donne else ''}}}")
            for genre, fichier in SUJETS.get((niveau, dv["semestre"], dv["k"]), {}).items():
                dv_lignes.append(f"\\sujetjoint{{{cle}}}{{{genre}}}{{{fichier}}}{{{nb_pages(fichier)}}}")
        if niveau in TESTS:
            dv_lignes.append(f"\\testjoint{{{nom}}}{{{TESTS[niveau]}}}{{{nb_pages(TESTS[niveau])}}}")
        (GEN / f"devoirs-{nom}.tex").write_text("\n".join(dv_lignes) + "\n", encoding="utf-8")
        remplies = sum(1 for d in entrees if d <= ARRET)
        print(f"{nom}: {n_sem} semaines, {n_seances} séances, {remplies} remplies (jusqu'au {ARRET})")
    (GEN / "stats.tex").write_text("\n".join(stats) + "\n", encoding="utf-8")
    (GEN / "calendrier.tex").write_text("\n".join(calendrier()) + "\n", encoding="utf-8")
    (GEN / "evenements.tex").write_text("\n".join(evenements()) + "\n", encoding="utf-8")
    (GEN / "edt.tex").write_text("\n".join(edt()) + "\n", encoding="utf-8")
    (GEN / "reperes.tex").write_text("\n".join(reperes()) + "\n", encoding="utf-8")
    (GEN / "riemann.tex").write_text("\n".join(riemann()) + "\n", encoding="utf-8")
    # progression : chapitres et heures indicatives du programme ; début et fin réels des chapitres
    # faits (jusqu'à ARRET), cases vierges pour les suivants
    for niveau in ("1APIC", "3APIC"):
        entrees, devoirs, dates_chap, seances = plans[niveau]
        rows = []
        for s in ("1", "2"):
            ds = [dc for dc in dates_chap if str(dc["chapitre"]["semestre"]) == s]
            du_sem = [d for d in seances if (d < DEBUT_S2) == (s == "1")]
            n_fait = sum(1 for d in du_sem if d <= ARRET)
            texte = f"{len(du_sem)} séances au calendrier"
            if n_fait:
                texte += f" · {n_fait} faites au {date_fr(ARRET, jour=False, annee=False)}"
            rows.append(f"\\semestre{{{s}}}{{{texte}}}")
            for dc in ds:
                c = dc["chapitre"]
                rows.append(f"\\chapitre{{{c['numero']}}}{{{contenu.tex(c['titre'])}}}{{{c['domaine']}}}"
                            f"{{{c['heures']}}}{{{fait(dc['debut'])}}}{{{fait(dc['fin'])}}}")
        (GEN / f"progression-{niveau}.tex").write_text("\n".join(rows) + "\n", encoding="utf-8")
        print(f"progression {niveau}: " + ", ".join(f"{dc['chapitre']['numero']}:{dc['seances']}" for dc in dates_chap))


if __name__ == "__main__":
    main()
