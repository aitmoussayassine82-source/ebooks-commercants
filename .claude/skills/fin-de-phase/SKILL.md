---
name: fin-de-phase
description: Clôt une étape du projet Premier Pas : résumé fait / reste / à vérifier, mise à jour de TODO, CHANGELOG et CLAUDE.md, commit, puis attente de l'accord de Yassine.
disable-model-invocation: true
---

1. Relis `TODO.md` et les commits du jour (`git log --oneline -15`).
2. Mets à jour `TODO.md` (cases cochées avec la date), `CHANGELOG.md` (nouvelle version), la ligne d'état de `CLAUDE.md`, et `00-strategie/decisions.md` si une décision a été prise.
3. Commit en français : `git -c user.name="Yassine (Nova)" -c user.email="nova@localhost" commit -m "..."`.
4. Écris à Yassine, en français simple et au tutoiement : **Fait** / **Reste** / **À vérifier** (avec les numéros de `a-verifier.md`), puis la question pour passer à la suite. Attends son accord.
