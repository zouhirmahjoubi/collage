# -*- coding: utf-8 -*-
"""Contrôles automatiques du PDF du livre : titres orphelins en bas de page, pages presque vides,
polices non incorporées, texte pâle, renvois non résolus, et planches-contact pour l'œil.

    python outils/verifier_pdf.py [livre-exercices-1apic.pdf] [--planches]
"""
import re
import sys
from pathlib import Path
import fitz

pdf = Path(next((a for a in sys.argv[1:] if a.endswith(".pdf")), "livre-exercices-1apic.pdf"))
doc = fitz.open(pdf)
H = doc[0].rect.height
alertes = []


def lum(rgb_int):
    r, g, b = ((rgb_int >> 16) & 255) / 255, ((rgb_int >> 8) & 255) / 255, (rgb_int & 255) / 255
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    y = 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)
    return 116 * (y ** (1 / 3) if y > 0.008856 else 7.787 * y + 16 / 116) - 16


pales = 0
for i, page in enumerate(doc, 1):
    d = page.get_text("dict")
    lignes = []
    for b in d["blocks"]:
        for l in b.get("lines", []):
            txt = "".join(s["text"] for s in l["spans"]).strip()
            if txt:
                lignes.append((l["bbox"][1], l["bbox"][3], txt, l["spans"]))
    lignes.sort(key=lambda x: (x[0], x[1]))
    texte = " ".join(t for _, _, t, _ in lignes)
    if "??" in texte:
        alertes.append(f"p.{i} : renvoi non résolu (??)")
    # titres orphelins : dernière ligne de contenu (hors pied de page) = titre de boîte ou de niveau
    contenu = [x for x in lignes if x[1] < H - 45 and x[0] > 60]
    if contenu:
        dern = contenu[-1][2]
        if re.match(r"^(Exercice|Corrigé)\s+\d+", dern) and contenu[-1][1] > H - 140:
            alertes.append(f"p.{i} : titre de boîte en bas de page : {dern[:50]}")
        if dern.startswith("Niveau") and contenu[-1][1] > H - 200:
            alertes.append(f"p.{i} : titre de niveau en bas de page")
        bas = max(x[1] for x in contenu)
        if bas < H * 0.35 and i > 6 and "SEMESTRE" not in texte and "CHAPITRE" not in texte:
            alertes.append(f"p.{i} : page presque vide (contenu jusqu'à {bas / H:.0%} de la hauteur)")
    # texte pâle sur fond clair (on ignore le blanc, utilisé sur fonds foncés)
    for _, _, txt, spans in lignes:
        for s in spans:
            c = s["color"]
            if c == 0xFFFFFF or not s["text"].strip():
                continue
            if lum(c) > 55:
                pales += 1
                if pales <= 10:
                    alertes.append(f"p.{i} : texte pâle (L*={lum(c):.0f}, #{c:06X}) : {s['text'][:30]}")

polices = set()
non_incorporees = set()
for page in doc:
    for f in page.get_fonts():
        polices.add(f[3])
        if f[1] == "n/a" or not f[3]:
            non_incorporees.add(f[3])
print(f"{pdf.name} : {doc.page_count} pages, {len(polices)} polices, texte pâle : {pales}")
if non_incorporees:
    print("polices non incorporées :", non_incorporees)
for a in alertes:
    print(" ", a)
print("alertes :", len(alertes))

if "--planches" in sys.argv:
    out = pdf.parent / "build" / "planches"
    out.mkdir(parents=True, exist_ok=True)
    par = 12
    for k in range(0, doc.page_count, par):
        planche = fitz.open()
        w, h = 595 * 4, 842 * 3
        p = planche.new_page(width=w, height=h)
        for j in range(par):
            n = k + j
            if n >= doc.page_count:
                break
            x, y = (j % 4) * 595, (j // 4) * 842
            p.show_pdf_page(fitz.Rect(x + 8, y + 8, x + 587, y + 834), doc, n)
            p.insert_text((x + 20, y + 30), f"{n + 1}", fontsize=28, color=(1, 0, 0))
        pix = p.get_pixmap(dpi=24)
        pix.save(out / f"planche-{k // par + 1:02d}.png")
    print("planches :", out)
