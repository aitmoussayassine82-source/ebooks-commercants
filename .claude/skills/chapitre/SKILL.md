---
name: chapitre
description: Écrit ou réécrit un chapitre d'ebook Premier Pas (redacteur + relecteur), puis le rend en PDF pour validation.
argument-hint: <dossier de l'ebook> <numéro du chapitre> [consigne]
disable-model-invocation: true
---

Chapitre demandé : $ARGUMENTS

1. Lis le plan du pack et le chapitre précédent.
2. Vérifie que chaque règle nécessaire est ✅ dans `01-sources/sources-officielles.md` ; sinon, sous-agent **verificateur-sources** d'abord.
3. Sous-agent **redacteur** : écrit `chapitres/NN-titre.md`.
4. Sous-agent **relecteur** : liste les problèmes ; corrige tous les 🔴 et 🟠.
5. Fais le PDF du chapitre seul (pandoc + WeasyPrint, voir `README.md`) et regarde-le.
6. Montre le résultat à Yassine (en français simple : ce qui est dit, sources, points à vérifier) et attends sa validation. Puis commit.
