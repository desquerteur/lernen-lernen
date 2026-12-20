#!/usr/bin/env python3
"""build.py – builds "Lernen lernen" from Markdown into a PDF (Typst) and a static web book.

    py -3 build.py              charts + PDF (17x24 cm) + A4 PDF + web
    py -3 build.py --no-a4      skip the A4 PDF
    py -3 build.py --preview    also render preview PNGs of PDF pages and web pages
    py -3 build.py --fixtures   fill missing chapters with test fixtures from build/test/
    py -3 build.py --pdf-only / --web-only / --no-charts / --strict

Outputs (all in build/, which is git-ignored):
    build/lernen-lernen.pdf, build/lernen-lernen-a4.pdf, build/web/, build/preview/
See README.md for the source layout and style.md for the design tokens.
"""
from __future__ import annotations

import argparse
import copy
import csv
import glob
import html
import io
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BOOK = ROOT / "book"
BUILD = ROOT / "build"
WEB_SRC = ROOT / "web"
WEB_OUT = BUILD / "web"
FIXTURES = BUILD / "test"
MARKER = "<!-- TECHNIQUE_TABLE -->"

UNNUMBERED_PREFIXES = {"00", "99"}
EVIDENZ_TEXT = {3: "stark", 2: "mittel", 1: "schwach/umstritten"}

WARNINGS: list[str] = []


def warn(msg: str) -> None:
    WARNINGS.append(msg)
    print(f"  ! {msg}")


def step(msg: str) -> None:
    print(f"==> {msg}")


# --------------------------------------------------------------------------- tools

def find_tool(name: str) -> str:
    env = os.environ.get(name.upper())
    if env and Path(env).exists():
        return env
    found = shutil.which(name)
    if found:
        return found
    local = os.environ.get("LOCALAPPDATA", "")
    candidates = []
    if name == "pandoc":
        candidates += [Path(local) / "Pandoc" / "pandoc.exe", Path(r"C:\Program Files\Pandoc\pandoc.exe")]
    if name == "typst":
        candidates += [Path(p) for p in glob.glob(str(Path(local) / "Microsoft/WinGet/Packages/Typst.Typst_*/**/typst.exe"), recursive=True)]
        candidates += [Path(local) / "Microsoft/WinGet/Links/typst.exe"]
    if name == "browser":
        candidates += [Path(p) for p in glob.glob(str(Path(local) / "ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell.exe"))]
        candidates += [Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
                       Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")]
    for c in candidates:
        if c.exists():
            return str(c)
    sys.exit(f"Cannot find {name}. Install it (see README.md) or set the {name.upper()} environment variable.")


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    res = subprocess.run(cmd, capture_output=True, **kw)
    out = res.stdout.decode("utf-8", "replace") if isinstance(res.stdout, bytes) else (res.stdout or "")
    err = res.stderr.decode("utf-8", "replace") if isinstance(res.stderr, bytes) else (res.stderr or "")
    if res.returncode != 0:
        print(out[-4000:])
        print(err[-4000:])
        sys.exit(f"Command failed ({res.returncode}): {' '.join(map(str, cmd[:3]))} …")
    res.out, res.err = out, err  # type: ignore[attr-defined]
    return res


# --------------------------------------------------------------------------- charts

def build_charts() -> None:
    step("Charts")
    scripts = sorted(p for p in (ROOT / "charts").glob("*.py") if p.name != "style.py")
    for s in scripts:
        res = subprocess.run([sys.executable, str(s)], cwd=ROOT, capture_output=True)
        if res.returncode != 0:
            err = res.stderr.decode("utf-8", "replace").strip().splitlines()
            warn(f"chart {s.name} failed: {err[-1] if err else '?'}")
        else:
            print(f"  {s.name}")


# --------------------------------------------------------------------------- sources

def bib_keys() -> set[str]:
    keys = set()
    for b in (ROOT / "refs").glob("*.bib"):
        keys |= set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", b.read_text(encoding="utf-8")))
    return keys


def chapter_files(use_fixtures: bool) -> list[Path]:
    files = {p.name[:2]: p for p in sorted(BOOK.glob("[0-9][0-9]-*.md"))}
    if use_fixtures:
        for p in sorted(FIXTURES.glob("[0-9][0-9]-*.md")):
            files.setdefault(p.name[:2], p)
    ordered = []
    for key in sorted(files):
        if files[key].name.endswith("-vorlagen.md"):
            ordered.append(BOOK / "feedback.md")
        ordered.append(files[key])
    return ordered


def feedback_page(text: str) -> str:
    """Encode the printed autolink locally; keep the code out of the figure counter."""
    from pymupdf import Pixmap, mupdf

    urls = re.findall(r"^<(https://forms\.gle/[a-zA-Z0-9_-]+)>$", text, re.M)
    if len(urls) != 1:
        raise ValueError("feedback.md needs one Google Forms short autolink")
    url = urls[0]
    # One greyscale sample per module, including the white quiet zone.
    qr = Pixmap("raw", mupdf.fz_new_barcode_pixmap(mupdf.FZ_BARCODE_QRCODE, url, 1, 2, 1, 0))
    n = qr.width
    rows = qr.samples
    runs = []
    for y in range(n):
        for run in re.finditer(rb"\x00+", rows[y * n:(y + 1) * n]):
            runs.append(f"M{run.start()} {y}H{run.end()}v1H{run.start()}Z")
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n}" height="{n}" viewBox="0 0 {n} {n}">'
           f'<rect width="{n}" height="{n}" fill="white"/><path d="{"".join(runs)}"/></svg>')
    (BUILD / "feedback.svg").write_text(svg, encoding="utf-8")
    code = f"[![Zum Feedbackformular](build/feedback.svg){{width=48mm}}]({url})"
    return text.replace(f"<{url}>", f"{code}\n\n<{url}>")


