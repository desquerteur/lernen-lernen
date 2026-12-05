"""Render the cover candidates to PNG.

Usage:  py -3 -I -X utf8 covers/candidates/render.py [--ppi 150] [--only 03]
Output: covers/candidates/out/NN-<name>-{front,back,spine,wrap}.png and overview.png (all fronts).
Needs:  typst on PATH (or the lookup in build.py), Pillow for the overview.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = HERE / "out"
PARTS = ("front", "back", "spine", "wrap")


def typst_bin() -> str:
    t = shutil.which("typst")
    if t:
        return t
    sys.path.insert(0, str(ROOT))
    from build import find_tool  # noqa: E402
    return find_tool("typst")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ppi", type=int, default=150)
    ap.add_argument("--only", default=None, help="candidate number, e.g. 03")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    typst = typst_bin()
    files = sorted(p for p in HERE.glob("[0-9][0-9]-*.typ") if not args.only or p.name.startswith(args.only))
    fronts: list[Path] = []
    for f in files:
        stem = f.stem
        tmp = OUT / f"{stem}-{{p}}.png"
        r = subprocess.run([typst, "compile", "--root", str(ROOT), "--font-path", str(ROOT / "fonts"),
                            "--format", "png", "--ppi", str(args.ppi), str(f), str(tmp)],
                           capture_output=True, text=True, encoding="utf-8")
        if r.returncode != 0:
            print(f"FAIL {stem}\n{r.stderr}")
            continue
        for i, part in enumerate(PARTS, start=1):
            src = OUT / f"{stem}-{i}.png"
            dst = OUT / f"{stem}-{part}.png"
            if dst.exists():
                dst.unlink()
            src.rename(dst)
        fronts.append(OUT / f"{stem}-front.png")
        print(f"ok   {stem}")
    if len(fronts) > 1:
        overview(fronts)


def overview(fronts: list[Path]) -> None:
    from PIL import Image, ImageDraw
    thumbs = [Image.open(p).convert("RGB") for p in fronts]
    tw = 420
    th = round(tw * 240 / 170)
    cols = 5
    rows = (len(thumbs) + cols - 1) // cols
    gap, top = 28, 44
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * gap, rows * (th + top) + gap), "#e9ebef")
    d = ImageDraw.Draw(sheet)
    for i, (im, p) in enumerate(zip(thumbs, fronts)):
        x = gap + (i % cols) * (tw + gap)
        y = gap + (i // cols) * (th + top)
        d.text((x, y + 6), p.stem.replace("-front", "").replace("-", " ", 1).upper(), fill="#1d2330")
        sheet.paste(im.resize((tw, th), Image.LANCZOS), (x, y + top - 8))
    sheet.save(OUT / "overview.png")
    print("ok   overview")


if __name__ == "__main__":
    main()
