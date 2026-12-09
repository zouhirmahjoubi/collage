# -*- coding: utf-8 -*-
"""Contrôles du PDF des fiches : page 1 de chaque fiche complète (cadre ... difficultés) et
déroulement à partir de la page 2, pages presque vides, texte pâle, renvois non résolus,
polices non incorporées ; planches-contact avec --planches.

    python outils/verifier_pdf.py [fichier.pdf] [--planches]
"""
import sys
from pathlib import Path
import fitz

sys.stdout.reconfigure(encoding="utf-8")
RACINE = Path(__file__).resolve().parent.parent
pdf = Path(next((a for a in sys.argv[1:] if a.endswith(".pdf")), RACINE / "fiches-pedagogiques-1apic.pdf"))
doc = fitz.open(pdf)
H = doc[0].rect.height
alertes = []
CLAIRS_PERMIS = {0xFFFFFF, 0xB8C6DE}   # textes sur le bandeau foncé


def lum(c):
    r, g, b = ((c >> 16) & 255) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255
    lin = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    y = 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)
    return 116 * (y ** (1 / 3) if y > 0.008856 else 7.787 * y + 16 / 116) - 16


# débuts de fiches d'après les signets (niveau 1, « S1, chapitre ... »)
debuts = [(t, p) for lvl, t, p in doc.get_toc() if lvl == 1 and t.startswith("S")]
fins = [p - 1 for _, p in debuts[1:]] + [doc.page_count]
for (titre, p1), pf in zip(debuts, fins):
    t1 = doc[p1 - 1].get_text()
    if "DIFFICULTÉS PRÉVUES" not in t1:
        alertes.append(f"{titre} : la page 1 ne contient pas le bloc « Difficultés prévues » (débordement)")
    if "Étape, durée" in t1:
        alertes.append(f"{titre} : le déroulement commence dès la page 1")
    if p1 < pf and "Étape, durée" not in doc[p1].get_text():
        alertes.append(f"{titre} : la page 2 ne commence pas par le déroulement")
    for k in range(p1 + 1, pf):          # pages intermédiaires (pas la dernière de la fiche)
        blocs = [b for b in doc[k - 1].get_text("blocks") if b[3] < H - 40]
        bas = max((b[3] for b in blocs), default=0)
        if bas < H * 0.55:
            alertes.append(f"{titre} : page {k} remplie à {bas / H:.0%} seulement (ligne trop haute pour la page ?)")
    if pf - p1 + 1 > 10:
        alertes.append(f"{titre} : {pf - p1 + 1} pages (au-delà de 10)")

pales = 0
for i, page in enumerate(doc, 1):
    d = page.get_text("dict")
    texte = page.get_text()
    if "??" in texte:
        alertes.append(f"p.{i} : renvoi non résolu (??)")
    for b in d["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                c = s["color"]
                if c in CLAIRS_PERMIS or not s["text"].strip():
                    continue
                if lum(c) > 55:
                    pales += 1
                    if pales <= 10:
                        alertes.append(f"p.{i} : texte pâle (#{c:06X}) : {s['text'][:30]}")

non_inc = {f[3] for page in doc for f in page.get_fonts() if f[1] == "n/a"}
print(f"{pdf.name} : {doc.page_count} pages, {len(debuts)} fiches, texte pâle : {pales}")
if non_inc:
    print("polices non incorporées :", non_inc)
for a in alertes:
    print(" ", a)
print("alertes :", len(alertes))

if "--planches" in sys.argv:
    out = RACINE / "build" / "planches"
    out.mkdir(parents=True, exist_ok=True)
    W, Hh, par = 842, 595, 9
    for k in range(0, doc.page_count, par):
        pl = fitz.open()
        p = pl.new_page(width=W * 3, height=Hh * 3)
        for j in range(par):
            n = k + j
            if n >= doc.page_count:
                break
            x, y = (j % 3) * W, (j // 3) * Hh
            p.show_pdf_page(fitz.Rect(x + 8, y + 8, x + W - 8, y + Hh - 8), doc, n)
            p.insert_text((x + 20, y + 34), f"{n + 1}", fontsize=30, color=(1, 0, 0))
        p.get_pixmap(dpi=30).save(out / f"planche-{k // par + 1:02d}.png")
    print("planches :", out)
