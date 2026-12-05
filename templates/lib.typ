// lib.typ – page design for "Lernen lernen" (PDF).
// All colours, fonts and spacings are documented in style.md – change them there first.

// ---------- Design tokens ----------
#let ink = rgb("#1d2330")
#let muted = rgb("#6b7280")
#let rule = rgb("#d9dde3")
#let rule-dark = rgb("#9aa1ad")
#let zebra = rgb("#f5f6f8")
#let accent = rgb("#1f6feb")

#let serif = ("Source Serif 4 SmText", "Libertinus Serif")
#let sans = ("Source Sans 3",)

#let callout-styles = (
  kurz: (title: "Auf einen Blick", color: rgb("#1f6feb"), fill: rgb("#eef4ff")),
  probieren: (title: "Probier's aus", color: rgb("#2f8a5f"), fill: rgb("#ecf7f1")),
  studie: (title: "Was die Forschung sagt", color: rgb("#7048e8"), fill: rgb("#f3f0ff")),
  achtung: (title: "Achtung", color: rgb("#c2410c"), fill: rgb("#fdf1ea")),
)

// Paper presets. 17×24 cm is the default (book format, reads well on screens);
// "a4" is for printing at home and for the fill-in templates (build/lernen-lernen-a4.pdf).
#let papers = (
  "17x24": (width: 170mm, height: 240mm, margin: (inside: 20mm, outside: 20mm, top: 24mm, bottom: 22mm), size: 10pt),
  "a4": (width: 210mm, height: 297mm, margin: (inside: 28mm, outside: 28mm, top: 28mm, bottom: 26mm), size: 10.5pt),
)

// ---------- Small building blocks used by filters/divs.lua ----------

// Invisible marker so build.py can find pages of a kind (`typst query … "<pagemark>"`).
// Table cell with a minimum height (Typst rows have no min-height): a zero-width strut column.
// Replacing a cell drops its inset, so the padding is re-applied here.
#let min-height-cells(h, inset) = it => if it.y == 0 { it } else {
  grid(columns: (0pt, 1fr), box(height: h), pad(..inset, align(left, it.body)))
}

#let pagemark(kind) = context [#metadata((kind: kind, page: here().page())) <pagemark>]

// One five-pointed star, drawn (the body fonts have no U+2605).
#let star(filled, size: 7.5pt, color: accent) = {
  let r = size / 2
  let ri = r * 0.45
  let pts = range(10).map(i => {
    let a = -90deg + i * 36deg
    let rr = if calc.even(i) { r } else { ri }
    (r + rr * calc.cos(a), r + rr * calc.sin(a))
  })
  box(width: size, height: size, polygon(
    fill: if filled { color } else { none },
    stroke: 0.6pt + color,
    ..pts,
  ))
}

#let stars(n, total) = box(baseline: 8%, {
  for i in range(total) {
    star(i < n)
    if i < total - 1 { h(1.2pt) }
  }
})

