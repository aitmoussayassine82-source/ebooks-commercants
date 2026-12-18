---
name: export
description: Refait les livrables d'un pack (PDF des ebooks, PowerPoint, couvertures PNG, check-lists) et les vérifie visuellement.
argument-hint: <metier> (ex. snack)
disable-model-invocation: true
---

Export du pack : $ARGUMENTS

1. PDF de chaque ebook : `bash 07-export/scripts/assembler-ebook.sh 02-ebooks/<metier>/<ebook> 07-export/pdf/<metier>-<ebook>-v<version>.pdf`.
2. PowerPoint : `node 07-export/scripts/generer-pptx.js 02-ebooks/<metier>/<ebook> 07-export/pptx/<metier>-<ebook>.pptx eN-fin` (modules npm : voir `README.md`).
3. Couvertures PNG : première page de chaque PDF (`pdftoppm -png -r 200 -f 1 -l 1 -singlefile`) dans `07-export/couvertures/`.
4. Check-lists gratuites : `python3 04-gratuit/scripts/generer_checklists.py` puis `node 04-gratuit/scripts/rendu_pdf.js …`.
5. Regarde les pages en image (sommaire, début, fin, quelques diapos) : rien ne déborde, avertissement et « à jour au » présents.
6. Résumé à Yassine, puis commit.
