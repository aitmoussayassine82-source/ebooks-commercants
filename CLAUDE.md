# CLAUDE.md — Mémoire du projet

> À relire au début de chaque session, avec `TODO.md`. Puis dire à Yassine où on en est.

## Le projet en bref

Collection de **packs par métier** pour petits commerçants : 3 ebooks courts (hygiène, premier salarié, document unique/ergonomie) + fichiers Excel prêts à l'emploi + check-lists. Chaque pack renvoie vers **Orion** (orionfrance.eu/offre) pour la paperasse administrative.

- Porteur : **Yassine**, sous le nom **Nova**. Débutant motivé → expliquer simplement, sans jargon.
- Validateur : **Brahim** (Orion Stratégies), aussi **comptable** : les questions de statut et de TVA passent par Brahim. Rien n'est publié ni vendu sans sa validation.
- Premier pack : **Snack** (29 €), puis Coiffeur, puis Restaurant, puis Esthétique.
- Cahier des charges complet : `00-strategie/cahier-des-charges.md` (ne pas modifier).

## Règles non négociables

1. **Aucune règle sans source officielle** (service-public.fr, legifrance.gouv.fr, code.travail.gouv.fr, travail-emploi.gouv.fr, agriculture.gouv.fr, alim-confiance.gouv.fr, economie.gouv.fr, inrs.fr, ameli.fr, urssaf.fr…). Chaque source → `01-sources/sources-officielles.md` (règle, lien, date de vérification).
2. **Ne jamais inventer** un chiffre, un montant d'amende, un seuil, une durée, un délai. En cas de doute : `[À VÉRIFIER]` dans le texte + une ligne dans `01-sources/a-verifier.md`.
3. Pas de faux témoignages, faux avis, faux chiffres. Pas de logos officiels (Marianne, ministères).
4. Chaque produit contient l'avertissement juridique et la mention « à jour au [date] ».
5. Les ebooks expliquent **quoi faire** ; Orion aide à **le faire**. Ne pas refaire le travail d'Orion.
6. Liens Orion toujours suivis (UTM) : `?utm_source=ebook&utm_medium=pdf&utm_campaign=<metier>`.

## Façon de travailler

- Français, simple, phrases courtes.
- Phase par phase. Fin de phase = résumé (fait / reste / à vérifier) puis **attendre l'accord** de Yassine.
- Rédaction : **un chapitre à la fois**, validation avant de passer au suivant.
- Tenir à jour `TODO.md`, `CHANGELOG.md`, `00-strategie/decisions.md` et la section « Décisions » ci-dessous.
- Un commit git par étape terminée, message en français.
- Flou → poser la question. Risque (juridique, réputation, qualité) → le dire clairement.

## Conventions

- **Tutoiement** dans tous les contenus.

- Noms de fichiers : minuscules, tirets, sans accents ni espaces.
- Versions des packs : v1.0, v1.1… + date de mise à jour visible dans le PDF.
- Structure d'un chapitre : ce qui peut t'arriver (accroche sur les risques) → la règle en 3 phrases → pourquoi c'est important (+ schéma) → pour ton commerce → ce que tu dois faire (check-list) → le fichier qui t'aide → erreurs fréquentes → source officielle.
- Encadrés : 🔍 Ce que regarde le contrôleur · ⚠️ Attention : sanction possible · ✅ En 5 minutes · 💼 Gagne du temps avec Orion.

## État d'avancement

