"""Check rendered feedback links offline. Run after building the book.

py -3 -I tools/check_feedback_qr.py [--web build/web] [--flipbook build/flipbook]
Pass PDF paths as positional arguments to check downloaded releases instead.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import pymupdf as pdf

ROOT = Path(__file__).resolve().parents[1]
TITLE = "Dein Feedback zum Buch"


def decode(pix: pdf.Pixmap, url: str, name: str) -> None:
    result = pdf.mupdf.fz_decode_barcode_from_pixmap(pix.this, 0)
    if result != (url, pdf.mupdf.FZ_BARCODE_QRCODE):
        raise ValueError(f"{name}: expected QR for {url}, got {result!r}")
    print(f"{name}: decoded {url}")


def check_pdf(path: Path, url: str) -> None:
    with pdf.open(path) as doc:
        toc = [(title, page) for level, title, page in doc.get_toc() if level == 1]
        [(i, num)] = [(i, n) for i, (title, n) in enumerate(toc) if title == TITLE]
        if toc[i + 1] != ("12 Vorlagen zum Ausfüllen", num + 1):
            raise ValueError(f"{path}: feedback must occupy one page immediately before chapter 12")
        page = doc[num - 1]
        links = sorted((link["from"] for link in page.get_links() if link.get("uri") == url), key=lambda r: r.y0)
        if (url not in page.get_text() or len(links) != 2 or links[0].y1 > links[1].y0
                or abs(links[0].height - 48 * 72 / 25.4) > 1
                or url not in page.get_text(clip=links[1] + (-1, -2, 1, 2))):
            raise ValueError(f"{path}: expected clickable QR and printed link beneath it")
        decode(page.get_pixmap(dpi=144), url, f"{path} p. {num}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdfs", type=Path, nargs="*")
    parser.add_argument("--web", type=Path)
    parser.add_argument("--flipbook", type=Path)
    args = parser.parse_args()
    source = (ROOT / "book/feedback.md").read_text(encoding="utf-8")
    [url] = re.findall(r"^<(https://forms\.gle/[a-zA-Z0-9_-]+)>$", source, re.M)
    for path in args.pdfs or [ROOT / "build/lernen-lernen.pdf", ROOT / "build/lernen-lernen-a4.pdf"]:
        check_pdf(path, url)
    if args.web:
        html = (args.web / "feedback.html").read_text(encoding="utf-8")
        if html.count(f'href="{url}"') != 2 or 'src="figures/feedback.svg"' not in html:
            raise ValueError("Expected both web links and the QR image")
        with pdf.open(args.web / "figures/feedback.svg") as doc:
            decode(doc[0].get_pixmap(matrix=pdf.Matrix(5, 5)), url, "Web SVG")
    if args.flipbook:
        import json
        from PIL import Image

        manifest = json.loads((args.flipbook / "manifest.json").read_text(encoding="utf-8"))
        [num] = [c["page"] for c in manifest["chapters"] if c["title"] == TITLE]
        for width in (480, 720, 1200):
            path = args.flipbook / "pages" / str(width) / f"p{num:03d}.webp"
            with Image.open(path) as img:
                pix = pdf.Pixmap(pdf.csRGB, *img.size, img.convert("RGB").tobytes(), 0)
                decode(pix, url, str(path))


if __name__ == "__main__":
    main()
