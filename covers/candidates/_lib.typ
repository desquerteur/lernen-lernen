// Shared pieces for the cover candidates (covers/candidates/NN-*.typ).
// Each candidate builds three panels – front, back, spine – and calls emit(),
// which outputs four pages: front, back, spine, flat wrap (back | spine | front).
// Rendered by covers/candidates/render.py with typst (fonts from /fonts).

#let W = 170mm
#let H = 240mm
#let S = 7.1mm   // 130 pages: 65 sheets x 0.1 mm + 2 x 0.3 mm board (tools/render_flipbook.py)

#let title = "Lernen lernen"
#let subtitle = "Ein Nachschlagewerk für Schüler:innen – mit Methoden, Studien und Vorlagen"
#let author = "desquerteur"
#let kicker = "Lernen · Schlaf · Zeit"
#let version = "v1.0 · Stand: 4. Dezember 2026 · f954c25"
#let url = "github.com/desquerteur/lernen-lernen"

#let sans = "Source Sans 3"
#let serif = "Source Serif 4 SmText"
#let ink = rgb("#1d2330")
#let muted = rgb("#6b7280")
#let rule-dark = rgb("#9aa1ad")
#let accent = rgb("#1f6feb")
#let violet = rgb("#7048e8")
#let green = rgb("#2f8a5f")
#let orange = rgb("#e8833a")

#let lead = [Ich bin im ersten Jahr einer HTL, schlafe mehr als die meisten und hatte keine Ahnung, wie man richtig lernt. Also habe ich nachgelesen – in Studien, nicht in Ratgebern.]
#let blurb = [Dieses Buch ist das Ergebnis: ein Nachschlagewerk für Schüler:innen, das du nicht einmal liest, sondern immer wieder aufschlägst. Lernmethoden, Schlaf, die Busfahrt und deine Zeit – jede Aussage mit Quelle.]
#let facts = (
  ("64", "Techniken in einer Nachschlagetabelle – was wirkt, wie gut belegt"),
  ("13", "Diagramme aus echten Studiendaten"),
  ("10", "Vorlagen zum Ausfüllen: Wochenplan, Lern- und Schlafplan, Methoden-Log"),
  ("124", "Quellen, jede nachprüfbar"),
)

#let panel(fill: white, body) = box(width: W, height: H, fill: fill, clip: true, body)

// Standard back cover; colours per concept.
#let back-standard(bg: white, fg: ink, fg2: muted, acc: accent, rule: rule-dark, frame: true, lead-size: 14pt, lead-font: serif) = panel(fill: bg)[
  #set text(font: serif, fill: fg, size: 10pt, lang: "de")
  #block(width: 100%, height: 100%, inset: (x: 20mm, top: 30mm, bottom: 22mm))[
    #if frame {
      block(width: 100%, line(length: 100%, stroke: 0.6pt + rule))
      v(14mm)
    }
    #text(font: sans, size: 10pt, weight: "semibold", fill: acc, tracking: 0.2em, upper(kicker))
    #v(5mm)
    #block(width: 92%, text(font: lead-font, size: lead-size, hyphenate: false, lead))
    #v(6mm)
    #block(width: 92%)[
      #set par(justify: false, leading: 0.7em, spacing: 0.9em)
      #set text(size: 10.5pt)
      #blurb
    ]
    #v(8mm)
    #block(line(length: 26mm, stroke: 3pt + acc))
    #v(5mm)
    #set text(font: sans, size: 10pt)
    #set par(leading: 0.55em, spacing: 0.75em)
    #grid(columns: (auto, 1fr), column-gutter: 4mm, row-gutter: 2.6mm,
      ..facts.map(f => (text(weight: "bold", fill: acc, f.at(0)), f.at(1))).flatten()
    )
    #v(1fr)
    #grid(columns: (1fr, auto), align: (left + bottom, right + bottom),
      text(font: sans, size: 12pt, weight: "semibold", fill: fg)[#author],
      text(font: sans, size: 8pt, fill: fg2)[Kostenlos als PDF · #url \ #version],
    )
    #v(3mm)
    #if frame { block(width: 100%, line(length: 100%, stroke: 0.6pt + rule)) }
  ]
]

// Standard spine: title left, hairline, author right; text runs top to bottom (as on the site).
#let spine-standard(bg: white, fg: ink, acc: accent, rule: rule-dark, edge: true, title-font: sans) = box(width: S, height: H, fill: bg, clip: true)[
  #if edge { place(top + left, block(width: 100%, height: 100%, stroke: (x: 0.4pt + rule))) }
  #place(center + horizon, rotate(90deg, reflow: true,
    box(width: H - 20mm, height: S)[
      #set align(horizon)
      #grid(columns: (auto, 1fr, auto), align: (left + horizon, center + horizon, right + horizon),
        text(font: title-font, size: 11pt, weight: "bold", fill: fg)[#title],
        box(width: 100%, inset: (x: 5mm), line(length: 100%, stroke: 0.4pt + rule)),
        text(font: sans, size: 8.5pt, weight: "semibold", fill: acc, tracking: 0.08em)[#author],
      )
    ]
  ))
]

#let emit(front, back, spine) = {
  set page(margin: 0mm)
  set text(lang: "de")
  page(width: W, height: H, front)
  page(width: W, height: H, back)
  page(width: S, height: H, spine)
  page(width: 2 * W + S, height: H, stack(dir: ltr, back, spine, front))
}
