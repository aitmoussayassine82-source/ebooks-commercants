#!/bin/bash
# Construit un PDF Premier Pas : bash construire.sh <dossier-source> <sortie.pdf> [--sans-sommaire]
# Le dossier contient couverture.html et des fichiers NN-*.md assemblés dans l'ordre.
set -e
ICI="$(cd "$(dirname "$0")" && pwd)"
SRC="$(cd "$1" && pwd)"; SORTIE="$2"; TOC="--toc --toc-depth=1"
[ "$3" = "--sans-sommaire" ] && TOC=""
TMP="$SRC/.complet.md"
{ for f in "$SRC"/[0-9][0-9]-*.md; do cat "$f"; echo; echo; done; } > "$TMP"
pandoc "$TMP" -f markdown -t html5 $TOC -B "$SRC/couverture.html" --template="$ICI/modele-page.html" -o "$SRC/.complet.html"
python3 -c "import sys; from weasyprint import HTML, CSS; HTML(sys.argv[1], base_url=sys.argv[2]).write_pdf(sys.argv[3], stylesheets=[CSS(sys.argv[4]), CSS(sys.argv[5])])" "$SRC/.complet.html" "$SRC" "$SORTIE" "$ICI/style.css" "$ICI/style-nouveau.css"
rm -f "$TMP" "$SRC/.complet.html"
echo "PDF : $SORTIE ($(pdfinfo "$SORTIE" | grep Pages | awk '{print $2}') pages)"
