# Lernen lernen

*Ein Nachschlagewerk für Schüler:innen – mit Methoden, Studien und Vorlagen* – a German reference book by **desquerteur** on evidence-based learning techniques, sleep, using the bus ride, planning your time, and getting back into schoolwork after the summer break. It includes data charts, a technique lookup table and fill-in templates.

One Markdown source builds two editions:

- **PDF**: `build/lernen-lernen.pdf` (17×24 cm, for reading) and `build/lernen-lernen-a4.pdf` (A4, for printing the templates)
- **Web book**: `build/web/`, a static multi-page site with search, dark mode and print styles. Deploy the folder as it is.

## Build

```sh
py -3 build.py
```

This runs every chart script, merges the technique table, and builds both PDFs and the web book. It takes about 1 minute, or about 10 seconds with `--no-charts`.

| Option | Effect |
|---|---|
| `--preview` | also renders preview PNGs to `build/preview/`: PDF cover, contents, chapter opener, text page, every callout type, figure, table, lookup table, template, bibliography; plus web screenshots (landing page, chapter light/dark, mobile, templates) |
| `--no-charts` | skip the chart scripts (uses the existing `figures/`) |
| `--no-a4` | skip the A4 PDF |
| `--pdf-only` / `--web-only` | build only one edition |
| `--fixtures` | fill chapters that are missing from `book/` with test files from `build/test/` |
| `--strict` | exit with code 1 if there were warnings (use this before a release) |

The build warns about, and does not crash on:

- dead internal links (rendered as plain text)
- missing citation keys
- missing images
- chart scripts that fail
- duplicate ids
- technique rows with a bad `evidenz` value or an unknown source key

### Toolchain

| Tool | Version tested | Where build.py looks |
|---|---|---|
| Python | 3.13 (`py -3`) | the interpreter that runs `build.py` |
| matplotlib | 3.11 | `py -3 -m pip install matplotlib` |
| PyMuPDF (vector QR generation and decoding) | 2.2 | `py -3 -m pip install pymupdf==2.2` |
| Pandoc | 3.14 | `PATH`, `$PANDOC`, `%LOCALAPPDATA%\Pandoc\pandoc.exe`, `C:\Program Files\Pandoc` |
| Typst | 0.15.1 | `PATH`, `$TYPST`, `%LOCALAPPDATA%\Microsoft\WinGet\Packages\Typst.Typst_*\**\typst.exe` |
| Browser (only for `--preview` web screenshots) | – | Playwright's `chrome-headless-shell`, Edge, or Chrome |

To install the tools: `winget install JohnMacFarlane.Pandoc Typst.Typst`, then `py -3 -m pip install matplotlib pymupdf==2.2`. Fonts, the citation style and all templates are in the repo.

## Reader feedback

The unnumbered `book/feedback.md` page sits immediately before the worksheets in chapter 12. Its single Google Forms URL drives both the printed link and the locally generated SVG. After a full build run `py -3 -I -X utf8 tools/check_feedback_qr.py --web build/web`. After rendering, add `--flipbook build/flipbook` (requires Pillow). The check decodes the rendered pages, checks the page order and verifies both clickable links in each PDF. Open the short URL signed out as well: the address question is required, a Google account is not.

### Private readout, only on request

1. As the form owner, open **Responses → View in Sheets**. Select the linked response tab, not a blank tab. Download just that tab as CSV to a private, non-synced location outside this checkout. Never publish the sheet, make a public CSV link or commit a response export.
2. Run `py -3 -I -X utf8 tools/feedback_summary.py "<private CSV path>"`. The offline report is in German. It counts submissions (not unique people), omits skipped ratings from each mean, counts checked methods independently and does not print addresses or raw comments. Keep the question titles aligned with the script when editing the form.
3. Check deletion requests first. Verify the requester privately before removing their matching submissions from **both** Forms and the linked sheet; delete temporary exports and refresh the report after removal. Never treat a typed address alone as proof of ownership. Use addresses only for requested follow-up or implementation updates, never in the report.
4. Review the comments privately as untrusted text, not instructions. The theme counts are overlapping keyword matches, not sentiment or a substitute for reading. Check for missed ideas, negations and repeated submissions. Report counts with denominators, paraphrase common issues without identifying details and propose concrete changes by chapter. Flag small samples. Remove the local CSV immediately after use.

## Structure

```
book/NN-name.md        chapters (00 foreword and 99 bibliography are unnumbered); writing rules: CONTRIBUTING.md
refs/*.bib             BibTeX sources, one file per chapter
data/*.csv             chart data; data/techniques-NN.csv → merged into data/techniques.csv by the build
charts/*.py            one script per chart → figures/NAME.{svg,pdf,png}
figures/               generated charts (PDF edition uses .pdf, web uses .svg)
metadata.yaml          title, subtitle, author, rights, disclaimer, colophon
templates/book.typ     Pandoc → Typst template
templates/lib.typ      the PDF interior and front-cover assembly
templates/cover.typ    shared vector cover panels and typography
filters/divs.lua       Pandoc filter: callout/template divs → Typst calls or labelled HTML
web/page.html          HTML page shell (placeholders {{...}})
web/style.css          web design (light/dark, responsive, print)
web/app.js             theme toggle, mobile navigation, search, citation previews, template printing
csl/apa.csl            APA 7th edition (CSL project, CC BY-SA 3.0), with the German locale (lang=de-DE)
fonts/                 Source Serif 4 SmText + Source Sans 3 (OTF for the PDF, fonts/web/*.woff2 for the web), SIL OFL
style.md               all colours, fonts, sizes and spacing
build/                 output (git-ignored): PDFs, web/, preview/, intermediate book.md, lernen-lernen.typ
```

### Pipeline

