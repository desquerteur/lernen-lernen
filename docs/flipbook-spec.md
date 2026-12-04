# 3D book on the website – spec

Noriel, 2026-12-04 18:20: no separate reader page. One short section on the website with the
finished book as a **3D book**: turn pages back and forth by swiping (touch), arrow buttons or
arrow keys, like holding the printed book. Pages come from the final PDF; it looks like a real
book (cover, spine, page-turn animation) and stays fast on mobile. Preview first, live only after
the check.

## Assets (built here, copied into the site)

`py -3 -I tools/render_flipbook.py` renders `build/release/lernen-lernen-v1.0.pdf` into
`build/flipbook/` (≈ 32 MB, 3 × 131 WebP files + manifest). Nothing else is needed at runtime.

| File | What |
|---|---|
| `manifest.json` | everything the component needs – read it, don't hard-code numbers |
| `pages/{w}/p{nnn}.webp` | PDF page `nnn` (001–130), widths 480 / 720 / 1200 px, aspect 170:240 |
| `extras/{w}/back.webp` | back cover (typographic, not in the PDF) |
| `extras/spine.webp` | spine, 1200 px high, text runs top to bottom |

Size per page: 480 ≈ 39 KB (placeholder while flipping fast), 720 ≈ 72 KB (phone, 1× spread),
1200 ≈ 136 KB (hi-dpi spread and zoom).

`manifest.json` fields: `pageCount` 130, `pageSizeMm` [170, 240], `aspect`, `spineMm` 7.1,
`widths`, `page` / `backCover` / `spine` path patterns, `firstPageIsCover` true,
`pdf.url` (GitHub release asset), `repo`, `chapters` [{title, page}] (PDF page numbers, for a
jump menu), `pages` [{n, label, blank}] – `label` is the printed page number (null on cover,
imprint and contents), use it in the page indicator.

## Book model

- Page 1 is the front cover. It sits on a board; the inside of the board shows page 2 (the
  imprint), so the first open spread is (2|3) and every spread keeps even left, odd right.
- Then come the leaves: (4|5) … (128|129). Page 130 is the last left page. Opposite it,
  the inside of the back board is plain paper, and its outside shows `back.webp`.
  (Changed 2026-12-04 with the site implementation: a blank inside cover would have shifted
  every spread to odd-left.)
- Spread k shows left = even page, right = odd page, as in print.
- Closed (start): front cover facing the viewer, book slightly tilted (e.g. rotateX 8–12°,
  rotateY −15…−20°), soft shadow underneath, spine visible on the left edge. The first turn opens
  the book, animating to a flat (nearly frontal) open spread centred in the section.
- Thickness: `spineMm` scaled to the page width (7.1 / 170 of the page width). Page-block edges
  are drawn as thin striped strips: the left stack grows and the right stack shrinks as you read.
- At the end the book closes on the back cover. Going back from there reopens it.

## Page turn

- CSS 3D only: `perspective`, `transform-style: preserve-3d`, `rotateY` around the spine,
  `backface-visibility: hidden` (plus `-webkit-` for Safari). No WebGL/three.js and no new heavy
  dependency. `motion` is already in the site and may be used for springs.
- Turn about 550–650 ms. A shading gradient on the turning leaf darkens towards 90°, and the
  page underneath gets a moving cast shadow. That is enough of a "curl" look. Only `transform`
  and `opacity` are animated; `will-change` goes on the turning leaf only.
- Drag/swipe: pointer events. The leaf angle follows the finger horizontally. On release, the
  turn completes if past ⅓ of the width or flicked fast, otherwise it springs back.
  `touch-action: pan-y` on the book so vertical page scroll still works on phones.
- Rapid input (holding the arrow key, many taps): queue the turns at a faster speed. Never
  block the input.
- `prefers-reduced-motion`: crossfade the spread, no rotation.

## Controls and accessibility

- Prev/next buttons (≥ 44 px tap targets) beside or under the book, and click/tap on the outer
  page edge.
- Arrow keys ← → when the book has focus or the section is in view. Also Home and End.
- Page indicator: "Seite 36–37 · 40/130" using `label`. Use "Umschlag" for the covers.
- Chapter jump: a compact select built from `chapters`.
- Zoom: a button, or a double-tap on a page, opens the current page(s) in a dialog with the 1200
  image. Native pinch-zoom and scroll work there. Esc or the close button returns.
- Links in the section: "PDF herunterladen" (`pdf.url`) and "Quellcode auf GitHub" (`repo`).
- `role="region"` with `aria-roledescription="Buch"` and `aria-label="Lernen lernen – Buch zum
  Durchblättern"`. Each image's alt is "Seite 36". An `aria-live="polite"` line announces the
  page. The PDF link is the accessible full-text alternative; say that in one short line.

## Mobile and performance

- Container width ≥ 900 px: two-page spread. Below that: single-page mode. One page fills the
  width (max height about 78svh), and the turn swings it around the left (spine) edge. Spine and
  edges stay visible as a thin strip.
- The island loads `client:visible`. Before the section is near the viewport, nothing loads.
  Then only the cover (720 or 1200 by `srcset`/`sizes`) and the next leaf load.
- Keep only the current leaf ±2 in the DOM. The rest are represented by the edge strips. Preload
  the next and previous leaf. While flipping fast, show 480 first and swap to the sharp image.
- Reserve the aspect-ratio box, so there is no layout shift.
- Budget: the component's own JS ≤ 15 KB gzip. The section adds ≤ 150 KB before the first
  interaction. Turning runs at 60 fps on a mid-range phone (Chrome DevTools: 4× CPU, Slow 4G).
  The page's Lighthouse mobile performance drops by no more than 3 points.
- Serve the assets from a versioned path, e.g. `/lernen-lernen/book/v1.0/…`, with
  `Cache-Control: public, max-age=31536000, immutable`.
- The site's dark mode does not change the book: paper stays white. Only the surroundings follow
  the theme.

## Removing the reader page

- Delete the `/lernen-lernen/` web book bundle and its Writing card. The section takes the
  card's place.
- `_redirects`: send `/lernen-lernen/*` to the section with 301. `/lernen-lernen/lernen-lernen.pdf`
  goes 301 to `pdf.url`, so old links keep working.
- No images other than the book pages, back cover and spine. No illustrations and no icons
  beyond plain UI glyphs.

## Done when

The preview deploy is ready and checked:
- Screenshots:
  - desktop, book closed
  - desktop, open spread
  - desktop, mid-turn
  - mobile (390 px), single page
  - zoom dialog
  - the section in dark mode
- Swipe has been tested in device mode.
- Keyboard and buttons work.
- The old URLs redirect.
- The bytes loaded before the first interaction are measured.
- Lint, typecheck, tests and build all pass.

Production stays unchanged until approved.
