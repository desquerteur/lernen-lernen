// 02 Nachtblau – dark navy, white title, a retention curve with spaced reviews (schematic).
#import "_lib.typ": *

#let navy = rgb("#0f1b33")
#let sky = rgb("#6ea8ff")
#let dim = rgb("#8a97b0")
#let hair = rgb("#33425e")

// Retention over 21 days: exponential forgetting, each review resets it and
// makes forgetting slower (stability x 2.2). Schematic, not a measured curve.
#let curve-spaced(w, h) = {
  let reviews = (0, 1, 3, 7, 14)
  let total = 21.0
  let n = 240
  let stab = 1.0
  let ri = 0
  let last = 0.0
  let pts = ()
  let i = 0
  while i <= n {
    let t = total * i / n
    if ri + 1 < reviews.len() and t >= reviews.at(ri + 1) {
      ri += 1
      last = reviews.at(ri)
      stab = stab * 2.2
    }
    let r = calc.exp(-(t - last) / stab)
    pts.push((w * t / total, h * (1 - r)))
    i += 1
  }
  curve(stroke: 1.8pt + sky, curve.move(pts.at(0)), ..pts.slice(1).map(p => curve.line(p)))
}
#let curve-plain(w, h) = {
  let total = 21.0
  let n = 120
  let pts = ()
  let i = 0
  while i <= n {
    let t = total * i / n
    pts.push((w * t / total, h * (1 - calc.exp(-t / 1.0))))
    i += 1
  }
  curve(stroke: (paint: dim, thickness: 1pt, dash: "dashed"), curve.move(pts.at(0)), ..pts.slice(1).map(p => curve.line(p)))
}

#let front = panel(fill: navy)[
  #set text(font: sans, lang: "de", fill: white)
  #place(top + left, dx: 18mm, dy: 26mm, text(size: 9pt, weight: "semibold", fill: sky, tracking: 0.22em, upper(kicker)))
  #place(top + left, dx: 17mm, dy: 35mm, block[
    #set par(leading: 0.74em)
    #text(size: 56pt, weight: "bold", tracking: -0.02em)[Lernen] \
    #text(size: 56pt, weight: "bold", tracking: -0.02em)[lernen]
  ])
  #place(top + left, dx: 18mm, dy: 96mm, block(width: 118mm, text(font: serif, size: 13pt, fill: rgb("#b7c3d9"), hyphenate: false)[#subtitle]))
  #place(top + left, dx: 18mm, dy: 128mm, block(width: 134mm, height: 66mm)[
    #place(top + left, curve-plain(134mm, 66mm))
    #place(top + left, curve-spaced(134mm, 66mm))
    #place(bottom + left, line(length: 134mm, stroke: 0.5pt + hair))
    #place(top + left, line(angle: 90deg, length: 66mm, stroke: 0.5pt + hair))
  ])
  #place(top + left, dx: 18mm, dy: 197mm, block(width: 134mm, text(size: 7.5pt, fill: dim)[Behalten über drei Wochen: ohne Wiederholung (gestrichelt) und mit Wiederholung an Tag 1, 3, 7 und 14 – schematisch, Kapitel 1 und 2]))
  #place(bottom + left, dx: 18mm, dy: -18mm, text(size: 12pt, weight: "semibold")[#author])
  #place(bottom + right, dx: -18mm, dy: -18mm, text(size: 8pt, fill: dim)[v1.0])
]

#emit(front,
  back-standard(bg: navy, fg: white, fg2: dim, acc: sky, rule: hair),
  spine-standard(bg: navy, fg: white, acc: sky, rule: hair, edge: false))
