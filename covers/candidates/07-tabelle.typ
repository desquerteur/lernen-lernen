// 07 Tabelle – the book's own lookup table as the background (real rows from data/techniques.csv,
// evidence 1–3 as dots), the title on a white panel with the accent bar.
#import "_lib.typ": *

#let rows = csv("/data/techniques.csv").slice(1).slice(0, 26)
#let faint = rgb("#aab1bd")
#let faint-acc = rgb("#9fc0f5")
#let dots(n) = {
  for i in range(3) {
    box(circle(radius: 1.7pt, fill: if i < n { faint-acc } else { none }, stroke: 0.6pt + faint-acc))
    h(1.3pt)
  }
}

#let table-bg = block(width: W, height: H, inset: (x: 16mm, top: 14mm))[
  #set text(font: sans, size: 9pt, fill: faint, lang: "de")
  #set par(leading: 0.5em)
  #grid(columns: (1fr, auto, auto), column-gutter: 5mm, row-gutter: 3.1mm, align: (left, center, right),
    text(size: 7pt, weight: "semibold", tracking: 0.1em)[TECHNIK], text(size: 7pt, weight: "semibold", tracking: 0.1em)[EVIDENZ], text(size: 7pt, weight: "semibold", tracking: 0.1em)[AUFWAND],
    ..rows.map(r => (box(width: 100%, clip: true, text(hyphenate: false, r.at(1))), dots(int(r.at(3))), r.at(4))).flatten()
  )
]

#let front = panel(fill: white)[
  #place(top + left, table-bg)
  #set text(font: sans, lang: "de")
  #place(top + left, dx: 0mm, dy: 76mm, block(width: W, fill: white, inset: (left: 0mm, y: 10mm))[
    #place(top + left, dx: 0mm, dy: -10mm, rect(width: 4mm, height: 100% + 20mm, fill: accent))
    #block(inset: (left: 18mm, right: 18mm))[
      #text(size: 9pt, weight: "semibold", fill: accent, tracking: 0.22em, upper(kicker))
      #v(4mm)
      #block[
        #set par(leading: 0.72em)
        #text(size: 54pt, weight: "bold", fill: ink, tracking: -0.02em)[Lernen] \
        #text(size: 54pt, weight: "bold", fill: ink, tracking: -0.02em)[lernen]
      ]
      #v(5mm)
      #block(width: 118mm, text(font: serif, size: 13pt, fill: muted, hyphenate: false)[#subtitle])
      #v(6mm)
      #text(size: 12pt, weight: "semibold", fill: ink)[#author]
    ]
  ])
]

#emit(front, back-standard(frame: false), spine-standard(edge: false))
