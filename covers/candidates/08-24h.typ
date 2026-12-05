// 08 24 Stunden – a day as a ring chart (example school day), title below. Dark page.
#import "_lib.typ": *

#let bg = rgb("#1d2330")
#let dim = rgb("#9ba3af")
#let parts = (
  ("Schlaf", 8.5, violet),
  ("Schule", 7.0, rgb("#8b94a5")),
  ("Bus", 1.5, orange),
  ("Lernen", 2.0, accent),
  ("Frei", 5.0, green),
)

#let sector(cx, cy, r1, r2, a0, a1, col) = {
  let n = 48
  let pts = ()
  for i in range(n + 1) {
    let a = a0 + (a1 - a0) * i / n
    pts.push((cx + r2 * calc.cos(a), cy + r2 * calc.sin(a)))
  }
  for i in range(n + 1) {
    let a = a1 - (a1 - a0) * i / n
    pts.push((cx + r1 * calc.cos(a), cy + r1 * calc.sin(a)))
  }
  place(top + left, polygon(fill: col, stroke: 1.6pt + bg, ..pts))
}

#let ring(size) = block(width: size, height: size)[
  #let c = size / 2
  #let a = -90deg
  #for p in parts {
    let sweep = 360deg * p.at(1) / 24
    sector(c, c, size * 0.3, size * 0.5, a, a + sweep, p.at(2))
    a += sweep
  }
  #place(center + horizon, block[
    #set align(center)
    #text(font: sans, size: 30pt, weight: "bold", fill: white)[24 h]
    #v(-2mm)
    #text(font: sans, size: 8pt, fill: dim, tracking: 0.12em)[EIN SCHULTAG]
  ])
]

#let front = panel(fill: bg)[
  #set text(font: sans, lang: "de", fill: white)
  #place(top + center, dy: 22mm, ring(96mm))
  #place(top + left, dx: 18mm, dy: 124mm, block(width: 134mm)[
    #set text(size: 8pt, fill: dim)
    #grid(columns: parts.map(p => auto), column-gutter: 5mm,
      ..parts.map(p => [#box(baseline: 1pt, rect(width: 7pt, height: 7pt, fill: p.at(2), radius: 1pt)) #h(1.5mm) #p.at(0) #h(1mm) #text(fill: white, weight: "semibold")[#str(p.at(1)).replace(".", ",") h]])
    )
  ])
  #place(top + left, dx: 18mm, dy: 140mm, line(length: 134mm, stroke: 0.5pt + rgb("#3a4254")))
  #place(top + left, dx: 17mm, dy: 148mm, block[
    #set par(leading: 0.72em)
    #text(size: 52pt, weight: "bold", tracking: -0.02em)[Lernen lernen]
  ])
  #place(top + left, dx: 18mm, dy: 174mm, block(width: 124mm, text(font: serif, size: 13pt, fill: rgb("#c3c9d4"), hyphenate: false)[#subtitle]))
  #place(bottom + left, dx: 18mm, dy: -18mm, text(size: 12pt, weight: "semibold")[#author])
  #place(bottom + right, dx: -18mm, dy: -18mm, text(size: 8pt, fill: dim)[Beispieltag · Kapitel 5 · v1.0])
]

#emit(front,
  back-standard(bg: bg, fg: white, fg2: dim, acc: orange, rule: rgb("#3a4254"), frame: false),
  spine-standard(bg: bg, fg: white, acc: orange, rule: rgb("#3a4254"), edge: false))
