"""Contrôle des PDF du cahier de textes, après .\\compiler.ps1.

1. Cadres : dans chaque bloc de séance, l'écriture du professeur (stylo noir, rouge ou vert) ne
   descend pas sous la 6e ligne pointillée du contenu, ni sous la 3e ligne du travail à faire ;
   le nombre de blocs trouvés est celui des séances de gen/.
2. Journal build/<nom>.log, lu comme le conseille le guide de débogage de latex-document-skill :
   erreurs « ! », renvois indéfinis ou en double, glyphes absents, polices remplacées,
   boîtes trop larges, avertissements DEBORDEMENT du .tex, passe de compilation manquante.
3. PDF : à jour par rapport aux sources, polices incorporées, aucun renvoi « ?? », aucun texte
   du cahier trop pâle sur fond clair pour une impression en noir et blanc (clarté CIE L* > 50).
Usage : python verifier_pdf.py [fichier.pdf ...]   (par défaut : tous les cahiers du dossier)"""
import glob
import re
import statistics
import sys
from pathlib import Path

import fitz

MM = 72 / 25.4
STYLO = (0x000000, 0xB71C1C, 0x1B5E20)   # stylo, stylorouge, stylovert du .tex
POLICES = ("FiraSans", "Amiri")          # polices du cahier ; les sujets joints gardent les leurs
L_MAX = 50          # texte plus clair que cela : pâle à l'impression (encre 0, gris 27, grisclair 41)
FOND_CLAIR = 60     # fond plus clair que cela : le texte pâle y est illisible
TROP_LARGE = 1.0    # pt de boîte trop large tolérés (arrondis de TikZ)
JOURNAL = [  # motif cherché dans le .log, nature du problème
    (r"^! .*", "erreur"),
    (r"LaTeX Warning: Reference .* undefined.*", "renvoi indéfini"),
    (r"There were undefined references", "renvois indéfinis"),
    (r".*multiply[ -]defined.*", "étiquette en double"),
    (r"Missing character: There is no .*", "glyphe absent"),
    (r"Font shape .* undefined.*|Some font shapes were not available.*", "police remplacée"),
    (r"DEBORDEMENT.*", "texte hors cadre"),
    (r"Rerun to get .*|Label\(s\) may have changed.*", "une passe de plus nécessaire"),
]
sys.stdout.reconfigure(encoding="utf-8")
ICI = Path(__file__).resolve().parent


