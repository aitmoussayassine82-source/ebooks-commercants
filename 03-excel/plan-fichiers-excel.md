# Plan des fichiers Excel — Pack Snack

> Statut : **plan**, à valider. Les fichiers seront générés en Phase 5 (Python + openpyxl), d'après le cahier des charges (partie D5).
> À jour au 11/12/2026.

## Le principe : « le fichier t'aide, sinon Orion »

Chaque fichier doit **vraiment servir** à un commerçant qui n'a pas de logiciel :

- il **calcule tout seul** (totaux, soldes, scores) ;
- il **alerte** (case rouge, date proche) ;
- il est **prêt à imprimer** en A4 ;
- il a un **exemple rempli** pour montrer comment faire.

Pour les sujets où Orion aide vraiment (paie, contrats, déclarations), le fichier le dit simplement : **« Tu préfères ne pas tout gérer à la main ? Orion le fait pour toi. »** Avec le lien suivi.

## Les 3 onglets de chaque fichier

| Onglet | Contenu |
|---|---|
| **Mode d'emploi** | À quoi sert le fichier, comment le remplir en 3 étapes, la règle officielle en une phrase, **les liens officiels**, la date « à jour au », l'avertissement. Encadré Orion si le sujet s'y prête. |
| **À remplir** | Le tableau vide. Seules les cases à remplir sont modifiables (le reste est protégé, sans mot de passe pour que l'utilisateur puisse adapter). |
| **Exemple rempli** | Le même tableau rempli avec un exemple réaliste de snack (données inventées, présentées comme un exemple). |

## Les 8 fichiers

| # | Fichier | Ce qu'il fait pour toi | Liens officiels dans « Mode d'emploi » | Encadré Orion |
|---|---|---|---|---|
| 1 | `01-releves-temperatures.xlsx` | Case **rouge** si la température dépasse la limite. Un onglet par mois. | Températures de conservation (ministère de l'Agriculture) · F32189 | Non |
| 2 | `02-plan-nettoyage.xlsx` | Taux de réalisation de la semaine (en %). | F32189 (règles d'hygiène) | Non |
| 3 | `03-tracabilite-reception.xlsx` | Alerte quand une **date limite approche**. Refus noté si la température à réception est trop haute. | F32189 · températures (ministère de l'Agriculture) | Non |
| 4 | `04-tableau-allergenes.xlsx` | Grille plats × 14 allergènes. Fiche **imprimable pour le comptoir**. | F32192 (allergènes) | Non |
| 5 | `05-planning-heures.xlsx` | Totaux d'heures par jour et par semaine, heures en plus. Alertes de dépassement **seulement quand les seuils seront vérifiés** (aujourd'hui 🟡, voir `a-verifier.md` #21). | Fiche durée du travail (code.travail.gouv.fr) · convention 1501 | **Oui** : « La paie et les heures sup calculées sans erreur : Orion. » |
| 6 | `06-suivi-conges.xlsx` | Calcule les jours acquis (2,5 jours ouvrables par mois) et le solde. | Fiche congés payés (service-public) | **Oui** : « Les congés reportés sur la fiche de paie : Orion. » |
| 7 | `07-duerp-snack.xlsx` | Score de chaque risque (gravité × fréquence), **couleur automatique**, tri par priorité, actions avec échéance. | **OiRA Restauration rapide** (outil officiel gratuit) · F35360 · R4121-1 | Non (Orion ne fait pas le DUERP) |
| 8 | `08-tableau-de-bord.xlsx` | Résumé des 7 fichiers : contrôles faits, alertes ouvertes, actions DUERP en retard. + Onglet **« Historique des contrôles »** : date, niveau Alim'confiance, remarques du contrôleur, case « corrigé » (ebook 1, ch. 1-2). + Ligne **« Nuisibles »** : dernier passage du professionnel, prochaine visite, alerte si dépassée (ebook 1, ch. 10). + Onglets ebook 2 : **« Mon entreprise »** (code NAF, convention, IDCC, minimums), **« Embauche »** (par salarié : DPAE, infos remises, visite médicale avec date limite calculée, mutuelle adhésion/dispense, 1re DSN ; case rouge si délai dépassé), **« Registre du personnel »**, **« Affichages »** (liste à cocher + date de mise à jour), **« Paie »** (par mois : fiche remise, DSN envoyée). | — | **Oui** : encadré de fin (version courte). |

## Le DUERP : notre fichier ou l'outil officiel ?

Ce qu'il faut savoir (sources ✅ dans `01-sources/sources-officielles.md`, lignes D1 et D8) :

- Le DUERP n'est pas un document qu'on **demande** à l'État : c'est **toi** qui l'écris. Il n'y a **pas de modèle imposé**.
- Mais il existe un **outil officiel gratuit** pour t'aider à l'écrire : **OiRA « Restauration rapide »**, fait par l'INRS et l'Assurance Maladie. Tu réponds à des questions, il te sort ton DUERP et ton plan d'actions.

Dans l'onglet « Mode d'emploi » du fichier 7, on écrit donc :

> **Deux façons de faire ton DUERP :**
> 1. **Avec l'outil officiel gratuit OiRA** (INRS / Assurance Maladie) : https://www.inrs.fr/media.html?refINRS=outil80 — page de présentation : https://www.inrs.fr/metiers/commerce-service/restauration-rapide/restauration-rapide-evaluer.html
> 2. **Avec ce fichier**, déjà prérempli pour un snack : tu l'adaptes à ton commerce, ligne par ligne.
>
> Les deux sont valables. L'important : que ton DUERP corresponde **à ton commerce** et que tu le mettes à jour.

⚠️ Le **dépôt du DUERP sur un portail en ligne** est prévu par la loi, mais la date pour les petites entreprises n'est pas trouvée (`a-verifier.md` #23). On n'en parle pas tant que ce n'est pas clair.

## Le lien Orion dans les Excel

- Lien suivi, avec `utm_medium=xlsx` :
  `https://orionfrance.eu/offre?utm_source=pack&utm_medium=xlsx&utm_campaign=snack&utm_content=<nom-du-fichier>`
  (ex. `utm_content=05-planning`)
- Placé dans l'onglet **« Mode d'emploi »**, jamais dans le tableau à remplir (pour ne pas gêner l'impression).
- Même texte que les encadrés des ebooks (voir `00-strategie/lien-orion.md`) : on ne promet que ce que la page officielle d'Orion annonce.

## Ce qu'on ne mettra pas

- Aucune amende, aucun seuil, aucune durée sans ligne ✅ dans `sources-officielles.md`.
- Pas de logo officiel (Marianne, ministère, INRS, Assurance Maladie). On cite les noms et les liens, c'est tout.
- Pas de promesse « conforme à 100 % ».

## Tests (Phase 5)

Un script ouvrira chaque fichier et vérifiera : formules sans erreur, listes déroulantes présentes, zones protégées, mise en page A4, liens cliquables.
