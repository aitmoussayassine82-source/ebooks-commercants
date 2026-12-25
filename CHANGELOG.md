# CHANGELOG

Toutes les évolutions du projet, de la plus récente à la plus ancienne.

## [0.31.0] — 25/12/2026 — Ebook 1 Esthétique complet + logo en PDF

### Ajouté
- `02-ebooks/esthetique/ebook-1-en-regle/` : chapitres 2 à 8, début, fin (7 modèles à recopier) et couverture. PDF v0.9 de 55 pages dans `07-export/pdf/`, brouillon à valider par Brahim.
- `sources-officielles.md` : ES17-ES32. `a-verifier.md` : n° 100 à 102.
- `00-strategie/logo/final/logo-premier-pas.pdf` : le logo en 5 pages.
- `07-export/scripts/assembler-ebook-chrome.py` : fabrique un ebook PDF avec Chrome, sans WeasyPrint.
- Site : guide « Ton activité esthétique en règle » (14 €), tuile métier, quiz, bas de page.

## [0.30.0] — 25/12/2026 — Site de démo par métier + nouveau logo

### Ajouté
- Site : « Quel est ton métier ? », pack Coiffeur (3 guides), contenu détaillé du pack Snack (8 fichiers Excel, affiche), icône du site.
- `04-gratuit/` : check-lists « Ton salon est-il en règle ? » (Coiffeur) et « Tes soins : permis ou interdits ? » (Esthétique), v0.9, à valider par Brahim.
- Une check-list au choix par métier sur le site ; le métier est noté avec chaque inscription.

### Modifié
- Nouveau logo sur le site et les couvertures (sources HTML et images). Les PDF et PowerPoint gardent l'ancien logo jusqu'à leur prochaine fabrication.
- Site : liens « Admin » et « [TON-EMAIL] » retirés. Document unique Snack : 58 pages (et non 57).
- Plan du pack Esthétique validé.

## [0.29.0] — 25/12/2026 — Prix à 29 € + pack Esthétique

### Ajouté
- `sources-officielles.md` : ES1-ES16. `a-verifier.md` : n° 93 à 99.
- `02-ebooks/esthetique/` : plan du pack (à valider), chapitre 1 et son schéma.

### Modifié
- Pack métier à **29 €** partout (stratégie, textes de vente, site de démo, plans) ; promo de lancement et email « dernier jour » retirés.
- Questions de statut et de TVA adressées à Brahim, comptable. Gantt et tableau de bord mis à jour.

## [0.28.0] — 25/12/2026 — Règles du pack Snack vérifiées sur Légifrance + Gantt

### Ajouté
- `sources-officielles.md` : H33-H36, S42-S48, D22-D24, L12. `a-verifier.md` : n° 92.
- `00-strategie/gantt/index.html` : planning jusqu'à la boutique automatique.

### Modifié
- Ebook 1 : amende d'hygiène, origine des viandes, allergènes à emporter, observations et recours.
- Ebook 2 : repos de 12 h et 2 jours par semaine, planning 10 jours avant, nuit, jours fériés, temps partiel, mineurs, apprenti, mutuelle, « espace sans tabac », exemple de Karim (5 jours au lieu de 6).
- Ebook 3 : amende en vigueur depuis le 27/06/2026, récidive, portail, incendie.
- Excel 04, 05, 06, 08 : dates qui affichaient une erreur dans un Excel en français ; planning : alerte à 12 h de repos et à 20 % d'heures complémentaires.
- CGV art. 6 : confirmation dans l'email de commande.

### À faire
- Refaire les PDF Snack (WeasyPrint).

## [0.27.0] — 19/12/2026 — Pack Restaurant : ebook 1 rédigé (v0.9)

### Ajouté
- `01-sources/gbph-restaurateur/` : guide officiel « Restaurateur » (nov. 2015) et son texte ; règles RG1-RG24 dans `sources-officielles.md`.
- `02-ebooks/restaurant/ebook-1-hygiene/` : 13 chapitres, début, fin, couverture ; 13 schémas adaptés au restaurant (`-restaurant.svg`).
- `01-sources/a-verifier.md` : points n° 82 à 91.

