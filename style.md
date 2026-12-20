# style.md – design of "Lernen lernen"

Single source of truth for colours, fonts, sizes and spacing. Change a value here first, then in the file named next to it:
PDF → `templates/lib.typ`, web → `web/style.css`, charts → `charts/style.py`.

Interior: data charts and one functional QR code only. No illustrations, icons, emoji or photos. The author-approved cover uses an abstract orbit drawn as vectors. The interior accent is blue; the four callout colours are used only for callouts.

## Colours

| Token | Light (PDF + web) | Dark (web only) | Used for |
|---|---|---|---|
| `ink` | `#1d2330` | `#e6e8ec` | body text, headings, table rules |
| `muted` | `#6b7280` | `#9ba3af` | captions, running header, page numbers, secondary text |
| `rule` | `#d9dde3` | `#2c323d` | hairlines, table row lines, borders |
| `rule-dark` | `#9aa1ad` | `#4a5260` | template grid lines, writing lines |
| `zebra` | `#f5f6f8` | `#1b2029` | table header fill, alternate rows |
| `paper` | `#ffffff` | `#12161d` | page background |
| `surface` (web) | `#fafbfc` | `#171b23` | sidebar, search field |
| `accent` | `#1f6feb` | `#6ea8ff` | chapter label, section numbers, links, rules, stars |
| `accent-ink` (web) | `#1858c4` | `#8dbbff` | link text (higher contrast than accent) |

### Callout boxes

| Div | Title | Colour (light / dark) | Fill (light / dark) |
|---|---|---|---|
| `::: kurz` | AUF EINEN BLICK | `#1f6feb` / `#6ea8ff` | `#eef4ff` / `#16243a` |
| `::: probieren` | PROBIER'S AUS | `#2f8a5f` / `#5cc495` | `#ecf7f1` / `#142a21` |
| `::: studie` | WAS DIE FORSCHUNG SAGT | `#7048e8` / `#a993ff` | `#f3f0ff` / `#211b38` |
| `::: achtung` | ACHTUNG | `#c2410c` / `#f08a57` | `#fdf1ea` / `#2e1c13` |

Box: 2.5 pt (PDF) / 3 px (web) left border in the colour, fill, right corners rounded 3–4 pt, inset 9–12 pt. Title: Source Sans 3 Bold 7.5 pt, uppercase, tracking 0.09 em, in the colour. Body: 93 % of the text size, ragged right.

### Charts (`charts/style.py`)

| Name | Hex | Meaning |
|---|---|---|
| accent | `#1f6feb` | main series |
| accent2 | `#e8833a` | comparison series |
| accent3 | `#2f9e6b` | positive / good |
| 4th series | `#8b5cf6` | |
| muted | `#6b7280` | 5th series, axes, source note |
| grid | `#e5e7eb` | grid lines |
| warn | `#c2410c` | warnings |

Charts always have a white background; in the web dark mode they sit on a white card with 0.5 rem padding.

### Reader feedback

The unnumbered feedback page goes immediately before the worksheets, with the same chapter heading and body styles. The last block centres a 48 mm square QR code above its clickable short URL, using normal paragraph spacing. On narrow screens the code scales down to the text width. Preserve solid black modules and a white background including a four-module quiet zone in both colour schemes and in print. No caption, figure number, or chart styling.

The single Google Forms autolink in `book/feedback.md` supplies both links and the encoded value. Each build regenerates `build/feedback.svg` locally with PyMuPDF, including builds that skip charts. Check the URL by decoding both final PDFs, the web SVG and all three rendered flipbook sizes before release: `py -3 -I tools/check_feedback_qr.py --web build/web --flipbook build/flipbook`. Check the web and flipbook outputs separately if they live in different builds.

## Fonts

All fonts are bundled in `fonts/` (SIL Open Font License, licence files next to them). Nothing depends on system fonts.

| Role | PDF | Web |
|---|---|---|
| Body | Source Serif 4 **SmText** (optical size for 9–11 pt), Regular/Italic/Bold/BoldItalic | Source Serif 4 (text size), same styles, `fonts/web/*.woff2` |
| Headings, labels, tables, captions, UI | Source Sans 3 Regular/Semibold/Bold | Source Sans 3 |
| Code (rare) | DejaVu Sans Mono (built into Typst) | system monospace |
| Evidence stars | drawn as Typst polygons (body fonts have no ★) | Unicode ★ ☆ in the accent colour |

## Sizes

