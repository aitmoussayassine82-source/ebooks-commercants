#!/bin/bash
# Aperçu PDF d'un chapitre seul. Usage (depuis la racine du projet) :
#   bash 02-ebooks/_modele/apercu-chapitre.sh 02-ebooks/snack/ebook-1-hygiene/chapitres/01-qui-controle.md "Pack Snack · Contrôle d'hygiène sans stress"
set -e
SRC="$1"; PACK="${2:-Pack}"  # texte court, ex. "Pack Snack · Ebook 1"
MODELE="$(cd "$(dirname "$0")" && pwd)"
DIR="$(cd "$(dirname "$SRC")" && pwd)"; BASE="$(basename "$SRC" .md)"
TMP="$DIR/.$BASE.apercu.md"
{ printf -- "---\ntitle: \"%s\"\nlang: fr\n---\n\n" "$BASE"
  awk -v pack="$PACK" -v d="$(date +%d/%m/%Y)" '{print} !done && /^# /{print "\n<div class=\"meta-pack\">" pack "</div>\n<div class=\"meta-version\">Aperçu du chapitre · à jour au " d "</div>\n"; done=1}' "$SRC"; } > "$TMP"
pandoc "$TMP" -t html5 --template="$MODELE/modele-page.html" -o "$DIR/.$BASE.html"
python3 -c "import sys; from weasyprint import HTML, CSS; HTML(sys.argv[1], base_url=sys.argv[2]).write_pdf(sys.argv[3], stylesheets=[CSS(x) for x in sys.argv[4:]])" "$DIR/.$BASE.html" "$DIR" "$DIR/$BASE.pdf" "$MODELE/style.css" "$MODELE/style-premier-pas.css"
rm -f "$TMP" "$DIR/.$BASE.html"
echo "PDF : $DIR/$BASE.pdf"