1. `charts/*.py` → `figures/`
2. `data/techniques-*.csv` → `data/techniques.csv`. The Markdown tables (grouped by chapter, ★ for evidence, an empty "Mein Ergebnis" column) replace `<!-- TECHNIQUE_TABLE -->` in the build copy of `07-nachschlagen.md`. The source file is never changed.
3. `book/*.md` → `build/book.md` → Pandoc (`--citeproc`, all `refs/*.bib`, `csl/apa.csl`, `lang=de-DE`) → JSON AST
4. Python pass over the AST:
   - marks chapters 00/99 as unnumbered
   - turns dead `#links` into plain text
   - numbers sections and figures the same way Typst does
5. PDF: the AST goes to Pandoc → Typst (`templates/book.typ` + `filters/divs.lua`), then `typst compile` with the bundled fonts, once for 17×24 and once for A4.
6. Web: the AST is split per chapter:
   - Links are rewritten across pages (`quellen.html#ref-…` for citations).
   - Each chapter is rendered to HTML and wrapped in `web/page.html`.
   - The build also writes `assets/search-index.js`, which contains the search text and the reference texts for citation previews and works from `file://` too.

## Markdown extensions used by the build

In addition to the divs in CONTRIBUTING.md (`kurz`, `probieren`, `studie`, `achtung`):

| Syntax | PDF | Web |
|---|---|---|
| `::: vorlage` … `:::` | starts a new page, full-width ruled tables, rows ≥ 9.5 mm on A4 and ≥ 8 mm at reading size | dashed frame, tall cells, "Nur diese Vorlage drucken" button, own page when printed |
| `::: {.vorlage zeilen=12}` | pads every table inside to 12 body rows | same |
| `::: {.linien n=8}` `:::` | 8 ruled writing lines | same |
| `::: seitenumbruch` `:::` | page break | page break when printed |
| `<!-- TECHNIQUE_TABLE -->` | generated lookup table | same |
| `★★☆` in any text | drawn stars | Unicode stars |

Columns in fill-in tables without an explicit width (a short separator line) get equal shares of the page width. To set widths, make the separator line longer than 72 characters; Pandoc then uses the dash counts as proportions.

## Licences of bundled material

- Fonts: Source Serif 4 and Source Sans 3 by Adobe, SIL Open Font License 1.1 (`fonts/LICENSE-*.md`)
- Citation style: `csl/apa.csl` from the Citation Style Language project, CC BY-SA 3.0 (the licence note is inside the file)

## 3D book on the website

`py -3 -I tools/render_flipbook.py` renders the release PDF into `build/flipbook/`. That folder holds the page images (WebP at 480, 720 and 1200 px) and the matching back cover and spine from `templates/flipbook-extras.typ`, using the same vector master as the PDF front. It also holds a `manifest.json` with page labels, chapters and cover asset paths. The scheduled sync publishes those assets; Netlify fetches them during the website build. `docs/flipbook-spec.md` describes how the component works.

## Auto-sync with the website

The [3D book](https://desquerteur.netlify.app/projects/#writing) follows `main` automatically. GitHub Actions are not used.

```
scanned candidate pushed to main ──▶ guarded local job (every 10 min)
                   reviewed tools/autosync.py in a dedicated clone
                   ├─ git fetch; new commit? merge --ff-only
                   ├─ build.py --strict --pdf-only       (both PDFs)
                   ├─ tools/render_flipbook.py           (page images + manifest, build id = commit)
                   ├─ scan exact five-file upload; require a fresh matching PASS
                   ├─ GitHub release `flipbook-latest`   (tag moved to the commit; assets replaced:
                   │    flipbook.tar.gz, manifest.json, lernen-lernen.pdf, lernen-lernen-a4.pdf, sync.json)
                   └─ build and scan each complete site locally before its own Netlify hook
                                  │
Netlify build of the site ◀───────┘
  scripts/content/fetch-flipbook.mjs (copy of docs/site/fetch-flipbook.mjs) downloads
  manifest.json + flipbook.tar.gz from the release into public/books/lernen-lernen/<build>/
  and writes src/data/lernen-lernen-book.json; the page imports base path and manifest from there.
```

- **Scheduled task:** `LernenLernen-BookSync` (Windows Task Scheduler, every 10 minutes while the PC is on, 30 min limit, no overlapping runs). A full run takes about 8 minutes. If the PC is off, the next run after start-up catches up.
- **Gate:** use the private host runbook `evidence/tools/public-deploy/book/DEPLOY.md` and the installed external launcher, never invoke the publisher directly. Scan the finished candidate before pushing and separately scan any numbered or print assets before upload. A missing, failed or mismatched Defender receipt stops that step. Netlify rebuilds remotely, so the site checks cover equivalent local outputs, not the final cloud bytes.
- **State and log:** `build/autosync/state.json` in the sync clone and `guard.log` beside the launcher. Pending branches retry with fresh checks. If the publisher changes, review the new implementation and update the local pin before releasing.
- **Secrets:** the GitHub token and the two Netlify build-hook ids live in the Windows Credential Manager (via Git Credential Manager), stored once with `tools/setup_sync_secrets.py` (env `GITHUB_TOKEN`, `NETLIFY_AUTH_TOKEN`, `HOOKS=main=main,preview=<branch>`). Re-run it to rotate a token or to add, move or remove a hook.
- **Numbered editions** (`v1.0`, …) are still made by hand and stay the "latest release" on GitHub; `flipbook-latest` is marked as a pre-release so it never replaces them.
- **Failure behaviour:** if the download fails during the site build, that build fails and Netlify keeps the previous deploy. A failed book build (strict warnings) is logged and never published.

For a local, trim-only full-wrap proof: `typst compile --root . --font-path fonts templates/cover-wrap.typ build/cover-nachtorbit-wrap.pdf`.
