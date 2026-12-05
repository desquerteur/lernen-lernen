// 09 Foto – photographic: a desk at night (art/foto.png, image model), title in white on the dark top.
#import "_lib.typ": *

#let dark = rgb("#141820")
#let amber = rgb("#f0b35a")
#let dim = rgb("#9aa3b2")

#let front = panel(fill: dark)[
  #place(top + left, image("art/foto.png", width: W, height: H, fit: "cover"))
  #place(top + left, rect(width: W, height: 120mm, fill: gradient.linear(dir: ttb, rgb("#0a0f1acc"), rgb("#0a0f1a00"))))
  #place(bottom + left, rect(width: W, height: 70mm, fill: gradient.linear(dir: btt, rgb("#0a0f1ab0"), rgb("#0a0f1a00"))))
  #set text(font: sans, lang: "de", fill: white)
  #place(top + left, dx: 18mm, dy: 24mm, text(size: 9pt, weight: "semibold", fill: amber, tracking: 0.22em, upper(kicker)))
  #place(top + left, dx: 17mm, dy: 33mm, block[
    #set par(leading: 0.72em)
    #text(size: 56pt, weight: "bold", tracking: -0.02em)[Lernen] \
    #text(size: 56pt, weight: "bold", tracking: -0.02em)[lernen]
  ])
  #place(top + left, dx: 18mm, dy: 94mm, block(width: 112mm, text(font: serif, size: 13pt, fill: rgb("#e3e7ee"), hyphenate: false)[#subtitle]))
  #place(bottom + left, dx: 18mm, dy: -18mm, text(size: 12pt, weight: "semibold")[#author])
  #place(bottom + right, dx: -18mm, dy: -18mm, text(size: 8pt, fill: dim)[v1.0])
]

#emit(front,
  back-standard(bg: dark, fg: white, fg2: dim, acc: amber, rule: rgb("#303744"), frame: false),
  spine-standard(bg: dark, fg: white, acc: amber, rule: rgb("#303744"), edge: false))
