"""Render the assets for the 3D book on the website from the final PDF.

Output (default build/flipbook/), all static, nothing else needed:
  pages/<w>/p001.webp ... pNNN.webp   every PDF page at widths 480, 720, 1200 px
  extras/<w>/back.webp                typographic back cover (templates/flipbook-extras.typ)
  extras/spine.webp                   spine
  manifest.json                       sizes, page labels, chapters, spine width, PDF link

Usage:  py -3 -I tools/render_flipbook.py [--pdf build/release/lernen-lernen-v1.0.pdf] [--out build/flipbook]
Needs:  PyMuPDF, Pillow (pip install pymupdf pillow), typst on PATH.
"""
from __future__ import annotations

import argparse
import datetime
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from build import find_tool, version_string  # noqa: E402  (same tool lookup and version line as the book build)
WIDTHS = (480, 720, 1200)  # 480: quick placeholder while flipping, 720: phone / 1x spread, 1200: hi-dpi + zoom
QUALITY = {480: 78, 720: 78, 1200: 75}
# Paper: 80 g/m2 uncoated book paper is about 0.1 mm per sheet; softcover board about 0.3 mm.
SHEET_MM = 0.1
COVER_MM = 0.3
RELEASE_PDF_URL = "https://github.com/desquerteur/lernen-lernen/releases/download/flipbook-latest/lernen-lernen.pdf"


def to_webp(img: Image.Image, width: int, path: Path, quality: int) -> int:
    h = round(img.height * width / img.width)
    out = img.resize((width, h), Image.LANCZOS) if img.width != width else img
    path.parent.mkdir(parents=True, exist_ok=True)
    out.save(path, "WEBP", quality=quality, method=6)
    return path.stat().st_size


def page_label(page: pymupdf.Page) -> str | None:
    """Printed page number: the lone number in the footer area (bottom 22 mm)."""
    r = page.rect
    foot = pymupdf.Rect(r.x0, r.y1 - 22 * 72 / 25.4, r.x1, r.y1)
    txt = page.get_text("text", clip=foot).strip()
    return txt if re.fullmatch(r"\d{1,3}", txt) else None


def is_blank(img: Image.Image) -> bool:
    small = img.convert("L").resize((60, 85))
    return min(small.get_flattened_data() if hasattr(small, "get_flattened_data") else small.getdata()) > 245


def git_short_sha() -> str:
    r = subprocess.run(["git", "rev-parse", "--short=7", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else "dev"


def version_tag() -> str:
    """Newest reachable release tag like v1.0 -> '1.0'; '1.0' if there is none."""
    r = subprocess.run(["git", "describe", "--tags", "--abbrev=0", "--match", "v[0-9]*"], cwd=ROOT,
                       capture_output=True, text=True)
    t = r.stdout.strip()
    return t[1:] if r.returncode == 0 and t.startswith("v") else "1.0"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", default=str(ROOT / "build/lernen-lernen.pdf"))
    ap.add_argument("--out", default=str(ROOT / "build/flipbook"))
    ap.add_argument("--pdf-url", default=RELEASE_PDF_URL)
    ap.add_argument("--build-id", default=None, help="short git commit of the book (default: git rev-parse)")
    args = ap.parse_args()

    pdf = Path(args.pdf)
    out = Path(args.out)
    if out.exists():
        shutil.rmtree(out)
    doc = pymupdf.open(pdf)
    n = doc.page_count
    w_mm = round(doc[0].rect.width * 25.4 / 72, 1)
    h_mm = round(doc[0].rect.height * 25.4 / 72, 1)

    # Render once at the largest width, downscale for the others (sharper than rendering small).
    zoom = WIDTHS[-1] / doc[0].rect.width
    sizes = {w: 0 for w in WIDTHS}
    pages = []
    for i, page in enumerate(doc):
        pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
        img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        for w in WIDTHS:
            sizes[w] += to_webp(img, w, out / "pages" / str(w) / f"p{i + 1:03d}.webp", QUALITY[w])
        pages.append({"n": i + 1, "label": page_label(page), "blank": is_blank(img)})
        if (i + 1) % 25 == 0 or i + 1 == n:
            print(f"  page {i + 1}/{n}")
    print()

    # Chapters from the PDF outline (level 1 only).
    chapters = [{"title": t, "page": p} for lvl, t, p, *_ in doc.get_toc() if lvl == 1]

    # Spine + back cover.
    sheets = (n + 1) // 2
    spine_mm = round(sheets * SHEET_MM + 2 * COVER_MM, 1)
    with tempfile.TemporaryDirectory() as tmp:
        cmd = [find_tool("typst"), "compile", "--root", str(ROOT), "--font-path", str(ROOT / "fonts"),
               "--input", f"spine-mm={spine_mm}", "--input", f"pages={n}",
               "--input", f"version=v{version_tag()} · {version_string()}",
               "--format", "png", "--ppi", str(round(WIDTHS[-1] / (w_mm / 25.4))),
               str(ROOT / "templates/flipbook-extras.typ"), str(Path(tmp) / "x-{p}.png")]
        subprocess.run(cmd, check=True)
        back = Image.open(Path(tmp) / "x-1.png").convert("RGB")
        spine = Image.open(Path(tmp) / "x-2.png").convert("RGB")
        for w in WIDTHS:
            sizes[w] += to_webp(back, w, out / "extras" / str(w) / "back.webp", QUALITY[w])
        # Spine: keep full height of the 960 set (it is drawn at most ~1.2x page height).
        spine_h = round(1200 * h_mm / w_mm)
        spine_w = max(8, round(spine.width * spine_h / spine.height))
        spine.resize((spine_w, spine_h), Image.LANCZOS).save(out / "extras" / "spine.webp", "WEBP", quality=85, method=6)

    manifest = {
        "title": "Lernen lernen",
        "subtitle": "Ein Nachschlagewerk für Schüler:innen – mit Methoden, Studien und Vorlagen",
        "author": "desquerteur",
        "version": version_tag(),
        "build": args.build_id or git_short_sha(),
        "builtAt": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": pdf.name,
        "pageCount": n,
        "pageSizeMm": [w_mm, h_mm],
        "aspect": round(w_mm / h_mm, 5),
        "spineMm": spine_mm,
        "widths": list(WIDTHS),
        "page": "pages/{w}/p{nnn}.webp",
        "backCover": "extras/{w}/back.webp",
        "spine": "extras/spine.webp",
        "firstPageIsCover": True,
        "pdf": {"url": args.pdf_url, "bytes": pdf.stat().st_size},
        "repo": "https://github.com/desquerteur/lernen-lernen",
        "chapters": chapters,
        "pages": pages,
        "totalBytes": {str(w): sizes[w] for w in WIDTHS},
    }
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    for w in WIDTHS:
        print(f"  {w:>4} px: {sizes[w] / 1e6:5.2f} MB total, {sizes[w] / (n + 1) / 1e3:5.1f} KB/page")
    print(f"  spine {spine_mm} mm, {len(chapters)} chapters -> {out}")


if __name__ == "__main__":
    sys.exit(main())
