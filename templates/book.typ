// book.typ – Pandoc template for the Typst/PDF edition. Design lives in lib.typ.
#import "/templates/lib.typ": *

$if(highlighting-definitions)$
$highlighting-definitions$
$endif$

#show: book.with(
  title: [$title$],
  title-str: "$title-str$",
$if(subtitle)$
  subtitle: [$subtitle$],
$endif$
  author: [$for(author)$$author$$sep$, $endfor$],
  author-str: "$author-str$",
$if(version)$
  version: [$version$],
$endif$
$if(rights)$
  rights: [$rights$],
$endif$
$if(disclaimer)$
  disclaimer: [$disclaimer$],
$endif$
$if(colophon)$
  colophon: [$colophon$],
$endif$
  paper: sys.inputs.at("paper", default: "17x24"),
)

$body$
