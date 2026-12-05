// 10 Skizze – hand-drawn notebook doodles (art/skizze.png, image model), title set in the empty top.
#import "_lib.typ": *

#let marker = rgb("#ffe95c")

#let front = panel(fill: white)[
  #place(top + left, image("art/skizze.png", width: W, height: H, fit: "cover"))
  #set text(font: sans, lang: "de")
  #block(width: 100%, inset: (x: 20mm, top: 22mm))[
    #set align(center)
    #text(size: 9pt, weight: "semibold", fill: muted, tracking: 0.22em, upper(kicker))
    #v(5mm)
    #text(size: 54pt, weight: "bold", fill: ink, tracking: -0.02em)[Lernen lernen]
    #v(3mm)
    #block(width: 96mm, text(font: serif, size: 13pt, fill: muted, hyphenate: false)[#subtitle])
    #v(5mm)
    #box(fill: marker, inset: (x: 3mm, y: 1.5mm), text(size: 12pt, weight: "semibold", fill: ink)[#author])
  ]
]

#emit(front,
  back-standard(frame: false),
  spine-standard(bg: white, fg: ink, acc: ink, rule: rule-dark, edge: false))
