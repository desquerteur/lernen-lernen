// 03 Vergessenskurve – light cover with a real data chart as the hero:
// savings when relearning, Ebbinghaus 1885 and the replication by Murre & Dros 2015
// (data/gehirn-vergessenskurve.csv, the chart in chapter 1).
#import "_lib.typ": *

#let paper = rgb("#f5f6f8")
// the CSV starts with a "# source:" comment line
#let rows = csv(bytes(read("/data/gehirn-vergessenskurve.csv").split("\n").filter(l => not l.starts-with("#")).join("\n"))).slice(1)
#let hours = rows.map(r => float(r.at(1)))
#let ebb = rows.map(r => float(r.at(2)))
#let dros = rows.map(r => float(r.at(3)))
#let labels = rows.map(r => r.at(0))
#let lx(h) = (calc.log(h, base: 10) + 0.6) / 3.6
#let ly(s) = 1 - s / 0.7

#let series(w, h, ys, col, dashed: false) = {
  let pts = range(ys.len()).map(i => (w * lx(hours.at(i)), h * ly(ys.at(i))))
  place(top + left, curve(
    stroke: (paint: col, thickness: 2pt, dash: if dashed { "dashed" } else { none }),
    curve.move(pts.at(0)), ..pts.slice(1).map(p => curve.line(p))))
  for p in pts {
    place(top + left, dx: p.at(0) - 2.4pt, dy: p.at(1) - 2.4pt, circle(radius: 2.4pt, fill: col, stroke: 1pt + paper))
  }
}

#let chart(w, h) = block(width: w, height: h)[
  #set text(font: sans, size: 7.5pt, fill: muted)
  #for s in (0.0, 0.25, 0.5) {
    place(top + left, dy: h * ly(s), line(length: w, stroke: 0.4pt + rgb("#d9dde3")))
    place(top + left, dx: -11mm, dy: h * ly(s) - 4pt, box(width: 9mm, align(right, [#str(int(s * 100)) %])))
  }
  #for i in range(hours.len()) {
    place(top + left, dx: w * lx(hours.at(i)) - 8mm, dy: h + 2mm, box(width: 16mm, align(center, labels.at(i))))
  }
  #series(w, h, dros, muted, dashed: true)
  #series(w, h, ebb, accent)
]

#let front = panel(fill: paper)[
  #set text(font: sans, lang: "de")
  #place(top + left, dx: 18mm, dy: 24mm, text(size: 9pt, weight: "semibold", fill: accent, tracking: 0.22em, upper(kicker)))
  #place(top + left, dx: 17mm, dy: 33mm, text(size: 52pt, weight: "bold", fill: ink, tracking: -0.02em)[Lernen lernen])
  #place(top + left, dx: 18mm, dy: 58mm, block(width: 124mm, text(font: serif, size: 13pt, fill: muted, hyphenate: false)[#subtitle]))
  #place(top + left, dx: 30mm, dy: 92mm, chart(118mm, 78mm))
  #place(top + left, dx: 18mm, dy: 182mm, block(width: 134mm)[
    #set text(size: 7.5pt, fill: muted)
    #set par(leading: 0.6em)
    Wie viel vom Gelernten nach 20 Minuten bis 31 Tagen noch da ist – Ebbinghaus 1885 (#text(fill: accent, weight: "semibold")[blau]) und die Replikation von Murre & Dros 2015 (gestrichelt). Abbildung 1.1 im Buch.
  ])
  #place(bottom + left, dx: 18mm, dy: -18mm, text(size: 12pt, weight: "semibold", fill: ink)[#author])
  #place(bottom + right, dx: -18mm, dy: -18mm, text(size: 8pt, fill: muted)[v1.0])
]

#emit(front, back-standard(bg: paper, frame: false), spine-standard(bg: paper, edge: false))