def first_heading(text: str) -> tuple[str, str]:
    """Return (title, id) of the first level-1 heading."""
    for line in text.splitlines():
        m = re.match(r"^#\s+(.*?)\s*(\{([^}]*)\})?\s*$", line)
        if m:
            attrs = m.group(3) or ""
            idm = re.search(r"#([\w:-]+)", attrs)
            return m.group(1), (idm.group(1) if idm else "")
    return "", ""


def level1_count(text: str) -> int:
    n, fence = 0, False
    for line in text.splitlines():
        if line.startswith("```") or line.startswith("~~~"):
            fence = not fence
        elif not fence and re.match(r"^#\s", line):
            n += 1
    return n


def stars(n: int) -> str:
    return "★" * n + "☆" * (3 - n)


def merge_techniques(files: list[Path], keys: set[str]) -> str:
    """Merge data/techniques-*.csv → data/techniques.csv and return the Markdown tables."""
    step("Technique table")
    header = ["id", "name", "kapitel", "evidenz", "aufwand", "wofuer", "quelle"]
    rows, seen = [], set()
    for f in sorted((ROOT / "data").glob("techniques-*.csv")):
        if f.name == "techniques-header.csv":
            continue
        with f.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                if not r.get("id"):
                    continue
                if r["id"] in seen:
                    warn(f"{f.name}: duplicate technique id {r['id']}")
                    continue
                seen.add(r["id"])
                try:
                    r["evidenz"] = int(str(r["evidenz"]).strip())
                    assert r["evidenz"] in (1, 2, 3)
                except Exception:
                    warn(f"{f.name}: {r['id']}: evidenz must be 1–3, got {r['evidenz']!r}")
                    r["evidenz"] = 1
                for k in filter(None, (x.strip() for x in (r.get("quelle") or "").split(";"))):
                    if k not in keys:
                        warn(f"{f.name}: {r['id']}: source key {k} not in refs/*.bib")
                r["_src"] = f.name
                rows.append(r)
    rows.sort(key=lambda r: (int(r["kapitel"] or 99), 0))
    with (ROOT / "data" / "techniques.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=header, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"  {len(rows)} techniques → data/techniques.csv")

    titles = {}
    for p in files:
        t, i = first_heading(p.read_text(encoding="utf-8"))
        titles[p.name[:2]] = (t, i)

    def cell(s: str) -> str:
        return (s or "").replace("|", "\\|").replace("\n", " ").strip()

    out = []
    by_ch: dict[int, list] = {}
    for r in rows:
        by_ch.setdefault(int(r["kapitel"]), []).append(r)
    for ch in sorted(by_ch):
        t, i = titles.get(f"{ch:02d}", ("", ""))
        label = f"Kapitel {ch}" + (f" · {t}" if t else "")
        out.append(f"**[{label}](#{i})**" if i else f"**{label}**")
        out.append("")
        out.append("::: technik")
        out.append("| Technik | Wofür | Evidenz | Aufwand | Mein Ergebnis |")
        out.append("|" + "-" * 30 + "|" + "-" * 30 + "|" + "-" * 11 + "|" + "-" * 12 + "|" + "-" * 19 + "|")
        for r in by_ch[ch]:
            out.append(f"| {cell(r['name'])} | {cell(r['wofuer'])} | {stars(r['evidenz'])} | {cell(r['aufwand'])} |  |")
        out.append(":::")
        out.append("")
    out.append("*Evidenz:* ★★★ stark (Meta-Analysen, viele kontrollierte Studien) · "
               "★★☆ mittel (einige gute Studien) · ★☆☆ schwach oder umstritten. "
               "Die Spalte *Mein Ergebnis* ist für dich: Trag ein, wie gut die Technik bei dir funktioniert hat.")
    return "\n".join(out)


def assemble(files: list[Path], table_md: str) -> tuple[str, list[dict]]:
    step("Assemble Markdown")
    parts, chapters = [], []
    has_marker = False
    for p in files:
        text = p.read_text(encoding="utf-8")
        if p.name == "feedback.md":
            text = feedback_page(text)
        n1 = level1_count(text)
        if n1 != 1:
            warn(f"{p.name}: expected exactly one '# ' chapter heading, found {n1}")
        if MARKER in text:
            has_marker = True
            text = text.replace(MARKER, table_md)
        title, cid = first_heading(text)
        chapters.append({"file": p.name, "prefix": p.name[:2], "title": title, "id": cid,
                         "fixture": FIXTURES in p.parents})
        if p.parent == FIXTURES:
            print(f"  {p.name} (test fixture)")
        else:
            print(f"  {p.name}")
        parts.append(text.strip() + "\n")
    if not has_marker:
        warn(f"no chapter contains {MARKER} – the technique table is not in the book")
    if not any(c["prefix"] == "99" for c in chapters):
        parts.append("# Quellen {#quellen .unnumbered}\n\n::: {#refs}\n:::\n")
        chapters.append({"file": "(generated)", "prefix": "99", "title": "Quellen", "id": "quellen", "fixture": False})
    md = "\n\n".join(parts)
    BUILD.mkdir(exist_ok=True)
    (BUILD / "book.md").write_text(md, encoding="utf-8")
    return md, chapters


# --------------------------------------------------------------------------- AST helpers

ATTR_POS = {"Header": 1, "Div": 0, "Span": 0, "Figure": 0, "Table": 0, "CodeBlock": 0,
            "Code": 0, "Image": 0, "Link": 0}


def walk(node, fn):
    """Depth-first walk over every dict element of the AST."""
    if isinstance(node, dict):
        if "t" in node:
            fn(node)
        for v in node.values():
            walk(v, fn)
    elif isinstance(node, list):
        for v in node:
            walk(v, fn)


def attr_of(el):
    pos = ATTR_POS.get(el.get("t"))
    if pos is None:
        return None
    return el["c"][pos]


def stringify(node) -> str:
    out: list[str] = []

    def rec(n):
        if isinstance(n, dict):
            t = n.get("t")
            if t == "Str":
                out.append(n["c"])
            elif t in ("Space", "SoftBreak", "LineBreak"):
                out.append(" ")
            elif t in ("Code", "Math"):
                out.append(n["c"][1])
            elif t in ("RawInline", "RawBlock", "Note"):
                pass
            elif t in ("Para", "Plain", "Header", "Div", "BulletList", "OrderedList", "Table", "Figure", "BlockQuote"):
                c = n.get("c")
                rec(c)
                out.append(" ")
            else:
                rec(n.get("c"))
        elif isinstance(n, list):
            for x in n:
                rec(x)

    rec(node)
    return re.sub(r"\s+", " ", "".join(out)).strip()


def Str(s):
    return {"t": "Str", "c": s}


def inlines_from_text(s: str) -> list:
    out = []
    for i, w in enumerate(s.split(" ")):
        if i:
            out.append({"t": "Space"})
        if w:
            out.append(Str(w))
    return out


def pandoc_json(pandoc: str, md_path: Path) -> dict:
    step("Pandoc: parse + citations")
    bibs = sorted(str(p) for p in (ROOT / "refs").glob("*.bib"))
    cmd = [pandoc, str(md_path), "-f", "markdown", "-t", "json", "--citeproc",
           "--metadata-file", str(ROOT / "metadata.yaml"), "--csl", str(ROOT / "csl" / "apa.csl"),
           "-M", "lang=de-DE", "-M", "link-citations=true"]
    for b in bibs:
        cmd += ["--bibliography", b]
    res = run(cmd)
    for line in res.err.splitlines():
        if line.strip():
            warn("pandoc: " + line.strip())
    return json.loads(res.out)


def prepare_ast(doc: dict, chapters: list[dict]) -> dict:
    """Mark unnumbered chapters, unlink dead internal links, number sections and figures."""
    step("Check links, number sections and figures")
    blocks = doc["blocks"]
    # 1. map level-1 headers to chapter files
    h1 = [b for b in blocks if b["t"] == "Header" and b["c"][0] == 1]
    if len(h1) != len(chapters):
        warn(f"found {len(h1)} chapter headings for {len(chapters)} files – numbering may be off")
    for b, ch in zip(h1, chapters):
        attr = b["c"][1]
        if not attr[0]:
            attr[0] = re.sub(r"^\d\d-", "", ch["file"]).removesuffix(".md") or f"kapitel-{ch['prefix']}"
        ch["id"] = attr[0]
        ch["title"] = stringify(b["c"][2])
        if ch["prefix"] in UNNUMBERED_PREFIXES and "unnumbered" not in attr[1]:
            attr[1].append("unnumbered")
        ch["numbered"] = "unnumbered" not in attr[1]

    # 2. ids and dead links
    ids: set[str] = set()

    def collect(el):
        a = attr_of(el)
        if a and a[0]:
            if a[0] in ids and el["t"] != "Link":
                warn(f"duplicate id #{a[0]}")
            ids.add(a[0])

    walk(blocks, collect)

    def unlink(el):
        if el["t"] == "Link":
            url = el["c"][2][0]
            if url.startswith("#") and url[1:] not in ids:
                warn(f"dead internal link {url} ('{stringify(el['c'][1])}') – rendered as plain text")
                el["t"] = "Span"
                el["c"] = [["", ["dead-link"], []], el["c"][1]]

    walk(blocks, unlink)

    # 3. numbering (must match templates/lib.typ: chapters 1.., sections 1.1.., figures 1.1..)
    chap_no, sec_no, fig_no = 0, 0, 0
    current = None
    page_of: dict[str, str] = {}
    numbers: dict[str, str] = {}
    ch_iter = iter(chapters)
    for b in blocks:
        if b["t"] == "Header" and b["c"][0] == 1:
            current = next(ch_iter, None)
            numbered = "unnumbered" not in b["c"][1][1]
            if numbered:
                chap_no += 1
            sec_no, fig_no = 0, 0
            if current is not None:
                current["number"] = str(chap_no) if numbered else ""
            b["_num"] = str(chap_no) if numbered else ""
        elif b["t"] == "Header" and b["c"][0] == 2 and current is not None:
            if current.get("number") and "unnumbered" not in b["c"][1][1]:
                sec_no += 1
                b["_num"] = f"{chap_no}.{sec_no}"
        if current is not None:
            def fig(el, chap=chap_no):
                nonlocal fig_no
                if el["t"] == "Figure" and any(x.get("t") == "Image" for x in _flat(el["c"][2])):
                    fig_no += 1
                    el["_num"] = f"{chap}.{fig_no}"
            walk(b, fig)
            def reg(el, cid=current["id"]):
                a = attr_of(el)
                if a and a[0] and el["t"] != "Link":
                    page_of[a[0]] = cid
            walk(b, reg)
            if b["t"] == "Header" and b["c"][1][0]:
                page_of[b["c"][1][0]] = current["id"]
            if b.get("_num") and b["t"] == "Header":
                numbers[b["c"][1][0]] = b["_num"]
    doc["_page_of"] = page_of
    doc["_numbers"] = numbers
    return doc


def _flat(node):
    out = []
    walk(node, out.append)
    return out


def clean(node):
    """Drop helper keys (start with _) before handing the AST back to pandoc."""
    if isinstance(node, dict):
        return {k: clean(v) for k, v in node.items() if not k.startswith("_")}
    if isinstance(node, list):
        return [clean(v) for v in node]
    return node


# --------------------------------------------------------------------------- PDF

def check_back_cover(doc: dict) -> None:
    """Check the printed totals against cited entries and actual worksheet sections."""
    counts = {"Vorlagen": 0, "Quellen": 0}

    def tally(el):
        if el["t"] != "Div":
            return
        ident, classes, _ = el["c"][0]
        if "vorlage" in classes:
            counts["Vorlagen"] += 1
        if ident.startswith("ref-") and "csl-entry" in classes:
            counts["Quellen"] += 1

    walk(doc["blocks"], tally)
    cover = (ROOT / "templates/cover.typ").read_text(encoding="utf-8")
    for label, total in counts.items():
        if f"count({total}), [{label}" not in cover:
            warn(f"Back cover: expected {total} {label} in templates/cover.typ")


def version_string() -> str:
    """'Stand: 4. Dezember 2026 · a1b2c3d' – date of the build plus the git commit."""
    import datetime
    months = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
              "September", "Oktober", "November", "Dezember"]
    d = datetime.date.today()
    s = f"Stand: {d.day}. {months[d.month - 1]} {d.year}"
    try:
        h = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True)
        dirty = subprocess.run(["git", "status", "--porcelain", "--", "book", "refs", "data", "charts"],
                               cwd=ROOT, capture_output=True, text=True).stdout.strip()
        if h.returncode == 0 and h.stdout.strip():
            s += f" · {h.stdout.strip()}" + ("+" if dirty else "")
    except OSError:
        pass
    return s


