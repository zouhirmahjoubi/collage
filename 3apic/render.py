"""Render a cours (HTML) to an A4 PDF with Microsoft Edge, then report how it fits.

Usage:
    python render.py cours.html cours.pdf [preview_dir]

Reports script errors (maths or figure syntax), content that spills out of a card,
the free space left at the bottom of each column of every page, and optionally
saves a PNG preview of each page.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

PX_PER_MM = 96 / 25.4
CONTENT_WIDTH_MM = 192  # A4 minus the 9 mm side margins set in cours.css
FOOT_MM = 13            # bottom margin, where the page footer sits

SPILL_REPORT = """() => {
  const mm = 96 / 25.4;
  const out = [];
  document.querySelectorAll('.card').forEach((card) => {
    const box = (card.querySelector('.body') || card).getBoundingClientRect();
    const name = (card.querySelector('.tag')?.textContent || 'carte').trim();
    card.querySelectorAll('.tag, .m, .calc, .geo, .formula, p, li, figure').forEach((el) => {
      const r = el.getBoundingClientRect();
      if (!r.width) return;
      const over = Math.max(r.right - (box.right - 2 * mm), (box.left + 2 * mm) - r.left);
      if (over > 0.5) out.push(`${name}: "${el.textContent.trim().slice(0, 44)}" (+${(over / mm).toFixed(1)} mm)`);
    });
  });
  document.querySelectorAll('.math-error').forEach((el) => out.push(`math error in: "${el.textContent.trim().slice(0, 60)}"`));
  return [...new Set(out)];
}"""


def column_gaps(doc) -> None:
    """Print the empty space left at the bottom of the left and right halves of each page."""
    import fitz  # PyMuPDF

    pt = 72 / 25.4
    for i, page in enumerate(doc):
        width, height = page.rect.width, page.rect.height
        limit = height - FOOT_MM * pt
        low = [0.0, 0.0]
        rects = [fitz.Rect(b[:4]) for b in page.get_text("blocks")]
        for r in rects:
            if r.y1 > limit + 1 or r.width <= 0 or r.height <= 0:
                continue
            sides = (0, 1) if r.width > width * 0.6 else ((0,) if (r.x0 + r.x1) / 2 < width / 2 else (1,))
            for s in sides:
                low[s] = max(low[s], r.y1)
        left, right = ((limit - v) / pt for v in low)
        print(f"page {i + 1}: free at bottom, left {left:.0f} mm, right {right:.0f} mm")


def main() -> None:
    src = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    preview_dir = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else None
    errors: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge")
        # Same width as the printed page, so lines wrap on screen as they do on paper.
        page = browser.new_page(viewport={"width": round(CONTENT_WIDTH_MM * PX_PER_MM), "height": 1100})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.emulate_media(media="print")
        page.goto(src.as_uri(), wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        fonts = page.evaluate(
            "() => [...new Set([...document.fonts].filter(f => f.status === 'loaded')"
            ".map(f => f.family.replace(/\"/g, '') + ' ' + f.style + ' ' + f.weight))]"
        )
        print("fonts loaded:", ", ".join(sorted(fonts)) or "NONE")
        print("script errors:", " | ".join(errors) if errors else "none")
        counts = page.evaluate(
            "() => ({ cards: document.querySelectorAll('.card').length,"
            " maths: document.querySelectorAll('.m').length,"
            " figures: document.querySelectorAll('svg.geo').length,"
            " drawn: [...document.querySelectorAll('svg.geo')].filter(s => s.childElementCount > 0).length })"
        )
        print(f"cards: {counts['cards']}, maths: {counts['maths']}, figures drawn: {counts['drawn']} of {counts['figures']}")
        spills = page.evaluate(SPILL_REPORT)
        print("spills:", "; ".join(spills) if spills else "none")
        page.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
        browser.close()
    print("PDF:", out)

    import fitz  # PyMuPDF

    doc = fitz.open(out)
    print("pages:", doc.page_count)
    column_gaps(doc)
    if preview_dir:
        preview_dir.mkdir(parents=True, exist_ok=True)
        for i, pg in enumerate(doc):
            target = preview_dir / f"page-{i + 1}.png"
            pg.get_pixmap(dpi=110).save(target)
        print("previews:", preview_dir)


if __name__ == "__main__":
    main()
