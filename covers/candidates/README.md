# Cover candidates

Ten cover concepts (front, back, spine) for Noriel to pick from, 5 Dec 2026. **He chose 03
Vergessenskurve** (5 Dec 2026, 18:36); its front lives in `templates/lib.typ` (cover page, `cover-chart`)
and its back/spine in `templates/flipbook-extras.typ`. The other nine stay here as sources only.

- `_lib.typ` – shared text (title, subtitle, author, blurb, facts from the back cover), colours, fonts,
  the standard back cover and spine, and `emit()` which outputs four pages: front, back, spine, wrap.
- `NN-<name>.typ` – one concept each. Sizes: 170 × 240 mm, spine 7.1 mm (130 pages, see
  `tools/render_flipbook.py`).
- `art/` – the two image-model pictures used by 09 (photo) and 10 (sketch). All text is set in Typst.
- `render.py` – renders every candidate to `out/` as PNG (150 ppi) plus `out/overview.png`.

```
py -3 -I -X utf8 covers/candidates/render.py
```

| # | Name | Idea |
|---|---|---|
| 01 | gross | purely typographic, the title fills the cover, second word in the accent blue |
| 02 | nachtblau | dark navy with a schematic retention curve (forgetting + spaced reviews) |
| 03 | vergessenskurve | light, the book's own Ebbinghaus / Murre & Dros chart as the hero |
| 04 | kariert | squared school-notebook paper, red margin, highlighter stroke, name/class line |
| 05 | bloecke | geometric colour bands, one per theme (Lernen, Schlaf, Zeit) |
| 06 | klassisch | classic textbook: cream paper, deep green, double frame, serif title |
| 07 | tabelle | the real technique table (data/techniques.csv) faint in the background, title on a panel |
| 08 | 24h | an example school day as a ring chart on a dark page |
| 09 | foto | photographic: a desk at night (image model), white title |
| 10 | skizze | hand-drawn notebook doodles (image model), title in the empty top |
