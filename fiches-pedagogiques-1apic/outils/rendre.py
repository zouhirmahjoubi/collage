# -*- coding: utf-8 -*-
"""Rend des pages d'un PDF en PNG pour inspection visuelle.

    python outils/rendre.py build/test-ch01.pdf 1-4 [dpi] [dossier]
"""
import sys
from pathlib import Path
import fitz

pdf = Path(sys.argv[1])
pages = sys.argv[2] if len(sys.argv) > 2 else "1"
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 80
dossier = Path(sys.argv[4]) if len(sys.argv) > 4 else pdf.parent / "apercus"
dossier.mkdir(parents=True, exist_ok=True)
doc = fitz.open(pdf)
if "-" in pages:
    a, b = pages.split("-")
    liste = range(int(a), min(int(b), doc.page_count) + 1)
else:
    liste = [int(p) for p in pages.split(",")]
for p in liste:
    pix = doc[p - 1].get_pixmap(dpi=dpi)
    out = dossier / f"{pdf.stem}-p{p:03d}.png"
    pix.save(out)
    print(out)
print("pages :", doc.page_count)