- Phase 0 — Mise en place : terminée (11/12/2026).
- Phase 1 — Stratégie : validée (11/12/2026).
- Phase 2 — Sources : validée (11/12/2026). Points ouverts dans `a-verifier.md`, à régler au fil de la rédaction.
- Phase 3 — Gabarit : validée (11/12/2026).
- **Phase 4 — Ebooks Snack : en cours.** Ebook 1 : **12 chapitres rédigés** (1-10 validés, 11-12 rédigés le 14/12/2026) et **assemblé en v0.9** (`07-export/pdf/`), à relire par Yassine puis valider par Brahim. **Ebook 2 : 12 chapitres rédigés et assemblé en v0.9** (14/12/2026, 79 pages), à relire par Yassine puis valider par Brahim. **Ebook 3 : 9 chapitres rédigés et assemblé en v0.9** (14/12/2026, 61 pages). Les 3 ebooks du pack Snack existent en v0.9. **Phase 5 : les 8 fichiers Excel Snack sont faits et validés par Yassine (18/12/2026)**, dans `03-excel/sortie/snack/`. Affiche A4 « lavage des mains » faite et validée (18/12/2026, `02-ebooks/snack/affiches/`). **Phase 5 terminée côté Yassine.** **Phase 6 : les 2 check-lists gratuites sont faites et validées par Yassine (18/12/2026, `04-gratuit/`). Phase 6 terminée côté Yassine.** **Phase 7 : brouillons légaux v0.9 dans `06-legal/` validés par Yassine (18/12/2026), à montrer à Brahim et au comptable ; statut et TVA à voir avec un comptable.** **Phase 8 : PDF refaits, couvertures pour Canva, 6 PowerPoint (`07-export/pptx/`), validée par Yassine (18/12/2026).** **Phase 9 (vente) : textes v0.9 écrits dans `05-vente/` + `09-suivi/indicateurs.md` (18/12/2026), validés par Yassine (18/12/2026), à montrer à Brahim.** **Phase 10 (validation) : récap pour Brahim et check-list de lancement faits (18/12/2026, `08-lancement/`), à valider par Yassine puis envoyer à Brahim.** Le GBPH restauration rapide (H25) sert de référence pour les ch. 5 à 10. Chapitres dans `02-ebooks/snack/ebook-1-hygiene/chapitres/`.

## Décisions prises

(Le détail avec le « pourquoi » est dans `00-strategie/decisions.md`.)

- 11/12/2026 — Le projet vit dans le dossier `ebooks-commercants/`, suivi avec git (branche `main`).
- 11/12/2026 — **Tutoiement** partout.
- 11/12/2026 — Plateforme de vente : **Systeme.io (plan gratuit)** — validé.
- 11/12/2026 — Pack Snack = convention collective **restauration rapide (IDCC 1501)**, pas HCR (à confirmer en Phase 2).
- 11/12/2026 — Jamais de promesse « 100 % conforme » / « PMS clé en main ». On cite OiRA (INRS).
- 11/12/2026 — Prix validés : ebook 14 €, pack 39 €, lancement 27 € (remplacé le 25/12/2026).
- 11/12/2026 — Dans les ebooks : uniquement les règles ✅ de `sources-officielles.md`.
- 11/12/2026 — Chaque chapitre : partie « Pourquoi c'est important » + schéma SVG si utile (demande de Yassine).
- 11/12/2026 — Livrables en plus : **version PowerPoint** de chaque ebook (proposé). DUERP Excel → lien vers l'outil officiel **OiRA** ; Excel paie/heures/congés → « sinon, Orion » (lien suivi).
- 16/12/2026 — Changement : le pack Snack passe sous la marque **Premier Pas**, au même style que le site (Fraunces + Instrument Sans, fond blanc, couvertures illustrées). Format A5 gardé. Style dans `02-ebooks/_modele/style-premier-pas.css` (appliqué après `style.css`) ; le filtre `chapitre-numero.lua` met « Chapitre N » en pastille sans toucher au texte.
- 16/12/2026 — Plan du **pack Coiffeur** validé (`02-ebooks/coiffeur/plan-du-pack.md`). Ebook 1 : ch. 1-3 validés (16/12/2026), ch. 4-8 rédigés. Ebooks 2 (10 ch.) et 3 (8 ch.) rédigés le 16/12/2026 à la demande de Yassine (« fais tous les chapitres »), sans validation chapitre par chapitre. Les 3 ebooks sont assemblés en v0.9 dans `07-export/pdf/coiffeur-*`, à relire par Yassine puis valider par Brahim.

- 18/12/2026 — **Pack Restaurant lancé** : sources R1-R17, RS1-RS22 (convention **HCR, IDCC 1979**), RD1-RD18 vérifiées ; plan proposé dans `02-ebooks/restaurant/plan-du-pack.md`, **en attente de validation de Yassine**. H25-H32 (guide restauration rapide) et les règles 1501 ne valent pas pour le restaurant. Yassine choisit d'avancer « par la voie la plus sûre » : plan validé, puis un chapitre à la fois dans l'ordre.

- 19/12/2026 — **Pack Restaurant, ebook 1 rédigé** (13 chapitres + fin, relus, v0.9) à partir du guide officiel « Restaurateur » (RG1-RG24) ; conseils du guide écrits comme recommandations. Le PDF final attend WeasyPrint (en panne sur ce PC : GTK manquant) ; aperçu Chrome seulement.

