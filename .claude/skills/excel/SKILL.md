---
name: excel
description: Crée ou modifie un fichier Excel d'un pack Premier Pas (style commun, onglet Mode d'emploi, exemple rempli) et vérifie qu'il n'y a aucune erreur de formule.
argument-hint: <pack> <numéro ou nom du fichier> [consigne]
disable-model-invocation: true
---

Fichier Excel demandé : $ARGUMENTS

1. Lis `03-excel/scripts/commun.py` et un générateur existant (`03-excel/scripts/generer_0X_*.py`) : même style, mêmes helpers (`mode_emploi`, `entete_tableau`, `regle_alerte`, `finir`).
2. Formules compatibles Excel ET LibreOffice : pas de XLOOKUP, SORT, FILTER, UNIQUE, SEQUENCE ; INDEX/MATCH, SUMIFS, SUMPRODUCT, EDATE, NETWORKDAYS… Chaque formule a son format (date, %, €).
3. Onglets : « Mode d'emploi » (avec sources ✅ et avertissement court), la feuille à remplir, un « Exemple rempli » inventé (« Chez Karim »…) signalé comme inventé.
4. Lance `python3 03-excel/scripts/tests_formules.py` : il faut **0 erreur**. Fais un rendu PDF pour regarder la mise en page (impression sur 1 page en largeur).
5. Montre le résultat à Yassine, attends sa validation, puis commit.
