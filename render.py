"""Render an A4 worksheet (HTML) to PDF with Microsoft Edge, then report how it fits.

Usage:
    python render.py serie-2-1apic.html serie-2-1apic.pdf [preview_dir]

Prints the free vertical space left on each page, flags anything that spills
out of an exercise card, and optionally saves PNG previews of every page.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

PX_PER_MM = 96 / 25.4

FIT_REPORT = """() => [...document.querySelectorAll('.sheet')].map((sheet, i) => {
  const stack = sheet.querySelector('.stack');
  if (!stack) return { page: i + 1, free: 0, overflow: sheet.scrollHeight - sheet.clientHeight };
  const cs = getComputedStyle(stack);
  const kids = [...stack.children];
  const used = kids.reduce((sum, k) => sum + k.getBoundingClientRect().height, 0)
    + parseFloat(cs.rowGap) * (kids.length - 1)
    + parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom);
  return { page: i + 1, free: stack.clientHeight - used, overflow: sheet.scrollHeight - sheet.clientHeight };
})"""

SPILL_REPORT = """() => {
  const out = [];
  document.querySelectorAll('.ex, .box, .egs').forEach((ex) => {
    const box = ex.getBoundingClientRect();
    const head = ex.querySelector('h2, .lbl');
    const page = [...document.querySelectorAll('.sheet')].indexOf(ex.closest('.sheet')) + 1;
    const name = (head ? head.textContent.trim() : ex.className) + (page ? ` (p. ${page})` : '');
    ex.querySelectorAll('*').forEach((el) => {
      const r = el.getBoundingClientRect();
      if (!r.width || el.closest('svg')) return;
      if (r.right > box.right + 0.5 || r.left < box.left - 0.5) out.push(`${name} ${el.tagName.toLowerCase()}.${el.className.baseVal ?? el.className}`);
      if (el.scrollWidth > el.clientWidth + 1 && el.clientWidth && getComputedStyle(el).display !== 'inline') out.push(`${name} ${el.tagName.toLowerCase()} text wider than its box`);
    });
  });
  return [...new Set(out)];
}"""


CELL_REPORT = """() => {
  const out = [];
  document.querySelectorAll('table.plan td').forEach((td) => {
    const box = td.getBoundingClientRect();
    td.querySelectorAll('*').forEach((el) => {
      const r = el.getBoundingClientRect();
      if (r.width && r.right > box.right + 0.5) {
        const name = `${el.tagName.toLowerCase()}.${el.className.baseVal ?? el.className}`;
        out.push(`${td.className || 'td'} > ${name} (+${((r.right - box.right) / 3.7795).toFixed(1)} mm)`);
      }
    });
  });
  return [...new Set(out)];
}"""


def main() -> None:
    src = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    preview_dir = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else None

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge")
        page = browser.new_page()
        page.emulate_media(media="print")
        page.goto(src.as_uri(), wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        fonts = page.evaluate(
            "() => [...new Set([...document.fonts].filter(f => f.status === 'loaded')"
            ".map(f => f.family.replace(/\"/g, '') + ' ' + f.weight))]"
        )
        print("fonts loaded:", ", ".join(sorted(fonts)) or "NONE")
        for r in page.evaluate(FIT_REPORT):
            print(f"page {r['page']}: free {r['free'] / PX_PER_MM:.1f} mm, overflow {r['overflow'] / PX_PER_MM:.1f} mm")
        spills = page.evaluate(SPILL_REPORT) + page.evaluate(CELL_REPORT)
        print("spills:", "; ".join(spills) if spills else "none")
        page.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
        browser.close()
    print("PDF:", out)

    if preview_dir:
        import fitz  # PyMuPDF

        preview_dir.mkdir(parents=True, exist_ok=True)
        doc = fitz.open(out)
        print("pages:", doc.page_count)
        for i, pg in enumerate(doc):
            target = preview_dir / f"page-{i + 1}.png"
            pg.get_pixmap(dpi=110).save(target)
            print("preview:", target)


if __name__ == "__main__":
    main()