def build_pdf(pandoc: str, typst: str, doc: dict, meta_title: str, author: str, a4: bool) -> list[Path]:
    step("PDF (Typst)")
    d = copy.deepcopy(doc)

    def img(el):
        if el["t"] == "Image":
            src = el["c"][2][0]
            if src.startswith(("http:", "https:", "/")):
                return
            p = Path(src)
            if p.suffix == ".svg" and (ROOT / p.with_suffix(".pdf")).exists():
                p = p.with_suffix(".pdf")
            if not (ROOT / p).exists():
                warn(f"missing image {src}")
            el["c"][2][0] = "/" + p.as_posix()

    walk(d["blocks"], img)
    jpath = BUILD / "book.typst.json"
    jpath.write_text(json.dumps(clean(d), ensure_ascii=False), encoding="utf-8")
    typ = BUILD / "lernen-lernen.typ"
    run([pandoc, str(jpath), "-f", "json", "-t", "typst-citations", "--template", str(ROOT / "templates" / "book.typ"),
         "--lua-filter", str(ROOT / "filters" / "divs.lua"), "--wrap=preserve",
         "-V", f"title-str={meta_title}", "-V", f"author-str={author}", "-V", f"version={version_string()}",
         "-o", str(typ)])
    outs = []
    for paper, name in [("17x24", "lernen-lernen.pdf")] + ([("a4", "lernen-lernen-a4.pdf")] if a4 else []):
        out = BUILD / name
        res = run([typst, "compile", "--root", str(ROOT), "--font-path", str(ROOT / "fonts"),
                   "--input", f"paper={paper}", str(typ), str(out)])
        for line in (res.err or "").splitlines():
            if line.strip().startswith("warning"):
                warn("typst: " + line.strip())
        print(f"  {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")
        outs.append(out)
    return outs