def clarte(rgb):
    """Clarté CIE L* (0 noir, 100 blanc) d'une couleur sRGB 0xRRGGBB."""
    def lin(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    y = 0.2126 * lin(rgb >> 16 & 255) + 0.7152 * lin(rgb >> 8 & 255) + 0.0722 * lin(rgb & 255)
    return 116 * y ** (1 / 3) - 16 if y > 216 / 24389 else 24389 / 27 * y


def clarte_fond(page, bbox):
    """Clarté du fond d'un texte : médiane du pourtour de sa boîte élargie (l'encre est au milieu)."""
    pix = page.get_pixmap(clip=fitz.Rect(bbox) + (-1, -1, 1, 1), dpi=72, colorspace=fitz.csGRAY)
    w, h, s = pix.width, pix.height, pix.samples
    if not w or not h:
        return 100
    bord = list(s[:w]) + list(s[(h - 1) * w:h * w]) + [s[j * w] for j in range(h)] + [s[j * w + w - 1] for j in range(h)]
    return clarte(int(statistics.median(bord)) * 0x010101)


def seances_attendues(nom_pdf):
    """Séances écrites dans gen/ pour ce cahier (les quatre classes pour le cahier complet)."""
    m = re.search(r"cahier-de-textes-(\dAPIC\d)\.pdf$", nom_pdf)
    gen = [ICI / "gen" / f"semaines-{m.group(1)}.tex"] if m else sorted((ICI / "gen").glob("semaines-*.tex"))
    return sum(f.read_text(encoding="utf-8").count("\\seance{") for f in gen)


def fraicheur(nom_pdf):
    """Un PDF plus ancien que ses sources, ou un journal d'une autre compilation, fausse le contrôle."""
    pdf, pb = Path(nom_pdf), []
    sources = [ICI / "cahier-de-textes-2026-2027.tex", *(ICI / "gen").glob("*.tex"), *(ICI / "sujets").glob("*.pdf")]
    if pdf.stat().st_mtime < max(s.stat().st_mtime for s in sources):
        pb.append("PDF plus ancien que les sources : recompiler avec .\\compiler.ps1")
    log = ICI / "build" / (pdf.stem + ".log")
    if log.exists() and abs(log.stat().st_mtime - pdf.stat().st_mtime) > 120:
        pb.append("journal et PDF viennent de deux compilations différentes")
    return pb


def journal(nom_pdf):
    log = ICI / "build" / (Path(nom_pdf).stem + ".log")
    if not log.exists():
        return [f"journal {log.name} introuvable"]
    texte = log.read_text(encoding="utf-8", errors="replace")
    pb = [f"{nature} : {m.group(0).strip()[:110]}"
          for motif, nature in JOURNAL for m in re.finditer(motif, texte, re.M)]
    for m in re.finditer(r"Overfull \\[hv]box \((\d+(?:\.\d+)?)pt too (?:wide|high)\).*", texte):
        if float(m.group(1)) > TROP_LARGE:
            pb.append(f"boîte trop large : {m.group(0)[:110]}")
    return pb


def controler(f):
    pb = fraicheur(f) + journal(f)
    d = fitz.open(f)
    if d.page_count == 0 or d.is_repaired:
        return pb + ["PDF vide ou abîmé (compilation interrompue ?)"], d.page_count, 0
    blocs = 0
    non_incorporees, pales = set(), {}
    for p in d:
        for xref, ext, typ, nom, *_ in p.get_fonts(full=True):
            if ext == "n/a" and typ != "Type3":
                non_incorporees.add(nom)
        spans, lecons = [], []
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    t = s["text"].strip()
                    if not t:
                        continue
                    if "??" in t:
                        pb.append(f"p.{p.number + 1} : renvoi non résolu « {t[:50]} »")
                    if t == "LEÇON":
                        lecons.append((s["origin"][0], s["origin"][1]))
                    elif s["color"] in STYLO:
                        spans.append((s["origin"][0], s["origin"][1], t))
                    # texte pâle : seulement le texte du cahier ; la couverture (p. 1), approuvée
                    # telle quelle, garde ses symboles orange décoratifs
                    if (p.number > 0 and any(n in s["font"] for n in POLICES) and s["color"] != 0xFFFFFF
                            and clarte(s["color"]) > L_MAX and clarte_fond(p, s["bbox"]) > FOND_CLAIR):
                        pales.setdefault(f"#{s['color']:06X}", []).append(f"p.{p.number + 1} « {t[:30]} »")
        for lx, ly in lecons:            # ly : ligne de base de l'étiquette LEÇON (y vers le bas)
            blocs += 1
            for x, y, t in spans:
                dx, dy = (x - lx) / MM, (y - ly) / MM
                if -2 <= dx <= 94 and 3 <= dy <= 40:          # colonne du contenu
                    if dy > 5.6 + 5 * 5.2 + 1.5:               # sous la 6e ligne de contenu
                        pb.append(f"p.{p.number + 1} : ligne de trop « {t[:50]} »")
                elif 96 <= dx <= 106 and 3 <= dy <= 32:        # travail à faire (la date « pour le » est plus à droite)
                    if dy > 7 + 2 * 7 + 1.5:
                        pb.append(f"p.{p.number + 1} : travail trop long « {t[:50]} »")
    attendus = seances_attendues(f)
    if blocs != attendus:
        pb.append(f"{blocs} blocs de séance trouvés pour {attendus} séances dans gen/")
    pb += [f"police non incorporée : {n}" for n in sorted(non_incorporees)]
    pb += [f"texte pâle {c} (L* {clarte(int(c[1:], 16)):.0f}) : {len(v)} fois, dont {', '.join(v[:3])}"
           for c, v in pales.items()]
    return pb, d.page_count, blocs


def polices_des_sujets():
    """Polices non incorporées dans les fichiers du professeur (sujets/) : le cahier n'y peut rien."""
    noms = set()
    for f in glob.glob(str(ICI / "sujets" / "*.pdf")):
        for p in fitz.open(f):
            noms |= {nom for _, ext, typ, nom, *_ in p.get_fonts(full=True) if ext == "n/a" and typ != "Type3"}
    return noms


fichiers = sys.argv[1:] or [f for f in glob.glob(str(ICI / "cahier-de-textes-*.pdf")) if "vierge" not in f]
DES_SUJETS = polices_des_sujets()
total = 0
for f in fichiers:
    try:
        pb, pages, blocs = controler(f)
    except Exception as e:  # noqa: BLE001  (PDF à moitié écrit pendant une compilation)
        pb, pages, blocs = [f"PDF illisible : {e}"], 0, 0
    info = [x for x in pb if x.startswith("police non incorporée") and x.split(" : ", 1)[1] in DES_SUJETS]
    pb = [x for x in pb if x not in info]
    for x in info:
        print(f"  {Path(f).name} : (info) {x}, vient d'un sujet joint")
    for x in pb:
        print(f"  {Path(f).name} : {x}")
    print(f"{Path(f).name} : {pages} pages, {blocs} blocs de séance, {len(pb)} problème(s)")
    total += len(pb)
sys.exit(1 if total else 0)
