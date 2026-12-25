# Ebooks commerçants — packs pratiques par métier

Des packs (ebooks courts + fichiers Excel + check-lists) pour aider les petits commerçants à :
passer un contrôle d'hygiène sereinement, embaucher sans galère, être en règle sur la sécurité.

## Comment le projet est rangé

| Dossier | Ce qu'il contient |
|---|---|
| `00-strategie/` | Cahier des charges, positionnement, personas, prix, concurrence, lien Orion, journal des décisions |
| `01-sources/` | Les sources officielles de chaque règle + la liste des points `[À VÉRIFIER]` |
| `02-ebooks/` | Le texte des ebooks (Markdown), un dossier par métier, et le gabarit commun dans `_modele/` |
| `03-excel/` | Les scripts Python qui fabriquent les fichiers Excel (`scripts/`) et les fichiers produits (`sortie/`) |
| `04-gratuit/` | Les check-lists gratuites (contre un email) |
| `05-vente/` | Page de vente, FAQ, emails, posts réseaux, scripts vidéo, prospection |
| `06-legal/` | Avertissement, CGV, mentions légales, RGPD, licence |
| `07-export/` | Le script qui transforme le Markdown en PDF (`scripts/`) et les PDF finaux (`pdf/`) |
| `08-lancement/` | Check-list de lancement, récap pour Brahim |
| `09-suivi/` | Indicateurs et retours clients |

Fichiers à la racine :
- `CLAUDE.md` : la mémoire du projet (règles, décisions, glossaire).
- `TODO.md` : ce qu'il reste à faire, phase par phase.
- `CHANGELOG.md` : l'historique des changements.

## Générer les fichiers

> Les commandes seront ajoutées ici au fur et à mesure (Phase 5 pour l'Excel, Phase 8 pour les PDF).

- Excel : *à venir* (`03-excel/scripts/generer_snack.py`)
- Tests des formules Excel : *à venir* (`03-excel/scripts/tests_formules.py`)
- PDF : script complet *à venir* en Phase 8 (`07-export/scripts/exporter_pdf.py`).
- En attendant, pour regénérer la **page test** (depuis le dossier `02-ebooks/_modele/`) :

```bash
pandoc page-test.md -t html5 --template=modele-page.html -o page-test.html && python3 -c "from weasyprint import HTML, CSS; HTML('page-test.html', base_url='.').write_pdf('page-test.pdf', stylesheets=[CSS('style.css')])" && rm page-test.html
```

Outils nécessaires : `pandoc` et `weasyprint` (`pip install weasyprint`).

Aperçu PDF d'un **chapitre seul** (depuis la racine du projet) :

```bash
bash 02-ebooks/_modele/apercu-chapitre.sh 02-ebooks/snack/ebook-1-hygiene/chapitres/01-qui-controle.md "Pack Snack · Ebook 1 Hygiène"
```

Pour regénérer la **version PowerPoint** de la page test (depuis `02-ebooks/_modele/powerpoint/`) :

```bash
npm install pptxgenjs sharp react react-dom react-icons
```

```bash
node generer-page-test-pptx.js
```

(Optionnel : la variable `PPTX_SKILL_DIR` permet d'appliquer les couleurs au thème PowerPoint.)

## Règle d'or

Aucune règle sans source officielle. En cas de doute : `[À VÉRIFIER]`.

## Ebook complet

```bash
bash 07-export/scripts/assembler-ebook.sh 02-ebooks/snack/ebook-1-hygiene 07-export/pdf/snack-ebook-1-hygiene-v0.9.pdf
```

Sans WeasyPrint (PC Windows), avec Chrome et pandoc :

```bash
uv run --with pypdfium2 --with pillow python -X utf8 07-export/scripts/assembler-ebook-chrome.py 02-ebooks/esthetique/ebook-1-en-regle 07-export/pdf/esthetique-ebook-1-en-regle-v0.9.pdf
```

## Version PowerPoint des ebooks (Phase 8)

Le script lit les chapitres Markdown et fait un PowerPoint au style Premier Pas (notes de l'orateur = voix off).
Besoin de : `npm install pptxgenjs sharp react react-dom react-icons` dans un dossier à part (pas dans le dépôt).

```bash
NODE_PATH=<dossier>/node_modules node 07-export/scripts/generer-pptx.js 02-ebooks/snack/ebook-1-hygiene 07-export/pptx/snack-ebook-1-hygiene.pptx e1-fin
```

## Check-lists gratuites (Phase 6)

```bash
python3 04-gratuit/scripts/generer_checklists.py
node 04-gratuit/scripts/rendu_pdf.js 04-gratuit/checklist-papiers.html 04-gratuit/checklist-papiers.pdf /tmp/apercu
```
