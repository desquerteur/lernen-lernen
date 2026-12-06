// Flat 17 × 24 cm cover proof, trim only (not a printer template).
#import "cover.typ": base-width, base-height, base-spine, wrap-width, night, front, back, spine
#let meta = yaml("/metadata.yaml")
#set document(title: meta.title, author: meta.author)
#page(width: wrap-width, height: base-height, margin: 0mm, fill: night)[
  #place(top + left, image("cover/cut.svg", width: wrap-width, height: base-height))
  #place(top + left, back(meta.author, paint: false))
  #place(top + left, dx: base-width, spine(meta.title, meta.author, paint: false))
  #place(top + left, dx: base-width + base-spine, front(meta.title, meta.author, paint: false))
]
