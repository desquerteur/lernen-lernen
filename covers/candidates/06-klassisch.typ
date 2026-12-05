// 06 Klassisch – a classic textbook: cream paper, deep green, double frame, centred serif title.
#import "_lib.typ": *

#let cream = rgb("#f6f1e4")
#let forest = rgb("#1e4d3a")
#let sepia = rgb("#6f6a5e")
#let frame-rule = rgb("#9c9681")

#let front = panel(fill: cream)[
  #set text(font: serif, lang: "de", fill: forest)
  #place(top + left, dx: 10mm, dy: 10mm, rect(width: W - 20mm, height: H - 20mm, stroke: 1.4pt + forest))
  #place(top + left, dx: 12.5mm, dy: 12.5mm, rect(width: W - 25mm, height: H - 25mm, stroke: 0.4pt + forest))
  #block(width: 100%, height: 100%, inset: (x: 24mm, top: 40mm, bottom: 30mm))[
    #set align(center)
    #text(font: sans, size: 9pt, weight: "semibold", tracking: 0.3em, upper(kicker))
    #v(14mm)
    #text(size: 46pt, weight: "bold", tracking: -0.01em)[Lernen lernen]
    #v(5mm)
    #line(length: 22mm, stroke: 0.8pt + forest)
    #v(5mm)
    #block(width: 100mm, text(size: 13pt, style: "italic", fill: sepia, hyphenate: false)[#subtitle])
    #v(1fr)
    #box(stroke: 0.6pt + forest, inset: (x: 5mm, y: 2.6mm), text(font: sans, size: 8.5pt, weight: "semibold", tracking: 0.18em)[NACHSCHLAGEWERK · 1. AUSGABE])
    #v(14mm)
    #text(font: sans, size: 12.5pt, weight: "semibold")[#author]
    #v(2mm)
    #text(font: sans, size: 9pt, fill: sepia)[2026]
  ]
]

#emit(front,
  back-standard(bg: cream, fg: forest, fg2: sepia, acc: forest, rule: frame-rule, lead-size: 13.5pt),
  spine-standard(bg: forest, fg: cream, acc: rgb("#cfe3d6"), rule: rgb("#4e7a66"), edge: false, title-font: serif))
