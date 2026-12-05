// 01 Groß – purely typographic: the title as the whole cover, second word in the accent colour.
#import "_lib.typ": *

#let front = panel(fill: white)[
  #set text(font: sans, lang: "de")
  #place(top + right, dx: -18mm, dy: 28mm, text(size: 8.5pt, weight: "semibold", fill: muted, tracking: 0.2em, upper(kicker)))
  #place(top + left, dx: 17mm, dy: 44mm, block[
    #set par(leading: 0.72em)
    #text(size: 76pt, weight: "bold", fill: ink, tracking: -0.035em)[Lernen] \
    #text(size: 76pt, weight: "bold", fill: accent, tracking: -0.035em)[lernen]
  ])
  #place(bottom + left, dx: 18mm, dy: -24mm, block(width: 118mm)[
    #text(font: serif, size: 14pt, fill: muted, hyphenate: false)[#subtitle]
    #v(9mm)
    #text(size: 12pt, weight: "semibold", fill: ink)[#author]
  ])
]

#emit(front, back-standard(frame: false), spine-standard(edge: false))