// ---------- Cover chart ----------
// Savings when relearning after 20 min … 31 days: Ebbinghaus 1885 and the replication by
// Murre & Dros 2015 – the same data as figure 1.1 (data/gehirn-vergessenskurve.csv, which
// starts with a "# source:" comment line). Log-scaled time axis, 0–70 % savings.
#let cover-paper = rgb("#f5f6f8")
#let cover-chart(w, h) = {
  let rows = csv(bytes(read("/data/gehirn-vergessenskurve.csv").split("\n").filter(l => not l.starts-with("#")).join("\n"))).slice(1)
  let hours = rows.map(r => float(r.at(1)))
  let ebb = rows.map(r => float(r.at(2)))
  let dros = rows.map(r => float(r.at(3)))
  let labels = rows.map(r => r.at(0))
  let lx(hh) = (calc.log(hh, base: 10) + 0.6) / 3.6
  let ly(s) = 1 - s / 0.7
  layout(size => {
    let cw = if type(w) == ratio { size.width * w } else { w }
    let series(ys, col, dashed: false) = {
      let pts = range(ys.len()).map(i => (cw * lx(hours.at(i)), h * ly(ys.at(i))))
      place(top + left, curve(
        stroke: (paint: col, thickness: 2pt, dash: if dashed { "dashed" } else { none }),
        curve.move(pts.at(0)), ..pts.slice(1).map(p => curve.line(p))))
      for p in pts {
        place(top + left, dx: p.at(0) - 2.4pt, dy: p.at(1) - 2.4pt, circle(radius: 2.4pt, fill: col, stroke: 1pt + cover-paper))
      }
    }
    block(width: cw, height: h)[
      #set text(font: sans, size: 7.5pt, fill: muted)
      #for s in (0.0, 0.25, 0.5) {
        place(top + left, dy: h * ly(s), line(length: cw, stroke: 0.4pt + rule))
        place(top + left, dx: -11mm, dy: h * ly(s) - 4pt, box(width: 9mm, align(right, [#str(int(s * 100)) %])))
      }
      #for i in range(hours.len()) {
        place(top + left, dx: cw * lx(hours.at(i)) - 8mm, dy: h + 2mm, box(width: 16mm, align(center, labels.at(i))))
      }
      #series(dros, muted, dashed: true)
      #series(ebb, accent)
    ]
  })
}

#let callout(kind, body) = {
  let s = callout-styles.at(kind)
  block(
    width: 100%,
    fill: s.fill,
    stroke: (left: 2.5pt + s.color),
    radius: (right: 3pt),
    inset: (left: 12pt, right: 11pt, top: 9pt, bottom: 10pt),
    above: 1.3em,
    below: 1.3em,
    breakable: true,
  )[
    #set text(size: 0.93em)
    #set par(justify: false, spacing: 0.75em)
    #set list(spacing: 0.6em)
    #set enum(spacing: 0.6em)
    #pagemark("callout-" + kind)
    #block(below: 0.7em, sticky: true, text(font: sans, size: 7.5pt, weight: "bold", fill: s.color, tracking: 0.09em, upper(s.title)))
    #body
  ]
}

// Fill-in template page: own page, tall ruled rows, full-width tables.
#let vorlage(body) = {
  pagebreak(weak: true)
  set table(
    stroke: 0.5pt + rule-dark,
    inset: (x: 6pt, y: 6pt),
    fill: (_, y) => if y == 0 { zebra },
  )
  show table.cell: set text(size: 8.5pt)
  show table.cell.where(y: 0): set text(font: sans, weight: "semibold", size: 8pt)
  show table.cell: min-height-cells(0.95cm, (x: 6pt, y: 6pt))
  show figure.where(kind: table): set block(width: 100%)
  show table: set block(width: 100%)
  set par(justify: false)
  pagemark("vorlage")
  body
}

// N ruled writing lines.
#let linien(n) = block(width: 100%, above: 0.8em, below: 1em, {
  for _ in range(n) {
    v(0.85cm, weak: false)
    line(length: 100%, stroke: 0.5pt + rule-dark)
  }
})

// Technique lookup table: compact, with writing room in the last column.
#let technik-table(body) = {
  set table(
    stroke: (x, y) => (bottom: 0.5pt + rule),
    inset: (x: 4pt, y: 5pt),
    fill: (_, y) => if y == 0 { zebra },
  )
  show table.cell: set text(size: 7.8pt, hyphenate: false)
  show table.cell: set par(justify: false)
  show table.cell.where(y: 0): set text(font: sans, weight: "semibold")
  show table.cell: min-height-cells(0.85cm, (x: 4pt, y: 5pt))
  pagemark("technik")
  body
}

#let horizontalRule = align(center, block(above: 1.2em, below: 1.2em, line(length: 30%, stroke: 0.6pt + rule-dark)))
#let divider = horizontalRule

// ---------- The book ----------