- 16/12/2026 — Logo : piste B « en rond » choisie par Yassine (`00-strategie/logo/final/`). Yassine la retouche et renvoie la version finale avant de la poser partout. 3 posts de lancement et 3 posts conseils faits pour visualiser (`08-lancement/`), rien de publié.
- 25/12/2026 — **Logo terminé** (confirmé par Yassine). Objectif : boutique automatique, plan dans `00-strategie/gantt/index.html`. Règles Snack revérifiées sur Légifrance (H33-H36, S42-S48, D22-D24, L12) ; PDF Snack à refaire.
- 25/12/2026 — **Prix bas** : ebook 14 €, **tous les packs métier à 29 €**, pas de promo de lancement.
- 25/12/2026 — **Pack Esthétique lancé** (indépendante, institut, à domicile) : sources ES1-ES16, plan **validé** (25/12/2026) dans `02-ebooks/esthetique/plan-du-pack.md`, chapitre 1 écrit comme exemple, à relire par Yassine et par l'esthéticienne que Yassine connaît, avant le chapitre 2.
- 25/12/2026 — **Site de démo par métier** : entrée « Quel est ton métier ? », packs Snack et Coiffeur en avant, une check-list gratuite par métier (Snack, Coiffeur, Esthétique, création). Nouveau logo posé sur le site et les couvertures. L'admin n'a plus de lien : taper `#admin`.
- 25/12/2026 — **Ebook 1 Esthétique écrit en entier** (8 chapitres, 55 pages, v0.9), validé par Yassine, envoyé par email et ajouté au site de démo. Reste : Brahim, a-verifier n° 93, 100, 102. Ebooks 2 et 3 à faire.

## Questions ouvertes (Partie J)

~~Tutoiement~~ (fait) · ~~plateforme~~ (Systeme.io) · nom de la collection et marque · couleurs/charte · statut pour encaisser · contrepartie Orion · relecteur réglementaire · testeurs · date de lancement · temps disponible par jour.

## Glossaire

- **DDPP** : Direction départementale de la protection des populations (contrôles d'hygiène, entre autres).
- **PMS** : Plan de maîtrise sanitaire (le dossier qui prouve qu'on maîtrise l'hygiène).
- **DUERP** : Document unique d'évaluation des risques professionnels.
- **DPAE** : Déclaration préalable à l'embauche.
- **DSN** : Déclaration sociale nominative (envoyée chaque mois avec la paie).
- **VIP** : Visite d'information et de prévention (médecine du travail).
- **EPI** : Équipements de protection individuelle.
- **UTM** : petits paramètres ajoutés à un lien pour savoir d'où vient un visiteur.
- **RGPD** : règlement européen sur les données personnelles (ici : les emails collectés).

## Agents et commandes Claude Code

- `.claude/agents/` : verificateur-sources, redacteur, relecteur. `.claude/skills/` : /nouveau-pack, /chapitre, /excel, /export, /mise-a-jour, /fin-de-phase. Guide PC Windows : `00-strategie/claude-code-windows.md`.

## Outils techniques

- PDF : pandoc + WeasyPrint. Modèle : `02-ebooks/_modele/modele-page.html` + `style.css`. Commande dans `README.md`.
- Format ebook : A5. Style Premier Pas (Fraunces + Instrument Sans) dans `style-premier-pas.css`, par-dessus `style.css`.
- Tableaux : la largeur des colonnes se règle avec le nombre de tirets de la ligne `|----|----------|` (pandoc).
- Schémas : SVG dans `02-ebooks/<metier>/images/` (pas de dégradés : WeasyPrint 70 ne les affiche pas). Rendu PDF avec `base_url='.'`.
- Ebook complet : `bash 07-export/scripts/assembler-ebook.sh 02-ebooks/snack/ebook-1-hygiene 07-export/pdf/<nom>.pdf` (début et fin dans `assemblage/`, couverture en HTML passée avant le sommaire).
- Ebook complet sans WeasyPrint : `07-export/scripts/assembler-ebook-chrome.py` (Chrome, commande dans `README.md`).
- PowerPoint : pptxgenjs + sharp + react-icons (installés dans le scratchpad, pas dans le dépôt). Ebooks : `07-export/scripts/generer-pptx.js` (commande dans `README.md`).
