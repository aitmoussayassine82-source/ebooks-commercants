#!/bin/bash
# Assemble un ebook complet en PDF : début + chapitres + fin.
# Usage (depuis la racine du projet) :
#   bash 07-export/scripts/assembler-ebook.sh 02-ebooks/snack/ebook-1-hygiene 07-export/pdf/snack-ebook-1-hygiene.pdf
set -e
EBOOK="$(cd "$1" && pwd)"; SORTIE="$2"
MODELE="$(cd "$(dirname "$0")/../../02-ebooks/_modele" && pwd)"
CHAP="$EBOOK/chapitres"; TMP="$CHAP/.ebook-complet.md"
{ cat "$EBOOK/assemblage/00-debut.md"; echo
  for f in "$CHAP"/[0-9][0-9]-*.md; do echo; cat "$f"; echo; done
  echo; cat "$EBOOK/assemblage/99-fin.md"; } > "$TMP"
pandoc "$TMP" -t html5 --toc --toc-depth=1 -B "$EBOOK/assemblage/couverture.html" --template="$MODELE/modele-page.html" --lua-filter="$MODELE/chapitre-numero.lua" -o "$CHAP/.ebook-complet.html"
python3 -c "import sys; from weasyprint import HTML, CSS; HTML(sys.argv[1], base_url=sys.argv[2]).write_pdf(sys.argv[3], stylesheets=[CSS(sys.argv[4]), CSS(sys.argv[5])])" "$CHAP/.ebook-complet.html" "$CHAP" "$SORTIE" "$MODELE/style.css" "$MODELE/style-premier-pas.css"
rm -f "$TMP" "$CHAP/.ebook-complet.html"
echo "PDF : $SORTIE"