# --------------------------------------------------------------------------- web

def build_web(pandoc: str, doc: dict, chapters: list[dict], meta: dict, pdf: Path | None) -> None:
    step("Web book")
    # empty the folder instead of deleting it (it may be open in a terminal or a local server)
    WEB_OUT.mkdir(parents=True, exist_ok=True)
    for child in WEB_OUT.iterdir():
        shutil.rmtree(child) if child.is_dir() else child.unlink()
    (WEB_OUT / "assets" / "fonts").mkdir(parents=True)
    (WEB_OUT / "figures").mkdir()

    page_of = doc["_page_of"]
    d = copy.deepcopy(doc)
    blocks = d["blocks"]

    # split blocks by chapter
    chunks: list[list] = []
    for b in blocks:
        if b["t"] == "Header" and b["c"][0] == 1:
            chunks.append([])
        if chunks:
            chunks[-1].append(b)
    chapters = [c for c in chapters if c.get("id")]

    def page_name(cid: str) -> str:
        return f"{cid}.html"

    def fix_links(el, own: str):
        if el["t"] == "Link":
            url = el["c"][2][0]
            if url.startswith("#"):
                target = url[1:]
                pg = page_of.get(target)
                if pg and pg != own:
                    is_chapter = any(c["id"] == target for c in chapters)
                    el["c"][2][0] = page_name(pg) + ("" if is_chapter else url)
                if target.startswith("ref-"):
                    el["c"][0][1].append("cite-link")
        if el["t"] == "Image":
            src = el["c"][2][0]
            if not src.startswith(("http:", "https:")):
                p = ROOT / src
                if p.exists():
                    shutil.copy2(p, WEB_OUT / "figures" / p.name)
                    el["c"][2][0] = "figures/" + p.name
                else:
                    warn(f"web: missing image {src}")
            el["c"][0][2] = [kv for kv in el["c"][0][2] if kv[0] != "width"]
            el["c"][0][2].append(["loading", "lazy"])
        if el["t"] == "Figure" and el.get("_num"):
            cap = el["c"][1][1]
            label = [{"t": "Span", "c": [["", ["fig-num"], []], inlines_from_text(f"Abbildung {el['_num']}:")]}, {"t": "Space"}]
            if cap and cap[0]["t"] in ("Plain", "Para"):
                cap[0]["c"] = label + cap[0]["c"]
        if el["t"] == "Header" and el.get("_num") and el["c"][0] >= 2:
            el["c"][2] = [{"t": "Span", "c": [["", ["secnum"], []], [Str(el["_num"])]]}, {"t": "Space"}] + el["c"][2]

    search, refs, toc = [], {}, []
    for ch, chunk in zip(chapters, chunks):
        walk(chunk, lambda el, own=ch["id"]: fix_links(el, own))
        # toc + search entries
        secs = []
        cur = {"title": ch["title"], "id": ch["id"], "num": ch.get("number", ""), "blocks": []}
        entries = [cur]
        for b in chunk[1:]:
            if b["t"] == "Header" and b["c"][0] == 2:
                cur = {"title": stringify(b["c"][2][2:] if b.get("_num") else b["c"][2]), "id": b["c"][1][0],
                       "num": b.get("_num", ""), "blocks": []}
                entries.append(cur)
                secs.append({"title": cur["title"], "id": cur["id"], "num": cur["num"]})
            else:
                cur["blocks"].append(b)
        toc.append({"id": ch["id"], "title": ch["title"], "num": ch.get("number", ""), "sections": secs})
        for e in entries:
            text = stringify(e["blocks"])
            if not text and e is not entries[0]:
                continue
            url = page_name(ch["id"]) + ("" if e is entries[0] else f"#{e['id']}")
            search.append({"t": e["title"], "c": ch["title"], "u": url, "x": text[:6000]})
        # bibliography entries for citation tooltips
        def ref(el):
            if el["t"] == "Div" and el["c"][0][0].startswith("ref-"):
                refs[el["c"][0][0]] = stringify(el["c"][1])
        walk(chunk, ref)

    page_tpl = (WEB_SRC / "page.html").read_text(encoding="utf-8")
    title = meta["title"]

    def sidebar(active: str) -> str:
        out = ['<ol class="toc">']
        for c in toc:
            cls = ' class="active"' if c["id"] == active else ""
            num = f'<span class="num">{c["num"]}</span>' if c["num"] else '<span class="num"></span>'
            out.append(f'<li{cls}><a href="{page_name(c["id"])}">{num}{html.escape(c["title"])}</a>')
            if c["id"] == active and c["sections"]:
                out.append('<ol class="sections">')
                for s in c["sections"]:
                    sn = f'<span class="num">{s["num"]}</span>' if s["num"] else ""
                    out.append(f'<li><a href="#{s["id"]}">{sn}{html.escape(s["title"])}</a></li>')
                out.append("</ol>")
            out.append("</li>")
        out.append("</ol>")
        return "\n".join(out)

    def render(chunk_blocks: list) -> str:
        sub = {"pandoc-api-version": d["pandoc-api-version"], "meta": {}, "blocks": clean(chunk_blocks)}
        jp = BUILD / "web-chunk.json"
        jp.write_text(json.dumps(sub, ensure_ascii=False), encoding="utf-8")
        res = run([pandoc, str(jp), "-f", "json", "-t", "html5", "--mathml", "--wrap=none",
                   "--lua-filter", str(ROOT / "filters" / "divs.lua")])
        out = re.sub(r"<table", '<div class="table-wrap"><table', res.out)
        return out.replace("</table>", "</table></div>")

    pdf_name = pdf.name if pdf else ""

    def page(fname, page_title, body, active, prev=None, nxt=None, kind="chapter"):
        def pl(c, rel, lab):
            if not c:
                return '<span></span>'
            n = f'Kapitel {c["num"]} · ' if c.get("num") else ""
            return (f'<a class="{rel}" rel="{rel}" href="{page_name(c["id"])}"><span class="dir">{lab}</span>'
                    f'<span class="ttl">{n}{html.escape(c["title"])}</span></a>')
        s = page_tpl
        rep = {
            "{{title}}": html.escape(page_title + (f" – {title}" if page_title != title else "")),
            "{{book_title}}": html.escape(title),
            "{{description}}": html.escape(meta.get("subtitle", "")),
            "{{sidebar}}": sidebar(active),
            "{{content}}": body,
            "{{pager}}": pl(prev, "prev", "Zurück") + pl(nxt, "next", "Weiter") if kind == "chapter" else "",
            "{{kind}}": kind,
            "{{pdf}}": pdf_name,
            "{{author}}": html.escape(meta.get("author", "")),
        }
        for k, v in rep.items():
            s = s.replace(k, v)
        (WEB_OUT / fname).write_text(s, encoding="utf-8")

    for i, (ch, chunk) in enumerate(zip(chapters, chunks)):
        body = render(chunk)
        if ch.get("number"):
            body = re.sub(r"(<h1[^>]*>)", rf'<p class="chapter-label">Kapitel {ch["number"]}</p>\1', body, count=1)
        prev = toc[i - 1] if i > 0 else None
        nxt = toc[i + 1] if i + 1 < len(toc) else None
        page(page_name(ch["id"]), ch["title"], f'<article class="chapter" id="top">{body}</article>', ch["id"], prev, nxt)

    # landing page
    toc_html = ['<ol class="index-toc">']
    for c in toc:
        num = f'<span class="num">{c["num"]}</span>' if c["num"] else '<span class="num"></span>'
        toc_html.append(f'<li><a href="{page_name(c["id"])}">{num}<span>{html.escape(c["title"])}</span></a>')
        if c["sections"]:
            toc_html.append('<ol>' + "".join(
                f'<li><a href="{page_name(c["id"])}#{s["id"]}">{html.escape(s["title"])}</a></li>' for s in c["sections"]) + "</ol>")
        toc_html.append("</li>")
    toc_html.append("</ol>")
    pdf_link = f'<a class="button" href="{pdf_name}" download>PDF herunterladen</a>' if pdf_name else ""
    start = toc[0] if toc else None
    start_link = f'<a class="button primary" href="{page_name(start["id"])}">Lesen</a>' if start else ""
    landing = f"""<section class="cover">
<p class="cover-kicker">Nachschlagewerk</p>
<h1 class="cover-title">{html.escape(title)}</h1>
<div class="cover-rule"></div>
<p class="cover-subtitle">{html.escape(meta.get('subtitle', ''))}</p>
<p class="cover-author">{html.escape(meta.get('author', ''))}</p>
<p class="cover-actions">{start_link}{pdf_link}</p>
</section>
<section class="index-contents"><h2>Inhalt</h2>{''.join(toc_html)}</section>
<p class="disclaimer">{html.escape(meta.get('disclaimer', ''))}</p>"""
    page("index.html", title, landing, "", kind="index")

    # assets
    for f in ("style.css", "app.js"):
        shutil.copy2(WEB_SRC / f, WEB_OUT / "assets" / f)
    for f in (ROOT / "fonts" / "web").glob("*.woff2"):
        shutil.copy2(f, WEB_OUT / "assets" / "fonts" / f.name)
    for f in (ROOT / "fonts").glob("LICENSE-*"):
        shutil.copy2(f, WEB_OUT / "assets" / "fonts" / f.name)
    (WEB_OUT / "assets" / "search-index.js").write_text(
        "window.BOOK_SEARCH=" + json.dumps(search, ensure_ascii=False) + ";\n"
        "window.BOOK_REFS=" + json.dumps(refs, ensure_ascii=False) + ";\n", encoding="utf-8")
    if pdf and pdf.exists():
        shutil.copy2(pdf, WEB_OUT / pdf.name)
    (BUILD / "web-chunk.json").unlink(missing_ok=True)
    n = len(list(WEB_OUT.glob("*.html")))
    print(f"  build/web/ ({n} pages, {len(search)} search entries, {len(refs)} references)")