#let book(
  title: none,
  subtitle: none,
  author: none,
  author-str: "",
  title-str: "",
  date: none,
  version: none,
  rights: none,
  disclaimer: none,
  colophon: none,
  paper: "17x24",
  body,
) = {
  let p = papers.at(paper, default: papers.at("17x24"))

  set document(title: title-str, author: author-str)
  set text(font: serif, size: p.size, lang: "de", region: "DE", fill: ink, hyphenate: true, number-type: "lining")
  set par(justify: true, leading: 0.62em, spacing: 0.95em, linebreaks: "optimized")
  set page(width: p.width, height: p.height, margin: p.margin)

  // ---- Lists, quotes, links ----
  set list(indent: 0.4em, body-indent: 0.55em, spacing: 0.7em, marker: (text(fill: accent)[•], text(fill: muted)[–]))
  set enum(indent: 0.2em, body-indent: 0.55em, spacing: 0.7em)
  set terms(hanging-indent: 1.5em)
  show quote: set text(style: "italic")
  show link: it => {
    if type(it.dest) == label and not str(it.dest).starts-with("ref-") {
      text(fill: accent, it)
    } else if type(it.dest) == str {
      text(fill: accent, it)
    } else { it }
  }
  show raw: set text(font: "DejaVu Sans Mono", size: 0.9em)
  show strong: set text(weight: "bold")

  // ---- Headings ----
  set heading(numbering: (..n) => {
    let n = n.pos()
    if n.len() <= 2 { numbering("1.1", ..n) }
  })

  show heading.where(level: 1): it => {
    pagebreak(weak: true)
    counter(figure.where(kind: image)).update(0)
    counter(figure.where(kind: table)).update(0)
    v(14mm)
    if it.numbering != none {
      block(below: 4mm, text(font: sans, size: 9pt, weight: "semibold", fill: accent, tracking: 0.14em,
        upper("Kapitel " + counter(heading).display("1"))))
    }
    block(below: 5mm, text(font: sans, size: 25pt, weight: "bold", fill: ink, hyphenate: false, it.body))
    block(below: 10mm, line(length: 16mm, stroke: 2.2pt + accent))
    pagemark("chapter")
  }

  show heading.where(level: 2): it => {
    block(above: 1.9em, below: 0.9em, sticky: true, {
      set text(font: sans, size: 14pt, weight: "semibold", hyphenate: false)
      set par(justify: false)
      if it.numbering != none {
        text(fill: accent, counter(heading).display(it.numbering))
        h(0.55em)
      }
      it.body
    })
  }

  show heading.where(level: 3): it => block(above: 1.5em, below: 0.7em, sticky: true,
    text(font: sans, size: 11pt, weight: "semibold", hyphenate: false, it.body))

  show heading.where(level: 4): it => block(above: 1.2em, below: 0.6em, sticky: true,
    text(font: sans, size: 10pt, weight: "semibold", style: "italic", it.body))

  // ---- Figures and tables ----
  set figure(gap: 0.8em)
  show figure: set block(above: 1.4em, below: 1.4em, breakable: false)
  set figure(numbering: n => {
    let ch = counter(heading).get().first()
    numbering("1.1", ch, n)
  })
  set figure.caption(separator: [: ])
  show figure.caption: it => {
    set text(size: 8.5pt, fill: muted)
    set par(justify: false)
    set align(left)
    block(width: 92%, {
      text(font: sans, weight: "semibold", fill: ink)[#it.supplement #context it.counter.display(it.numbering)#it.separator]
      it.body
    })
  }
  show figure.where(kind: table): set figure.caption(position: top)
  show figure.where(kind: table): set block(breakable: true)
  show figure.where(kind: image): it => { it; pagemark("figure") }
  show figure.where(kind: table): it => { it; pagemark("table") }

  set table(stroke: none, inset: (x: 5pt, y: 4.5pt), fill: (_, y) => if y > 0 and calc.even(y) { zebra })
  show table.cell: set par(justify: false)
  show table.cell: set text(size: 8.6pt)
  show table.cell.where(y: 0): set text(font: sans, weight: "semibold", hyphenate: false)
  show table: it => block(stroke: (top: 0.8pt + ink, bottom: 0.8pt + ink), it)

  // ---- Bibliography ----
  show <refs>: set par(hanging-indent: 1.4em, justify: false, spacing: 0.75em)
  show <refs>: set text(size: 8.6pt)

  // ================= Cover =================
  // "Vergessenskurve" (chosen by Noriel on 5 Dec 2026 from covers/candidates/03): the book's own
  // Ebbinghaus / Murre & Dros chart as the hero, on the light paper tone.
  page(margin: (x: 18mm, top: 24mm, bottom: 18mm), header: none, footer: none, numbering: none, fill: cover-paper)[
    #text(font: sans, size: 9pt, weight: "semibold", fill: accent, tracking: 0.22em, upper("Lernen · Schlaf · Zeit"))
    #v(5mm)
    #block(text(font: sans, size: 52pt, weight: "bold", fill: ink, hyphenate: false, tracking: -0.02em)[#title])
    #v(4mm)
    #block(width: 92%, par(justify: false, text(font: serif, size: 13pt, fill: muted, hyphenate: false)[#subtitle]))
    #v(1fr)
    #block(inset: (left: 12mm, right: 4mm), cover-chart(100%, 78mm))
    #v(14mm)
    #block(width: 100%)[
      #set text(font: sans, size: 7.5pt, fill: muted)
      #set par(leading: 0.6em, justify: false)
      Wie viel vom Gelernten nach 20 Minuten bis 31 Tagen noch da ist – Ebbinghaus 1885 (#text(fill: accent, weight: "semibold")[blau]) und die Replikation von Murre & Dros 2015 (gestrichelt). Abbildung 1.1 im Buch.
    ]
    #v(1fr)
    #grid(columns: (1fr, auto), align: (left + bottom, right + bottom),
      text(font: sans, size: 12pt, weight: "semibold", fill: ink)[#author],
      text(font: sans, size: 8pt, fill: muted)[#version],
    )
  ]

  // ================= Imprint =================
  page(header: none, footer: none, numbering: none)[
    #v(1fr)
    #set text(size: 8pt, fill: muted)
    #set par(justify: false, spacing: 0.8em)
    #text(font: sans, weight: "semibold", fill: ink)[#title] \
    #subtitle

    #if disclaimer != none { block(above: 1.4em, disclaimer) }
    #if colophon != none { block(above: 1.4em, colophon) }
    #if rights != none { block(above: 1.4em, rights) }
    #if version != none { block(above: 0.6em, version) }
  ]

  // ================= Contents =================
  page(header: none, footer: none, numbering: none)[
    #show outline.entry.where(level: 1): it => {
      v(0.85em, weak: true)
      text(font: sans, weight: "semibold", size: 10pt, it)
    }
    #show outline.entry.where(level: 2): set text(size: 9pt)
    #set outline.entry(fill: box(width: 1fr, repeat(gap: 3pt)[.]))
    #block(below: 9mm, text(font: sans, size: 25pt, weight: "bold")[Inhalt])
    #line(length: 16mm, stroke: 2.2pt + accent)
    #v(6mm)
    #outline(title: none, depth: 2, indent: 1.2em)
  ]

  // ================= Main matter =================
  counter(page).update(1)
  set page(
    numbering: "1",
    header: context {
      let pg = here().page()
      let openers = query(heading.where(level: 1)).filter(h => h.location().page() == pg)
      let prev = query(selector(heading.where(level: 1)).before(here()))
      if openers.len() == 0 and prev.len() > 0 {
        let ch = prev.last()
        set text(font: sans, size: 7.8pt, fill: muted)
        grid(columns: (1fr, auto), gutter: 8pt,
          {
            if ch.numbering != none {
              text(fill: accent, weight: "semibold", numbering("1", counter(heading).at(ch.location()).first()))
              h(0.6em)
            }
            ch.body
          },
          title,
        )
        v(-5pt)
        line(length: 100%, stroke: 0.4pt + rule)
      }
    },
    footer: context {
      set text(font: sans, size: 8pt, fill: muted)
      align(center, counter(page).display("1"))
    },
  )
  body
}
