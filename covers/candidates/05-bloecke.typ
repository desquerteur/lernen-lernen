// 05 Blöcke – geometric colour bands: one band per theme (Lernen, Schlaf, Zeit), title on the big one.
#import "_lib.typ": *

#let band(y, h, col, body) = place(top + left, dy: y, box(width: W, height: h, fill: col, inset: (x: 18mm), align(horizon, body)))

#let front = panel(fill: accent)[
  #set text(font: sans, lang: "de", fill: white)
  #band(0mm, 160mm, accent)[
    #text(size: 9.5pt, weight: "semibold", fill: rgb("#cfe0ff"), tracking: 0.22em)[NACHSCHLAGEWERK]
    #v(6mm)
    #block[
      #set par(leading: 0.72em)
      #text(size: 60pt, weight: "bold", tracking: -0.025em)[Lernen] \
      #text(size: 60pt, weight: "bold", tracking: -0.025em)[lernen]
    ]
    #v(8mm)
    #block(width: 118mm, text(font: serif, size: 13pt, fill: rgb("#dfe9ff"), hyphenate: false)[#subtitle])
  ]
  #band(160mm, 27mm, violet)[#text(size: 20pt, weight: "bold")[Schlaf] #h(4mm) #text(size: 10pt, fill: rgb("#d9ccff"))[Busschlaf, schnell einschlafen, feste Zeiten]]
  #band(187mm, 27mm, orange)[#text(size: 20pt, weight: "bold")[Zeit] #h(4mm) #text(size: 10pt, fill: rgb("#ffe4cc"))[Tagesablauf, Wochenplan, Gewohnheiten]]
  #band(214mm, 26mm, green)[
    #grid(columns: (1fr, auto), align: (left + horizon, right + horizon),
      text(size: 13pt, weight: "semibold")[#author],
      text(size: 8pt, fill: rgb("#cdeedd"))[v1.0])
  ]
]

#let spine = box(width: S, height: H, fill: accent, clip: true)[
  #place(top + left, dy: 160mm, rect(width: S, height: 27mm, fill: violet))
  #place(top + left, dy: 187mm, rect(width: S, height: 27mm, fill: orange))
  #place(top + left, dy: 214mm, rect(width: S, height: 26mm, fill: green))
  #place(top + left, rotate(90deg, reflow: true, box(width: 150mm, height: S, inset: (x: 8mm))[
    #set align(horizon)
    #text(font: sans, size: 11pt, weight: "bold", fill: white)[#title]
    #h(6mm)
    #text(font: sans, size: 8.5pt, weight: "semibold", fill: rgb("#cfe0ff"), tracking: 0.08em)[#author]
  ]))
]

#emit(front,
  back-standard(bg: accent, fg: white, fg2: rgb("#cfe0ff"), acc: white, rule: rgb("#6a9ff5"), frame: false),
  spine)