# --------------------------------------------------------------------------- previews

def previews(typst: str, typ: Path) -> None:
    step("Preview PNGs")
    out = BUILD / "preview"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.png"):
        f.unlink()
    res = run([typst, "eval", "--root", str(ROOT), "--font-path", str(ROOT / "fonts"), "--in", str(typ),
               "query(<pagemark>).map(it => it.value)"])
    marks = json.loads(res.out)
    first: dict[str, int] = {"cover": 1, "toc": 3}
    chapters = [m["page"] for m in marks if m["kind"] == "chapter"]
    for m in marks:
        if m["kind"] != "chapter":
            first.setdefault(m["kind"], m["page"])
    if len(chapters) > 1:
        first["chapter"] = chapters[1]          # first numbered chapter (00 is the foreword)
        first["text"] = chapters[1] + 1
    if chapters:
        first["bibliography"] = chapters[-1]
    for name, pg in sorted(first.items(), key=lambda kv: kv[1]):
        run([typst, "compile", "--root", str(ROOT), "--font-path", str(ROOT / "fonts"), "--format", "png",
             "--ppi", "110", "--pages", str(pg), str(typ), str(out / f"pdf-{name}-p{pg}.png")])
    print(f"  {len(first)} PDF pages → build/preview/")

    browser = find_tool("browser")
    headless = "--headless" if "headless-shell" in browser else "--headless=new"
    chapter_pages = sorted(p.name for p in WEB_OUT.glob("*.html") if p.name != "index.html")
    target = next((p for p in chapter_pages if "lernmethoden" in p), chapter_pages[0] if chapter_pages else "index.html")
    vorlage = next((p for p in chapter_pages if "vorlagen" in p), target)
    shots = [("web-index", "index.html", "1280,900", "light"),
             ("web-chapter", target, "1280,900", "light"),
             ("web-chapter-dark", target, "1280,900", "dark"),
             ("web-mobile", target, "390,844", "light"),
             ("web-vorlagen", vorlage, "1280,900", "light")]
    for name, page, size, theme in shots:
        url = (WEB_OUT / page).as_uri() + f"?theme={theme}"
        subprocess.run([browser, headless, "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={size}", f"--screenshot={out / (name + '.png')}", url],
                       capture_output=True, timeout=90)
    print("  web screenshots → build/preview/")


