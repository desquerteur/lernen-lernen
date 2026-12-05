// 04 Kariert – squared school notebook paper, red margin line, highlighter stroke under the title.
#import "_lib.typ": *

#let grid-blue = rgb("#cfdcf0")
#let margin-red = rgb("#e07a7a")
#let marker = rgb("#ffe95c")
#let squares = tiling(size: (5mm, 5mm), place(top + left, rect(width: 5mm, height: 5mm, stroke: 0.35pt + grid-blue)))

#let front = panel(fill: white)[
  #place(top + left, rect(width: W, height: H, fill: squares))
  #place(top + left, dx: 25mm, line(angle: 90deg, length: H, stroke: 0.7pt + margin-red))
  #set text(font: sans, lang: "de")
  #place(top + left, dx: 32mm, dy: 30mm, text(size: 9pt, weight: "semibold", fill: muted, tracking: 0.2em, upper(kicker)))
  // highlighter behind the second word
  #place(top + left, dx: 30mm, dy: 68mm, rotate(-1.5deg, rect(width: 86mm, height: 15mm, fill: marker)))
  #place(top + left, dx: 31mm, dy: 40mm, block[
    #set par(leading: 0.7em)
    #text(size: 58pt, weight: "bold", fill: ink, tracking: -0.02em)[Lernen] \
    #text(size: 58pt, weight: "bold", fill: ink, tracking: -0.02em)[lernen]
  ])
  #place(top + left, dx: 32mm, dy: 100mm, block(width: 108mm, text(font: serif, size: 13.5pt, fill: ink, hyphenate: false)[#subtitle]))
  #place(bottom + left, dx: 32mm, dy: -22mm, block(width: 125mm)[
    #text(size: 9pt, fill: muted)[Name:]
    #h(3mm)
    #text(size: 12pt, weight: "semibold", fill: ink)[#author]
    #h(8mm)
    #text(size: 9pt, fill: muted)[Klasse:]
    #h(3mm)
    #text(size: 12pt, weight: "semibold", fill: ink)[1. Jahrgang HTL]
  ])
]

#emit(front,
  back-standard(bg: squares, frame: false, acc: ink),
  spine-standard(bg: marker, fg: ink, acc: ink, rule: rgb("#c9b53a"), edge: false))