### Modifié
- Après relecture : conseils du guide (application volontaire) écrits comme des recommandations, pas comme des obligations ; aucune règle tirée du guide restauration rapide (H25-H32) ; pas de « 10 °C en 2 h » ni de plats témoins (absents du guide Restaurateur).

## [0.26.0] — 18/12/2026 — Pack Restaurant : sources et plan

### Ajouté
- `01-sources/sources-officielles.md` : partie « Pack Restaurant » (R1-R17 hygiène/affichages/licence, RS1-RS22 convention HCR 1979, RD1-RD18 sécurité/DUERP), vérifiée le 18/12/2026.
- `01-sources/a-verifier.md` : points n° 62 à 81 (dont n° 69 : panneau « espace sans tabac » à corriger dans le pack Snack).
- `02-ebooks/restaurant/plan-du-pack.md` : plan des 3 ebooks sur le modèle du Snack (13 + 12 + 9 chapitres), 8 fichiers Excel, check-lists — à valider par Yassine.

## [0.27.0] — 18/12/2026 — Validation (Phase 10)

### Ajouté
- `08-lancement/recap-pour-brahim.md` (ce qu'il faut relire, questions pour Orion, points ouverts, feu vert) et `08-lancement/checklist-lancement.md` (cases « relu par »).

### Modifié
- Ebook 2, ch. 5 : durée de conservation du registre du personnel (5 ans après le départ, F10029) ; PDF refait (74 pages).
- `a-verifier.md` : n° 5 réglé, n° 3 remplacé par le n° 50.

## [0.26.0] — 18/12/2026 — Textes de vente (Phase 9, v0.9)

### Ajouté
- `05-vente/` : page de vente Snack, fiche produit, FAQ (11 questions), emails de bienvenue (J0, J2, J4, J7, J10), emails de lancement (3), 12 posts du premier mois, 4 scripts vidéo voix off, messages de prospection (snack + coiffeur, 2 relances max).
- `09-suivi/indicateurs.md` : tableau de suivi hebdomadaire.

## [0.25.0] — 18/12/2026 — Export (Phase 8)

### Ajouté
- `07-export/scripts/generer-pptx.js` : version PowerPoint d'un ebook à partir des chapitres (intercalaires, règle en 3 phrases, schémas, check-lists, erreurs, sources ; notes = voix off). 6 PowerPoint dans `07-export/pptx/`.
- `07-export/couvertures/` (6 couvertures PNG) et `07-export/couvertures-canva.md` (formats, couleurs, textes).

### Modifié
- Avertissement final et licence d'utilisation dans les 6 ebooks ; 6 PDF refaits.

## [0.24.0] — 18/12/2026 — Textes légaux (Phase 7, brouillons)

### Ajouté
- `06-legal/` : avertissement (version longue et courte), licence d'utilisation (1 établissement), mentions légales, CGV (contenus numériques, case de renoncement à la rétractation), RGPD (règles internes + politique de confidentialité), questions pour le comptable.
- Sources L1 à L11 (service-public, CNIL, franchise TVA, plafonds micro). a-verifier #50 à #61.

## [0.23.0] — 18/12/2026 — Les 2 check-lists gratuites (Phase 6)

### Ajouté
- `04-gratuit/checklist-controle-hygiene` (.md, .html, .pdf) : 28 points en 7 parties, « le jour du contrôle », pack Snack + Orion (lien suivi `checklist-controle`).
- `04-gratuit/checklist-papiers` (.md, .html, .pdf) : 29 documents avec leur durée de conservation, pack Snack + Orion (lien suivi `checklist-papiers`).
- `04-gratuit/scripts/` : générateur (un seul texte pour le .md et le .html) et rendu PDF A4.
- Source P1 (fiche F10029, durées de conservation). a-verifier #22 réglé, #48 et #49 ajoutés.

## [0.22.0] — 18/12/2026 — Les 8 fichiers Excel du pack Snack

### Ajouté
- `03-excel/scripts/commun.py` (style Premier Pas, onglet « Mode d'emploi » commun) et un script par fichier.
- 8 fichiers dans `03-excel/sortie/snack/` : relevés de températures, plan de nettoyage, traçabilité et réception, allergènes, planning et heures, suivi des congés, document unique prérempli, tableau de bord. Chacun avec mode d'emploi, sources officielles, avertissement et un exemple inventé (« Chez Karim »).
- `tests_formules.py` : régénère et vérifie les 8 fichiers (0 erreur).
- Source S41 (jours fériés, fiche F2405).

### Validé
- Les 8 fichiers par Yassine (17-18/12/2026). Encadrés Orion (fichiers 05, 06, 08) à faire valider par Brahim.

## [0.21.0] — 14/12/2026 — Ebook 3 terminé (v0.9)

### Ajouté
- Ebook 3 « Document unique et ergonomie » : **9 chapitres** (le DUERP, les sanctions, la méthode en 5 étapes, les risques d'un snack, l'ergonomie, les équipements de protection, secours et incendie, un DUERP de snack ligne par ligne, le plan d'action et le suivi).
- 8 schémas : `duerp-resume`, `methode-5-etapes`, `grille-cotation`, `carte-risques-snack`, `ergonomie-snack`, `pyramide-protection`, `secours-incendie`, `cycle-duerp`.
- `assemblage/` de l'ebook 3 et **PDF** `07-export/pdf/snack-ebook-3-document-unique-v0.9.pdf` (61 pages).
- Sources D12 à D21 ✅ (INRS, Code du travail). Points à vérifier n° 34 et 35 ; n° 24 en partie réglé.

## [0.20.0] — 14/12/2026 — Ebook 2 terminé (v0.9)

### Ajouté
- Ebook 2 « Ton premier salarié sans galère » : **12 chapitres** (choisir le contrat, convention collective, démarches avant le 1er jour, contrat, registre, affichages, visite médicale, mutuelle, planning/heures sup/repos, congés payés, fiche de paie et DSN, erreurs qui coûtent cher).
- 5 schémas : `choix-contrat.svg`, `panneau-affichage.svg`, `heures-sup.svg`, `calendrier-conges.svg`, `lecture-fiche-paie.svg`.
- `assemblage/` de l'ebook 2 (couverture, avant de commencer, récap, plan 7 jours, Orion, glossaire, avertissement).
- **PDF** : `07-export/pdf/snack-ebook-2-premier-salarie-v0.9.pdf` (79 pages).
- Sources S20 à S40 ✅. Points à vérifier n° 29 à 33.

### Modifié
- `a-verifier.md` : n° 4 et 25 réglés, n° 21 en partie.
- `plan-fichiers-excel.md` : nouveaux onglets du tableau de bord pour l'ebook 2.

## [0.19.0] — 14/12/2026 — Présentation n° 2 (pitch + check-list)

### Ajouté
- `00-strategie/presentation-equipe/pitch-equipe-nova.pptx` (16 diapos) et son script `generer-pitch.js` : la scène du contrôle surprise, les 4 marches du risque, Alim'confiance, **la check-list en 7 blocs (27 points)**, une page imprimée, le classeur en 8 onglets, les 5 réflexes du jour J, la check-list gratuite comme « aimant », 5 raisons d'y croire, l'exemple de calcul avec plusieurs métiers, ce que l'équipe y gagne, les premières missions possibles.

## [0.18.0] — 14/12/2026 — Présentation du projet à l'équipe

### Ajouté
- `00-strategie/presentation-equipe/presentation-projet-nova.pptx` : 30 diapos façon business plan (c'est quoi un ebook, le pack, le problème, Karim, le marché INSEE, la concurrence, la gamme, le tunnel de vente, ce qui reste par vente, Orion, simulation 5/20/50 ventes, coûts, avancement, ebook 1, méthode, feuille de route, risques, rôles, décisions, lexique). Notes de l'orateur sur chaque diapo.
- Script `generer-presentation.js` et images de pages de l'ebook dans `images/`.
- Chiffre marché : INSEE série 010147649 (NAF 56.10C), 68 947 entreprises en 2016 (dernier chiffre de la série, à actualiser).

## [0.17.0] — 14/12/2026 — Ebook 1 terminé (v0.9)

### Ajouté
- `11-checklist-controle.md` : contrôle de 30 minutes à faire chaque semaine (7 blocs), le jour du contrôle. Schéma `classeur-controle.svg`.
- `12-apres-controle-defavorable.md` : niveaux et suites, 5 étapes après un courrier, fiche d'action corrective, Alim'confiance. Schéma `apres-controle.svg`.
- Source H32 ✅ (page Alim'confiance du ministère, GBPH p. 239-241). Point à vérifier n° 28 (contester un contrôle).
- `assemblage/` (couverture, avant de commencer, récap, plan 7 jours, Orion, glossaire, avertissement) et script `07-export/scripts/assembler-ebook.sh`.
- **Ebook 1 complet** : `07-export/pdf/snack-ebook-1-hygiene-v0.9.pdf` (95 pages, sommaire avec numéros de page).

### Modifié
- `modele-page.html` : accepte un bloc avant le sommaire (couverture).
- `style.css` : encadré « fichier » jamais coupé entre deux pages.
- Plan Excel : ligne « Nuisibles » au tableau de bord. Chapitre 10 validé.

## [0.16.0] — 14/12/2026 — Ebook 1, chapitre 10

### Ajouté
- `10-nuisibles.md` (+ aperçu PDF) : prévention, points faibles d'un snack, professionnel ou Certibiocide, règles avec les produits, preuves gardées 3 ans.
- Schéma `barrieres-nuisibles.svg`.
- Source H31 ✅ (GBPH restauration rapide p. 52-56).
- Plan Excel : ligne « Nuisibles » dans le tableau de bord.

### Modifié
- Chapitre 9 validé.

## [0.15.0] — 13/12/2026 — Ebook 1, chapitre 9

### Ajouté
- `09-allergenes.md` (+ aperçu PDF) : 14 allergènes, où ils se cachent dans un snack, comment informer sur place, vente à emporter (à confirmer), commandes en ligne, contamination croisée.
- Schéma `14-allergenes.svg` (peut servir d'affiche).
- Source H30 ✅ (GBPH p. 100-101 et 236 + F32192 relue).

### Modifié
- Chapitre 8 validé. Point à vérifier n° 17 passé « En cours ».

## [0.14.0] — 12/12/2026 — Ebook 1, chapitre 8

### Ajouté
- `08-nettoyage-desinfection.md` (+ aperçu PDF) : plan de nettoyage en 5 colonnes, produits « contact alimentaire » et biocide TP4, méthode TACT, bon et mauvais matériel, rangement des produits, friteuse/hotte/bac à graisse, fiches gardées 3 ans.
- Schéma `etapes-nettoyage.svg`.
- Source H29 ✅ (GBPH restauration rapide p. 60-66).

### Modifié
- Chapitre 7 validé.

## [0.13.0] — 12/12/2026 — Ebook 1, chapitre 7

### Ajouté
- `07-tracabilite.md` (+ aperçu PDF) : contrôle des livraisons, refus possible, quoi garder et comment, durées (6 mois / 3 ans / 5 ans), origine des viandes, que faire en cas de rappel.
- Schéma `duree-conservation.svg`.
- Source H28 ✅ (GBPH restauration rapide : traçabilité, origine des viandes, alertes).
- Point à vérifier n° 27 : origine du porc, du mouton et de la volaille.

### Modifié
- Chapitre 6 validé.

## [0.12.0] — 12/12/2026 — Ebook 1, chapitre 6

### Ajouté
- `06-chaine-du-froid.md` (+ aperçu PDF) : températures maximales, un frigo = la température la plus basse, rangement, décongélation, refroidissement en moins de 2 h, que faire si le frigo est trop chaud, fiches gardées 3 ans.
- Schémas `rangement-frigo.svg` et `refroidissement-rapide.svg`.
- Source H27 ✅ (GBPH restauration rapide : réception, stockage, décongélation, refroidissement).
- Style : classe `garder-ensemble` pour ne pas couper un tableau entre deux pages.

### Modifié
- Chapitre 5 validé.

## [0.11.1] — 11/12/2026 — Demande à la CCI / CMA

### Ajouté
- `00-strategie/demande-cci-cma.md` : à qui écrire, quoi demander, modèle d'email (questions tirées de `a-verifier.md`), tableau de suivi des réponses.

## [0.11.0] — 11/12/2026 — Ebook 1, chapitre 5

### Ajouté
- `05-bonnes-pratiques.md` (+ aperçu PDF) : tenue, lavage des mains, gants, personnel malade, marche en avant.
- Schémas `moments-lavage-mains.svg` et `marche-en-avant.svg`.
- Source H26 ✅ (GBPH restauration rapide p. 70-75, règlement 852/2004).

### Modifié
- Largeur des colonnes des tableaux réglée dans le Markdown (nombre de tirets de la ligne `|---|`), aperçus des ch. 1 à 5 régénérés.

## [0.10.0] — 11/12/2026 — Ebook 1, chapitre 4

### Ajouté
- `04-plan-de-maitrise-sanitaire.md` (+ aperçu PDF) : ce qu'est le PMS, le PMS allégé (5 personnes ou moins), le guide officiel de la restauration rapide, les durées de conservation.
- Schéma `maison-pms.svg`.
- Sources H24 (instruction DGAL 2024-528) et H25 (GBPH restauration rapide 2024), lues en entier.

### Vérifié
- Points n°19 (contenu du PMS) et n°20 (durées de conservation) de `a-verifier.md` réglés. Piste pour le n°22 (registre du personnel).

## [0.9.0] — 11/12/2026 — Ebook 1, chapitre 3

### Ajouté
- `03-formation-hygiene.md` (+ aperçu PDF) : qui doit être formé, durée, organismes autorisés, coût indicatif, CPF, intitulé exact de l'attestation.
- Schéma `arbre-formation-hygiene.svg` (« Ton snack est-il en règle ? »).
- Source H23 ✅ (DRAAF Normandie 02/02/2026 + F32189).

## [0.8.0] — 11/12/2026 — Ebook 1, chapitre 2

### Ajouté
- `02-niveaux-de-resultat.md` (+ aperçu PDF) : les 4 niveaux Alim'confiance, ce qu'ils veulent dire, ce qui suit.
- Schéma `fiche-resultat-client.svg` (ce que voit un client, exemple inventé).
- Source H22 ✅ (consultation des résultats, affichette, décret 2016-1750).
- Onglet « Historique des contrôles » prévu dans le tableau de bord Excel.

### Modifié
- `style.css` : première colonne plus étroite dans les tableaux à 3 colonnes.

## [0.7.1] — 11/12/2026 — Accroche « Ce qui peut t'arriver »

### Ajouté
- Nouvelle partie au début de chaque chapitre : **« Ce qui peut t'arriver »** (scène inventée + risques sourcés + « la bonne nouvelle »). Ajoutée au gabarit, au guide de style et au chapitre 1.
- Schéma `jauge-niveaux-hygiene.svg` (les 4 niveaux Alim'confiance et leurs suites).
- H21 (amende hygiène, R237-2 code rural) en 🟡 + point n°26 dans `a-verifier.md`.

### Modifié
- Chapitre 1 : encadré « sanction » retiré (redondant avec la nouvelle accroche).

## [0.7.0] — 11/12/2026 — Phase 4 : ebook 1, chapitre 1

### Ajouté
- `02-ebooks/snack/ebook-1-hygiene/chapitres/01-qui-controle.md` (+ aperçu PDF) : « Qui contrôle et comment ça se passe ».
- Schéma `schema-deroule-controle.svg` (avant / pendant / après un contrôle).
- `02-ebooks/_modele/apercu-chapitre.sh` : aperçu PDF d'un chapitre seul.

### Vérifié
- Alim'confiance (H4) passe ✅ : F34201 (service-public) et page du ministère de l'Agriculture lues. Point n°18 de `a-verifier.md` réglé.

## [0.6.0] — 11/12/2026 — Schémas, version PowerPoint, plan des Excel

### Ajouté
- 3 schémas SVG dans `02-ebooks/snack/images/` : températures maximales, les 3 gestes du froid, calendrier de l'embauche.
- Partie « Pourquoi c'est important » dans le gabarit, le guide de style et la page test.
- `02-ebooks/_modele/page-test.pptx` : version diapos de la page test (11 diapos, notes de l'orateur = script de voix off), et son script `powerpoint/generer-page-test-pptx.js`.
- `03-excel/plan-fichiers-excel.md` : les 8 fichiers, leurs automatismes, le lien vers l'outil officiel OiRA pour le DUERP, et le lien Orion.

### Modifié
- `page-test.pdf` régénéré avec les schémas (10 pages).
- `lien-orion.md` : liens suivis pour les Excel et le PowerPoint.

## [0.5.0] — 11/12/2026 — Phase 3 : gabarit

### Ajouté
- `02-ebooks/_modele/guide-de-style.md` : ton, longueur des phrases, mots interdits, obligation et conseil, encadrés, sources.
- `02-ebooks/_modele/gabarit-ebook.md` : structure commune (début, chapitre type, récap, plan 7 jours, fin).
- `02-ebooks/_modele/style.css` + `modele-page.html` : mise en page A5 (en-tête, pied de page, encadrés, check-lists, tableaux, couverture provisoire).
- `02-ebooks/_modele/page-test.md` et `page-test.pdf` : extrait du chapitre « froid et températures » + extrait DPAE avec encadré Orion.

## [0.4.0] — 11/12/2026 — Phase 2 : sources officielles (snack)

### Ajouté
- `01-sources/sources-officielles.md` : 50 règles (hygiène, premier salarié, DUERP) avec lien, date de la page et statut (✅ / 🟡 / ❌).
- 9 nouveaux points dans `a-verifier.md` (allergènes et vente à emporter, Alim'confiance, PMS, convention 1501…).

### Décidé
- Prix validés : 14 € / 39 € / 27 €. Positionnement validé.

## [0.3.0] — 11/12/2026 — Phase 1 : stratégie (brouillons)

### Ajouté
- `positionnement.md`, `personas.md`, `cibles-et-prix.md`, `concurrence.md`, `lien-orion.md`.
- 7 nouveaux points dans `01-sources/a-verifier.md`.

### Décidé
- Plateforme de vente : Systeme.io (plan gratuit).

## [0.2.0] — 11/12/2026 — Premières décisions

### Ajouté
- `00-strategie/plateformes-de-vente.md` : comparatif de 6 options avec tarifs vérifiés et recommandation (Systeme.io gratuit).
- 4 nouveaux points dans `01-sources/a-verifier.md` (TVA, factures, frais Stripe, ventes hors de France).

### Décidé
- Tutoiement dans tous les contenus.

## [0.1.0] — 11/12/2026 — Mise en place (Phase 0)

### Ajouté
- Arborescence complète du projet (dossiers `00-strategie` à `09-suivi`).
- Cahier des charges copié dans `00-strategie/cahier-des-charges.md`.
- `CLAUDE.md` (mémoire du projet), `README.md`, `TODO.md`, `CHANGELOG.md`.
- `00-strategie/decisions.md` (journal des décisions) et `01-sources/a-verifier.md`.
- Dépôt git initialisé.
