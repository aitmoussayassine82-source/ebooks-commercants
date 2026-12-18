---
name: mise-a-jour
description: Met à jour tout le projet quand une règle change (SMIC, seuil, amende, nouvelle loi) : source, ebooks, Excel, check-lists, exports.
argument-hint: <ce qui change> (ex. "SMIC au 1er janvier 2027")
disable-model-invocation: true
---

Changement à appliquer : $ARGUMENTS

1. Sous-agent **verificateur-sources** : trouve la nouvelle valeur sur la page officielle et met à jour la ligne de `01-sources/sources-officielles.md` (garde l'ancienne valeur et sa date dans la colonne règle).
2. Cherche l'ancienne valeur partout (`Grep` dans `02-ebooks/`, `03-excel/scripts/`, `04-gratuit/`, `06-legal/`, `boutique-ebooks/`) et liste chaque endroit à Yassine **avant** de modifier.
3. Après accord : modifie, change la date « à jour au » et la version (v1.0 → v1.1) des produits touchés.
4. Relance `03-excel/scripts/tests_formules.py` et le skill **export**.
5. Ajoute une entrée dans `CHANGELOG.md` et commit.