# --------------------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-a4", action="store_true", help="skip the A4 PDF (built by default for printing the templates)")
    ap.add_argument("--preview", action="store_true", help="render preview PNGs into build/preview/")
    ap.add_argument("--fixtures", action="store_true", help="use build/test/NN-*.md for missing chapters")
    ap.add_argument("--no-charts", action="store_true")
    ap.add_argument("--pdf-only", action="store_true")
    ap.add_argument("--web-only", action="store_true")
    ap.add_argument("--strict", action="store_true", help="exit with an error if there were warnings")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    pandoc, typst = find_tool("pandoc"), find_tool("typst")
    BUILD.mkdir(exist_ok=True)
    if not a.no_charts:
        build_charts()
    files = chapter_files(a.fixtures)
    keys = bib_keys()
    table_md = merge_techniques(files, keys)
    md, chapters = assemble(files, table_md)
    doc = pandoc_json(pandoc, BUILD / "book.md")
    doc = prepare_ast(doc, chapters)
    check_back_cover(doc)
    meta_src = (ROOT / "metadata.yaml").read_text(encoding="utf-8")
    meta = {}
    for k in ("title", "subtitle", "author", "disclaimer"):
        m = re.search(rf"^{k}:\s*(>-\s*\n((?:\s+.*\n?)+)|(.*))$", meta_src, re.M)
        if m:
            meta[k] = re.sub(r"\s+", " ", (m.group(2) or m.group(3) or "")).strip().strip('"')

    pdf = None
    if not a.web_only:
        pdfs = build_pdf(pandoc, typst, doc, meta.get("title", ""), meta.get("author", ""), not a.no_a4)
        pdf = pdfs[0]
    elif (BUILD / "lernen-lernen.pdf").exists():
        pdf = BUILD / "lernen-lernen.pdf"
    if not a.pdf_only:
        build_web(pandoc, doc, chapters, meta, pdf)
    if a.preview and not a.web_only and not a.pdf_only:
        previews(typst, BUILD / "lernen-lernen.typ")

    print()
    if WARNINGS:
        print(f"Done with {len(WARNINGS)} warning(s).")
        if a.strict:
            sys.exit(1)
    else:
        print("Done, no warnings.")


if __name__ == "__main__":
    main()