| Element | PDF 17×24 cm | PDF A4 | Web |
|---|---|---|---|
| Body | 10 pt, leading 0.62 em, paragraph gap 0.95 em, justified, hyphenated (de) | 10.5 pt | 1.125 rem (18 px), line height 1.65, ragged right, hyphens auto |
| Chapter label ("KAPITEL 3") | Sans Semibold 9 pt, tracking 0.14 em, accent | same | 0.85 rem |
| Chapter title (h1) | Sans Bold 25 pt + 16 mm × 2.2 pt accent rule | same | clamp(2 rem, 4.5 vw, 2.6 rem) + 3.5 rem × 4 px rule |
| Section (h2) | Sans Semibold 14 pt, number in accent | same | 1.55 rem |
| Subsection (h3) | Sans Semibold 11 pt, unnumbered | same | 1.2 rem |
| h4 | Sans Semibold Italic 10 pt | same | 1.05 rem |
| Captions | 8.5 pt muted, "Abbildung 3.1:" in Sans Semibold ink | same | 0.9 rem |
| Tables | 8.6 pt, header Sans Semibold | same | 0.92 rem Sans |
| Running header | Sans 7.8 pt muted: chapter number (accent) + title · book title right, hairline below | same | – |
| Page number | Sans 8 pt muted, centred in the footer | same | – |
| Cover title | Sans Bold 50 pt / -0.035 em; kicker Sans Semibold 9 pt / 0.13 em; Sans deck 13 pt | scaled from 17×24 master | clamp(2.8 rem, 8 vw, 4.4 rem) |

## Page and layout

| | 17×24 cm (default) | A4 |
|---|---|---|
| Page | 170 × 240 mm | 210 × 297 mm |
| Margins | 20 mm left/right, 24 mm top, 22 mm bottom | 28 / 28 / 28 / 26 mm |
| Text width | 130 mm (≈ 75 characters) | 154 mm |

Why 17×24: a common nonfiction book format, and on screens it is close to a tablet's aspect ratio. The A4 file is for printing at home, especially the templates at the end of the book.

Web: sticky top bar 3.5 rem; sidebar 18 rem (off-canvas below 64 rem viewport width); text column max 40 rem; content padding 2.5 rem/2 rem (1.75 rem/1.15 rem on mobile).

## Structure in the PDF

1. Cover ("Nachtorbit", Code 03+04 approved 6 Dec 2026) – dark orbit front, light back, one wavy vector cut behind all type. The original German back-cover text and four facts are unchanged. Display the build version on the imprint and in the flipbook manifest.
2. Imprint – title, disclaimer, colophon, rights, version (from `metadata.yaml`).
3. Contents – chapters (Sans Semibold) and sections (depth 2) with dot leaders.
4. Main matter – page numbers restart at 1. Every chapter starts on a new page (opener with label, title and rule, no running header on that page).
5. Chapters `00-*` (foreword) and `99-*` (bibliography) are unnumbered. Chapters 1–9 are numbered, sections `N.M`, figures `Abbildung N.M` (counted per chapter).

## Nachtorbit cover

The 347.1 × 240 mm trim-only master uses a 170 mm back, 7.1 mm reference spine and 170 mm front. The PDF, flat proof and rendered 3D assets all use `templates/cover.typ`; A4 scales the front master, and the flipbook scales only the spine width when page count changes. The single SVG cut is cropped at the physical panel seams, so it remains aligned from panel to panel. All text is drawn above the vector, never clipped by the cut. The cut stays within x 154–187 mm and clears both spine text zones.

- Front: navy `#202a44`, ivory `#f2ebdf`, gold `#edd596`, and orbit/rules `#7180a3`. Content rail 19 mm, title y 45 mm, subtitle y 71 mm, 132 × 103 mm orbit at y 93 mm, author y 217 mm.
- Back: pale `#e7e9ed`, ink `#262c3b`, blue `#3f5295`, rule `#8d97b0`. Rail x 19 mm, kicker at y 40 mm, body Serif 14/10.5 pt, facts Sans 10 pt, author at y 210 mm.
- Spine: the wave crosses only the middle; the 10 pt title and 8 pt author remain ivory on navy, with 20 mm end clearance. The orbit is symbolic, not a data chart. The flat proof has no production bleed or printer-confirmed spine.

## Tables

- Normal tables: rules above and below the table in ink 0.8 pt, header in Sans Semibold, zebra rows, no vertical lines, cells left-aligned unless the Markdown says otherwise.
- Lookup table (`::: technik`, generated): 7.8 pt, rows at least 0.85 cm, a hairline under each row, columns Technik 30 % · Wofür 30 % · Evidenz 11 % · Aufwand 12 % · Mein Ergebnis 19 % (empty, for writing).
- Templates (`::: vorlage`): each one starts on a new page. Full grid in `rule-dark` 0.5 pt, body rows at least 9.5 mm on A4 or 8 mm at 170 × 240 mm (5 pt horizontal cell padding, 6 pt vertical on A4 and 4 pt vertical at reading size); time inventory split at 14:30, the header row filled in zebra, ragged-right text. Writing lines (`::: {.linien n=8}`) are 0.85 cm apart. The partner worksheet prints single-sided: keep the new question above the fold and all practice notes and answers below it on the same sheet.

## Web specifics

- Light/dark follows the system; the "Hell/Dunkel" button overrides it (stored in `localStorage` `ll-theme`, `?theme=light|dark` in the URL forces it).
- Print CSS: A4, 18/16 mm margins, the navigation is hidden, every `.vorlage` starts on a new page. "Nur diese Vorlage drucken" prints one template.
- Focus ring: 2 px accent outline. Search results: 32 rem wide, hits highlighted with a 22 % accent background.
