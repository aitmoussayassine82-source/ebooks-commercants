---
name: nouveau-pack
description: Démarre un nouveau pack métier Premier Pas (ex. restaurant, boulangerie) : recherche des règles, plan, puis rédaction chapitre par chapitre avec validation.
argument-hint: <metier>
disable-model-invocation: true
---

Nouveau pack pour le métier : **$ARGUMENTS**.

1. Relis `CLAUDE.md`, `TODO.md`, `00-strategie/cahier-des-charges.md` et le plan d'un pack existant (`02-ebooks/coiffeur/plan-du-pack.md`).
2. Liste les obligations propres à ce métier (hygiène, diplôme, convention collective, affichages, sécurité). Fais vérifier chaque règle par le sous-agent **verificateur-sources** (nouvelle section dans `01-sources/sources-officielles.md`).
3. Écris `02-ebooks/<metier>/plan-du-pack.md` : 3 ebooks (titre, chapitres en une ligne), fichiers Excel, check-lists. **Arrête-toi et demande la validation de Yassine.**
4. Après validation : rédige **un chapitre à la fois** avec le sous-agent **redacteur**, fais-le relire par le sous-agent **relecteur**, corrige, puis demande la validation avant le suivant (sauf si Yassine dit « fais tous les chapitres »).
5. À chaque étape terminée : mets à jour `TODO.md`, `CHANGELOG.md`, `CLAUDE.md`, et fais un commit en français.
