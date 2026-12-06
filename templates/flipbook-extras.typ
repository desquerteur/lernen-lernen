// Page 1: the book's back cover; page 2: the matching spine.
#import "cover.typ": base-width, base-height, base-spine, fit-panel, back, spine
#let meta = yaml("/metadata.yaml")
#let spine-width = float(sys.inputs.at("spine-mm", default: "7.1")) * 1mm

#page(width: base-width, height: base-height, margin: 0mm, back(meta.author))
#page(width: spine-width, height: base-height, margin: 0mm,
  fit-panel(spine-width, base-height, base-spine, spine(meta.title, meta.author)))
