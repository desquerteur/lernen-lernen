// Back cover and spine for the 3D book on the website (not part of the PDF).
// Purely typographic, same tokens as the front cover in lib.typ (see style.md).
// Built by tools/render_flipbook.py: typst compile --format png --font-path fonts
// Page 1 = back cover (170 x 240 mm), page 2 = spine (spine-mm x 240 mm).

#let spine-mm = float(sys.inputs.at("spine-mm", default: "7.5"))
#let pages = sys.inputs.at("pages", default: "130")

#let ink = rgb("#1d2330")
#let muted = rgb("#6b7280")
#let rule-dark = rgb("#9aa1ad")
#let accent = rgb("#1f6feb")
#let sans = "Source Sans 3"
#let serif = "Source Serif 4 SmText"

#set text(lang: "de", font: serif, fill: ink, size: 10pt)

// ---------------- Back cover ----------------
#page(width: 170mm, height: 240mm, margin: (x: 20mm, top: 30mm, bottom: 22mm), fill: white)[
  #block(width: 100%, line(length: 100%, stroke: 0.6pt + rule-dark))
  #v(14mm)
  #text(font: sans, size: 10pt, weight: "semibold", fill: accent, tracking: 0.2em, upper("Lernen · Schlaf · Zeit"))
  #v(5mm)
  #block(width: 92%, text(font: serif, size: 14pt, fill: ink, hyphenate: false)[
    Ich bin im ersten Jahr einer HTL, schlafe mehr als die meisten und hatte
    keine Ahnung, wie man richtig lernt. Also habe ich nachgelesen – in Studien,
    nicht in Ratgebern.
  ])
  #v(6mm)
  #block(width: 92%)[
    #set par(justify: false, leading: 0.7em, spacing: 0.9em)
    #set text(size: 10.5pt)
    Dieses Buch ist das Ergebnis: ein Nachschlagewerk für Schüler:innen, das du
    nicht einmal liest, sondern immer wieder aufschlägst. Lernmethoden, Schlaf,
    die Busfahrt und deine Zeit – jede Aussage mit Quelle.
  ]
  #v(8mm)
  #block(line(length: 26mm, stroke: 3pt + accent))
  #v(5mm)
  #set text(font: sans, size: 10pt)
  #set par(leading: 0.55em, spacing: 0.75em)
  #grid(columns: (auto, 1fr), column-gutter: 4mm, row-gutter: 2.6mm,
    text(weight: "bold", fill: accent)[64], [Techniken in einer Nachschlagetabelle – was wirkt, wie gut belegt],
    text(weight: "bold", fill: accent)[13], [Diagramme aus echten Studiendaten],
    text(weight: "bold", fill: accent)[10], [Vorlagen zum Ausfüllen: Wochenplan, Lern- und Schlafplan, Methoden-Log],
    text(weight: "bold", fill: accent)[124], [Quellen, jede nachprüfbar],
  )
  #v(1fr)
  #grid(columns: (1fr, auto), align: (left + bottom, right + bottom),
    text(font: sans, size: 12pt, weight: "semibold", fill: ink)[desquerteur],
    text(font: sans, size: 8pt, fill: muted)[Kostenlos als PDF · github.com/desquerteur/lernen-lernen],
  )
  #v(3mm)
  #block(width: 100%, line(length: 100%, stroke: 0.6pt + rule-dark))
]

// ---------------- Spine ----------------
// Text runs top to bottom (German/European spines are often bottom-to-top;
// top-to-bottom reads correctly when the book lies face up, as on the site).
#page(width: spine-mm * 1mm, height: 240mm, margin: 0mm, fill: white)[
  #place(top + center, dy: 0mm, block(width: 100%, height: 100%, stroke: (x: 0.4pt + rule-dark)))
  #place(center + horizon, rotate(90deg, reflow: true,
    box(width: 200mm, height: spine-mm * 1mm, inset: (x: 10mm))[
      #set align(horizon)
      #grid(columns: (auto, 1fr, auto), align: (left + horizon, center + horizon, right + horizon),
        text(font: sans, size: 11pt, weight: "bold", fill: ink)[Lernen lernen],
        box(width: 100%, inset: (x: 5mm), line(length: 100%, stroke: 0.4pt + rule-dark)),
        text(font: sans, size: 8.5pt, weight: "semibold", fill: accent, tracking: 0.08em)[desquerteur],
      )
    ]
  ))
]
