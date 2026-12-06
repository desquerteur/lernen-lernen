// Shared Nachtorbit cover: PDF front, flipbook panels and flat-wrap proof.
#let base-width = 170mm
#let base-height = 240mm
#let base-spine = 7.1mm
#let wrap-width = 2 * base-width + base-spine
#let night = rgb("#202a44")
#let cream = rgb("#f2ebdf")
#let gold = rgb("#edd596")
#let night-rule = rgb("#7180a3")
#let back-ink = rgb("#262c3b")
#let back-accent = rgb("#3f5295")
#let back-rule = rgb("#8d97b0")
#let sans = "Source Sans 3"
#let serif = "Source Serif 4 SmText"

#let at(x, y, body) = place(top + left, dx: x, dy: y, body)
#let rule(len, color, weight: 0.6pt) = line(length: len, stroke: weight + color)
#let label(value, color) = text(font: sans, size: 9pt, weight: "semibold", fill: color, tracking: 0.13em, value)

// The full-wrap wave is translated under each panel, not applied as a text mask.
// Translating the same vector guarantees matching edges at the two joins.
#let panel(width, offset, paint: true, body) = box(width: width, height: base-height, fill: if paint { night } else { none }, clip: true)[
  #if paint { at(-offset, 0mm, image("cover/cut.svg", width: wrap-width, height: base-height)) }
  #set text(font: sans, lang: "de", hyphenate: false)
  #set par(justify: false)
  #body
]

#let front(title, author, paint: true) = panel(base-width, base-width + base-spine, paint: paint)[
  #at(19mm, 24mm, label("LERNEN · SCHLAF · ZEIT", gold))
  #at(19mm, 35mm, rule(132mm, night-rule))
  #at(17.5mm, 45mm, text(font: sans, size: 50pt, weight: "bold", fill: cream, tracking: -0.035em, title))
  #at(19mm, 71mm, text(size: 13pt, fill: cream)[Lernen, Schlaf und Zeit sinnvoll planen])
  #at(19mm, 93mm, image("cover/orbit.svg", width: 132mm, height: 103mm))
  #at(19mm, 207mm, rule(132mm, night-rule))
  #at(19mm, 217mm, label(author, gold))
]

#let back(author, paint: true) = panel(base-width, 0mm, paint: paint)[
  #at(19mm, 27mm, rule(132mm, back-rule))
  #at(19mm, 40mm, block(width: 128mm)[
    #label("LERNEN · SCHLAF · ZEIT", back-accent)
    #v(5mm)
    #block[
      #set par(leading: 0.62em)
      #text(font: serif, size: 14pt, fill: back-ink)[
        Ich bin im ersten Jahr einer HTL, schlafe mehr als die meisten und hatte
        keine Ahnung, wie man richtig lernt. Also habe ich nachgelesen – in Studien,
        nicht in Ratgebern.
      ]
    ]
    #v(6mm)
    #block[
      #set par(leading: 0.7em)
      #text(font: serif, size: 10.5pt, fill: back-ink)[
        Dieses Buch ist das Ergebnis: ein Nachschlagewerk für Schüler:innen, das du
        nicht einmal liest, sondern immer wieder aufschlägst. Lernmethoden, Schlaf,
        die Busfahrt und deine Zeit – jede Aussage mit Quelle.
      ]
    ]
    #v(8mm)
    #block(rule(26mm, back-rule, weight: 2.4pt))
    #v(5mm)
    #set text(font: sans, size: 10pt, fill: back-ink)
    #let count(n) = text(weight: "bold", fill: back-accent)[#n]
    #grid(columns: (auto, 1fr), column-gutter: 4mm, row-gutter: 2.6mm,
      count(64), [Techniken in einer Nachschlagetabelle – was wirkt, wie gut belegt],
      count(13), [Diagramme aus echten Studiendaten],
      count(10), [Vorlagen zum Ausfüllen: Wochenplan, Lern- und Schlafplan, Methoden-Log],
      count(124), [Quellen, jede nachprüfbar],
    )
  ])
  #at(19mm, 210mm, label(author, back-accent))
  #at(19mm, 219mm, text(size: 7pt, fill: back-ink)[Kostenlos als PDF · github.com/desquerteur/lernen-lernen])
]

#let spine(title, author, paint: true) = panel(base-spine, base-width, paint: paint)[
  #place(center + horizon, rotate(90deg, reflow: true,
    box(width: 200mm, height: base-spine)[
      #set align(horizon)
      #grid(columns: (auto, 1fr, auto), align: (left + horizon, center + horizon, right + horizon),
        text(size: 10pt, weight: "bold", fill: cream, title),
        box(width: 100%, inset: (x: 6mm), rule(100%, night-rule)),
        text(size: 8pt, weight: "semibold", fill: cream, author),
      )
    ]
  ))
]

// Place a master panel in a target page. Scaling the spine separately keeps the
// joins aligned if the digital spine width changes with a later page count.
#let fit-panel(width, height, master-width, body) = scale(
  x: width / master-width * 100%,
  y: height / base-height * 100%,
  origin: top + left,
  reflow: true,
  body,
)
