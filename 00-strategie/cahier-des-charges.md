# Cahier des charges

> Copie du prompt de départ de Yassine (Nova), collé dans Claude Code le 11/12/2026.
> Ce document sert de référence. On ne le modifie pas : les changements de cap sont notés dans `decisions.md`.
> Seule adaptation : les tableaux ont été remis au format Markdown pour rester lisibles.

---

PROMPT COMPLET À COLLER DANS CLAUDE CODE
Projet : collection d'ebooks + fichiers Excel pour petits commerçants (RH, sécurité/ergonomie, hygiène)

Mode d'emploi : ouvre Claude Code dans un dossier vide (par exemple ebooks-commercants/) et colle tout ce qui suit. Ce texte sert aussi de cahier des charges : Claude Code doit le copier tel quel dans 00-strategie/cahier-des-charges.md dès la Phase 0, pour qu'on puisse toujours s'y référer.

## PARTIE A — CONTEXTE

### A1. Qui je suis

Je m'appelle Yassine, je travaille sous le nom Nova.
Je fais déjà le pilote de communication d'Orion Stratégies (Facebook/Instagram + prospection, 3 mois).
Orion (orionfrance.eu/offre) : outil en ligne de gestion administrative, comptable et sociale pour indépendants et TPE. Factures (Factur-X), TVA, DSN, URSSAF, bilan, contrats de travail, simulateurs. 29,99 € HT/mois, 7 jours d'essai gratuit.
Mon interlocuteur chez Orion est mon oncle Brahim. Il valide les contenus, les prix et les accès. Rien n'est publié ni vendu sans sa validation.
Mes outils : OneDrive (stockage), Meta Business Suite (programmation des posts), Canva et ChatGPT (visuels), NotebookLM (vidéos en voix off, sans visage), PowerPoint, et maintenant Claude Code.
Je démarre la rédaction aujourd'hui/demain. Je suis motivé mais je débute : explique simplement, sans jargon technique inutile.

### A2. L'idée en une phrase

Des packs pratiques par métier (ebooks courts + fichiers Excel prêts à l'emploi) qui aident les petits commerçants à embaucher sans galère, être en règle sur la sécurité, et passer un contrôle d'hygiène sereinement, avec un renvoi vers Orion pour toute la paperasse administrative.

### A3. Le problème qu'on résout

- Les petits commerçants ont peur des contrôles (hygiène, inspection du travail) et des amendes.
- Ils n'ont ni le temps ni l'envie de lire des textes de loi.
- Les modèles gratuits existent mais sont génériques, compliqués, pas adaptés à leur métier, et sans exemple rempli.
- Ils ne savent pas par où commencer quand ils embauchent leur premier salarié.

### A4. Notre différence

- Par métier : un pack Snack ne ressemble pas à un pack Coiffeur.
- Simple : français clair, phrases courtes, lisible sur téléphone.
- Concret : check-lists, exemples déjà remplis, fichiers Excel prêts à imprimer.
- Fiable : chaque règle a une source officielle et une date de vérification.
- Complet : RH + sécurité + hygiène dans un seul pack, avec Orion pour l'administratif.

## PARTIE B — CIBLES, GAMME ET PRIX

### B1. Cibles par priorité

| Priorité | Activité | Hygiène ? | Risques RH / sécurité typiques | Prix du pack |
|---|---|---|---|---|
| P1 | Snack / restauration rapide | Oui (plan de maîtrise sanitaire, traçabilité, températures, allergènes) | Brûlures, coupures, station debout, travail le soir | 39 € |
| P1 | Coiffeur / barbier | Oui (désinfection matériel, linge) | Produits chimiques, postures, apprentis | 29 € |
| P1 | Restaurant traditionnel | Oui (PMS complet, formation hygiène, allergènes) | Équipe plus grande, horaires coupés, heures sup | 39 € |
| P2 | Boulangerie-pâtisserie | Oui | Travail de nuit, charges, farine, apprentis | 39 € |
| P2 | Boucherie / charcuterie / traiteur | Oui (chaîne du froid, lots) | Coupures, froid, charges lourdes | 39 € |
| P2 | Food truck | Oui | Espace réduit, chaleur | 29 € |
| P2 | Bar / café | Oui | Nuit, extras | 29 € |
| P2 | Épicerie / supérette / primeur | Oui (froid, dates limites) | Manutention, caisse, dimanche | 29 € |
| P2 | Institut de beauté / onglerie | Oui (désinfection, ventilation) | Produits chimiques, postures | 29 € |
| P2 | Artisans du bâtiment | Non | Chutes, EPI, charges, pénibilité | 29 € |
| P3 | Boutique non alimentaire | Non | Station debout, manutention | 19 € |
| P3 | Garage / mécanique | Non | Chimie, levage, déchets | 29 € |
| P3 | Pressing / laverie | Non | Chaleur, solvants | 19 € |
| P3 | Fleuriste | Non | Froid, humidité, coupures | 19 € |
| Plus tard | Professions de santé libérales | Règles médicales spécifiques | — | à éviter au début |

Ordre de production : Snack → Coiffeur → Restaurant, puis les P2 selon les ventes et les demandes.

### B2. La gamme

| Produit | Contenu | Prix | Rôle |
|---|---|---|---|
| Gratuit | Check-list « Prêt pour le contrôle d'hygiène » + check-list « PAPIERS » (1-2 pages chacune) | 0 € contre un email | Récupérer des contacts, présenter Orion |
| Ebook seul | Un thème pour un métier | 9 à 15 € | Porte d'entrée payante |
| Pack métier | 3 ebooks + tous les Excel + check-lists imprimables | 29 à 39 € | Produit principal |
| Pack Pro (plus tard) | Pack métier + modèles Word + vidéo explicative | 49 à 59 € | Montée en gamme |
| Service « fait pour vous » (plus tard) | Je remplis le DUERP / le planning pour le client | 79 à 149 € | Revenu plus élevé, plus de responsabilité |

Idées commerciales à étudier : prix de lancement (-30 % la première semaine), offre groupée Pack + 1 mois Orion (si Brahim est d'accord), code promo pour les abonnés Orion, mises à jour gratuites pendant 1 an.

### B3. Le lien avec Orion

- Chaque ebook contient un encadré « Gagne du temps sur la paperasse » qui renvoie vers l'essai gratuit d'Orion (contrats, DSN, factures, URSSAF).
- Utiliser des liens suivis (paramètres UTM, par exemple `?utm_source=ebook&utm_medium=pdf&utm_campaign=snack`) pour mesurer combien d'essais viennent des ebooks.
- À négocier avec Brahim (à me rappeler) : commission par abonné, mois offert, ou co-branding « en partenariat avec Orion ».
- Les ebooks ne doivent pas refaire ce qu'Orion fait déjà : ils expliquent quoi faire, Orion aide à le faire.

## PARTIE C — STRUCTURE DU PROJET

### C1. Arborescence à créer

```
ebooks-commercants/
├── CLAUDE.md                    ← mémoire du projet : contexte, règles, décisions, glossaire
├── README.md                    ← comment le projet est organisé et comment générer les fichiers
├── TODO.md                      ← tâches par phase, cases à cocher, priorités
├── CHANGELOG.md                 ← ce qui a changé, version par version
├── 00-strategie/
│   ├── cahier-des-charges.md    ← copie de ce prompt
│   ├── positionnement.md        ← promesse, différence, ton
│   ├── personas.md              ← 3 profils types (gérant de snack, coiffeur, restaurateur)
│   ├── cibles-et-prix.md
│   ├── concurrence.md           ← ce qui existe (gratuit et payant), prix, points faibles
│   ├── lien-orion.md            ← accord avec Brahim, liens UTM, encadrés type
│   └── decisions.md             ← journal des décisions (date, décision, pourquoi)
├── 01-sources/
│   ├── sources-officielles.md   ← chaque règle : texte, lien, date de vérification
│   └── a-verifier.md            ← liste de tous les [À VÉRIFIER] encore ouverts
├── 02-ebooks/
│   ├── _modele/
│   │   ├── gabarit-ebook.md     ← structure commune
│   │   ├── guide-de-style.md    ← ton, mots interdits, longueur des phrases
│   │   └── style.css            ← mise en page du PDF
│   ├── snack/
│   │   ├── 01-controle-hygiene.md
│   │   ├── 02-premier-salarie.md
│   │   └── 03-document-unique-ergonomie.md
│   ├── coiffeur/
│   └── restaurant/
├── 03-excel/
│   ├── scripts/
│   │   ├── commun.py            ← styles, couleurs, fonctions partagées
│   │   ├── generer_snack.py
│   │   └── tests_formules.py    ← vérifie que les formules fonctionnent
│   └── sortie/
│       └── snack/
├── 04-gratuit/
│   ├── checklist-controle-hygiene.md
│   └── checklist-papiers.md
├── 05-vente/
│   ├── page-de-vente-snack.md
│   ├── fiche-produit-snack.md
│   ├── faq.md
│   ├── emails-bienvenue.md      ← séquence après téléchargement du gratuit
│   ├── emails-lancement.md
│   ├── posts-reseaux.md         ← calendrier lundi / mercredi / vendredi
│   ├── scripts-videos.md        ← pour NotebookLM (voix off, sans visage)
│   ├── prospection.md           ← messages par métier, 2 relances max (J+5, J+14)
│   └── visuels-a-faire.md       ← liste des visuels Canva (couverture, mockups, posts)
├── 06-legal/
│   ├── avertissement.md         ← « ce guide ne remplace pas un conseil professionnel »
│   ├── cgv.md                   ← conditions générales de vente (contenu numérique)
│   ├── mentions-legales.md
│   ├── rgpd.md                  ← collecte d'emails, consentement, désinscription
│   └── licence-utilisation.md   ← usage pour 1 établissement, pas de revente
├── 07-export/
│   ├── scripts/
│   │   └── exporter_pdf.py      ← Markdown → PDF (couverture, sommaire, numéros de page)
│   └── pdf/
├── 08-lancement/
│   ├── checklist-lancement.md
│   └── recap-pour-brahim.md
└── 09-suivi/
    ├── indicateurs.md           ← ventes, téléchargements, essais Orion, taux de conversion
    └── retours-clients.md       ← remarques reçues, corrections à faire
```

### C2. Conventions

- Noms de fichiers : minuscules, tirets, sans accents ni espaces.
- Versions : chaque pack a un numéro (v1.0, v1.1…) et une date de mise à jour visible dans le PDF.
- Git : un commit par étape terminée, message clair en français (« Ajout chapitre 2 ebook hygiène snack »).

## PARTIE D — CONTENU DÉTAILLÉ DU PACK SNACK (modèle pour tous les autres)

### D1. Règles communes à tous les ebooks

- Longueur : 15 à 30 pages par ebook.
- Lisible sur téléphone : paragraphes de 3-4 lignes maximum, titres fréquents, beaucoup de listes.
- Structure de chaque chapitre :
  1. La règle en 3 phrases.
  2. Pour ton commerce : un exemple concret du métier.
  3. Ce que tu dois faire : check-list à cocher.
  4. Le fichier qui t'aide : renvoi vers le bon Excel.
  5. Les erreurs fréquentes.
  6. Source officielle (lien en bas de chapitre).
- Encadrés :
  - 🔍 « Ce que regarde le contrôleur »
  - ⚠️ « Attention : sanction possible »
  - ✅ « En 5 minutes »
  - 💼 « Gagne du temps avec Orion »
- Début de chaque ebook : à qui il s'adresse, ce qu'on va apprendre, comment utiliser les fichiers.
- Fin de chaque ebook : récap en une page, plan d'action sur 7 jours, avertissement juridique, date de mise à jour, lien Orion.

### D2. Ebook 1 — « Contrôle d'hygiène sans stress » (snack)

Plan proposé (à adapter après vérification des sources) :

1. Qui contrôle et comment ça se passe (services vétérinaires / DDPP, contrôle surprise, résultats publiés)
2. Les niveaux de résultat et ce qu'ils signifient
3. La formation hygiène obligatoire en restauration commerciale
4. Le plan de maîtrise sanitaire expliqué simplement
5. Les bonnes pratiques d'hygiène au quotidien (tenue, lavage des mains, marche en avant)
6. La chaîne du froid et les relevés de températures
7. La traçabilité des produits
8. Le nettoyage et la désinfection
9. Les allergènes : affichage et information du client
10. Les nuisibles
11. La check-list de la veille du contrôle
12. Que faire après un contrôle défavorable

### D3. Ebook 2 — « Ton premier salarié sans galère » (snack)

1. Avant d'embaucher : CDI, CDD, temps partiel, apprentissage, extras
2. La convention collective applicable (comment la trouver)
3. Les démarches avant le premier jour (déclaration préalable à l'embauche…)
4. Le contrat de travail : mentions indispensables (renvoi vers Orion pour les modèles)
5. Le registre unique du personnel
6. Les affichages obligatoires
7. La visite d'information et de prévention (médecine du travail)
8. La mutuelle d'entreprise
9. Le planning, les horaires, les heures supplémentaires, les repos
10. Les congés payés
11. La fiche de paie et la DSN (renvoi vers Orion)
12. Erreurs qui coûtent cher (heures non payées, absence de contrat écrit, etc.)

### D4. Ebook 3 — « Document unique et ergonomie » (snack)

1. Le DUERP : c'est quoi, qui doit le faire, quand le mettre à jour
2. Les sanctions en cas d'absence
3. Méthode en 5 étapes : unités de travail → risques → cotation (gravité × fréquence) → actions → suivi
4. Les risques d'un snack : brûlures (friteuse, plancha), coupures, chutes (sol glissant), produits de nettoyage, électricité, station debout, port de charges, travail le soir, agressions, stress du rush
5. L'ergonomie concrète : hauteur des plans de travail, tapis anti-fatigue, rangement, rotation des tâches, pauses
6. Les équipements de protection
7. La trousse de secours, les consignes incendie, les extincteurs
8. Le DUERP prérempli d'un snack, expliqué ligne par ligne
9. Le plan d'action et le suivi annuel

### D5. Fichiers Excel du pack Snack

À générer avec Python + openpyxl, avec de vraies formules, des listes déroulantes, une mise en forme conditionnelle, des cellules protégées (sauf les zones à remplir), une mise en page A4 imprimable, et 3 onglets dans chaque fichier : « Mode d'emploi », « À remplir », « Exemple rempli ».

| # | Fichier | Colonnes principales | Automatismes |
|---|---|---|---|
| 1 | Relevés de températures | Date, heure, équipement, température relevée, limite, conforme ?, action corrective, initiales | Alerte rouge si hors limite, mois par onglet |
| 2 | Plan de nettoyage et désinfection | Zone/équipement, produit, fréquence, méthode, responsable, fait (case), date | Taux de réalisation de la semaine |
| 3 | Traçabilité / réception | Date, fournisseur, produit, lot, date limite, température à réception, accepté/refusé | Alerte sur les dates limites proches |
| 4 | Tableau des allergènes | Plat × 14 allergènes | Fiche imprimable pour le comptoir |
| 5 | Planning équipe + heures | Salarié, jours, horaires, pauses, total, heures sup | Calcul automatique des totaux et alerte dépassement [seuils À VÉRIFIER] |
| 6 | Suivi des congés | Salarié, droits acquis, pris, restants, demandes | Calcul des soldes |
| 7 | DUERP prérempli snack | Unité de travail, danger, risque, gravité (1-4), fréquence (1-4), score, mesures existantes, actions, responsable, échéance, statut | Score et couleur automatiques, tri par priorité |
| 8 | Tableau de bord | Résumé des 7 fichiers | Indicateurs : contrôles faits, alertes ouvertes, actions DUERP en retard |

Ajoute aussi un script de test qui ouvre chaque fichier et vérifie que les formules ne renvoient pas d'erreur.

### D6. Check-lists gratuites

- « Prêt pour le contrôle d'hygiène » : 20-30 points à cocher, 1 page recto-verso, imprimable.
- « PAPIERS » : les documents qu'un commerçant doit avoir et garder (administratif, social, compta, hygiène, sécurité), avec durée de conservation [À VÉRIFIER pour chaque durée].
- À la fin de chaque check-list : présentation du pack payant + lien Orion.

## PARTIE E — FIABILITÉ ET LÉGAL

### E1. Règles de fiabilité (non négociables)

- Aucune règle sans source officielle. Sources à privilégier : service-public.fr, entreprendre.service-public.fr, travail-emploi.gouv.fr, code.travail.gouv.fr, legifrance.gouv.fr, agriculture.gouv.fr, alim-confiance.gouv.fr, economie.gouv.fr (DGCCRF), inrs.fr, ameli.fr (risques professionnels), urssaf.fr.
- Chaque source est notée dans `01-sources/sources-officielles.md` : règle, lien, date de vérification.
- Ne jamais inventer un chiffre, un montant d'amende, un seuil, une durée ou un délai. En cas de doute : [À VÉRIFIER] dans le texte + une ligne dans `01-sources/a-verifier.md`.
- Indiquer « à jour au [date] » dans chaque PDF.
- Pas de faux témoignages, faux avis ou faux chiffres de ventes. Pas de logos officiels (Marianne, ministères) qui pourraient faire croire à un document de l'administration.
- Relecture obligatoire avant vente : moi, Brahim, et si possible un professionnel (comptable, préventeur, formateur hygiène). Prévoir une case « relu par » dans `08-lancement/checklist-lancement.md`.

### E2. Avertissement à mettre dans chaque produit

Un texte court qui dit que le guide est informatif, qu'il ne remplace pas un conseil juridique ou un professionnel, que la réglementation évolue, et que le commerçant reste responsable de son application.

### E3. Ce qu'il faut régler avant de vendre (à me rappeler)

- Statut pour encaisser (micro-entreprise ou autre) et déclaration de l'activité [À VÉRIFIER avec un comptable ou Orion].
- TVA : franchise ou non, taux applicable à un ebook avec fichiers [À VÉRIFIER].
- CGV pour contenu numérique : droit de rétractation et cas où il ne s'applique pas après téléchargement immédiat avec accord du client [À VÉRIFIER, source officielle].
- Mentions légales sur la page de vente.
- RGPD : consentement clair pour les emails, lien de désinscription, pas d'achat de fichiers d'emails, prospection uniquement sur adresses pro et 2 relances max.
- Licence : usage pour un seul établissement, revente interdite.

## PARTIE F — VENTE ET MARKETING

### F1. Page de vente (structure)

1. Titre qui parle du problème (« Le contrôle d'hygiène arrive ? Sois prêt en une soirée. »)
2. Pour qui c'est
3. Les 3 peurs du commerçant
4. La solution : ce que contient le pack (visuels des PDF et des Excel)
5. Aperçu de quelques pages
6. Pourquoi c'est fiable (sources officielles, date de mise à jour)
7. Prix + offre de lancement
8. FAQ
9. Avertissement + mentions légales
10. Bouton d'achat

### F2. Plateforme de vente

Compare pour moi (prix, commissions, facilité, gestion de la TVA, envoi automatique des fichiers, collecte d'emails) : Payhip, Gumroad, Systeme.io, Lemon Squeezy, Stan Store, et une vente directe via le site. Recommande-moi une option en vérifiant les tarifs actuels.

### F3. Séquence d'emails après le téléchargement gratuit

- J0 : la check-list + bienvenue
- J2 : l'erreur n°1 lors d'un contrôle
- J4 : présentation du pack
- J7 : témoignage réel ou cas concret (jamais inventé)
- J10 : rappel de l'offre + Orion

### F4. Réseaux sociaux

- Rythme lundi / mercredi / vendredi (Meta Business Suite).
- Formats : carrousels « 5 erreurs », check-lists, vidéos voix off NotebookLM, avant/après d'un tableau Excel.
- Prépare 12 posts pour le premier mois du lancement Snack, avec texte, idée de visuel et appel à l'action.

### F5. Prospection

- Messages personnalisés par métier, adresses pro uniquement, relances à J+5 et J+14, deux maximum, refus respectés.
- Proposer d'abord le gratuit, pas la vente directe.

### F6. Indicateurs à suivre

Téléchargements du gratuit, taux d'ouverture des emails, ventes par pack, taux de conversion gratuit → payant, essais Orion venant des ebooks, retours clients. Un tableau dans `09-suivi/indicateurs.md`, mis à jour chaque semaine.

## PARTIE G — DESIGN ET EXPORT

- Style : propre, rassurant, professionnel, couleurs à décider (reprendre la charte Orion si Brahim veut un co-branding).
- Police lisible, taille 11-12 pour le texte.
- Chaque PDF : couverture, sommaire cliquable, numéros de page, en-tête avec le nom du pack, pied de page avec la version.
- Export Markdown → PDF par script (pandoc + WeasyPrint, ou autre solution que tu jugeras plus simple). Installe ce qu'il faut et explique-moi comment relancer l'export.
- Couvertures et mockups : je les ferai dans Canva, donne-moi les dimensions et les textes.

## PARTIE H — PLAN DE A À Z

| Phase | Contenu | Durée indicative | Livrable |
|---|---|---|---|
| 0. Mise en place | Arborescence, CLAUDE.md, README, TODO, git, copie du cahier des charges | Jour 1 | Projet prêt |
| 1. Stratégie | Positionnement, personas, concurrence, prix, lien Orion | Jours 1-2 | Dossier 00-strategie |
| 2. Sources | Règles officielles pour hygiène, 1er salarié, DUERP (snack) | Jours 2-3 | 01-sources complet |
| 3. Gabarit | Gabarit ebook, guide de style, page test (tutoiement vs vouvoiement) | Jour 3 | _modele validé |
| 4. Ebooks Snack | 3 ebooks, chapitre par chapitre, validation à chaque chapitre | Semaines 1-2 | 3 ebooks rédigés |
| 5. Excel Snack | Scripts, 8 fichiers, tests | Semaine 2 | Fichiers testés |
| 6. Gratuit | 2 check-lists | Semaine 2 | PDF gratuits |
| 7. Légal | Avertissement, CGV, mentions, RGPD, licence | Semaine 3 | 06-legal à faire relire |
| 8. Export | PDF finaux, mise en page, mockups | Semaine 3 | 07-export/pdf |
| 9. Vente | Page de vente, FAQ, emails, 12 posts, prospection | Semaine 3 | 05-vente |
| 10. Validation | Relectures, récap pour Brahim, corrections | Semaine 4 | Feu vert |
| 11. Lancement | Mise en ligne, offre de lancement, suivi | Semaine 4 | Pack en vente |
| 12. Duplication | Coiffeur puis Restaurant avec le même gabarit | Mois 2 | Nouveaux packs |
| 13. Amélioration | Retours clients, mises à jour, nouveaux métiers P2 | En continu | Versions 1.1, 1.2… |

Définition de « terminé » pour un pack : 3 ebooks relus, sources vérifiées, aucun [À VÉRIFIER] restant, Excel testés, PDF exportés, avertissement présent, lien Orion suivi, validation de Brahim.

## PARTIE I — TA FAÇON DE TRAVAILLER AVEC MOI

- Réponds en français, simplement, comme à un débutant motivé.
- Avance phase par phase. À la fin de chaque phase : résumé de ce qui est fait, de ce qui reste, des points à vérifier, puis attends mon accord.
- Pour la rédaction : un chapitre à la fois, je relis, je valide, on passe au suivant.
- Tiens TODO.md et CHANGELOG.md à jour, et note chaque décision dans 00-strategie/decisions.md et CLAUDE.md.
- Fais un commit git à chaque étape importante.
- Si quelque chose est flou, pose-moi la question au lieu d'inventer.
- Si tu vois un risque (juridique, réputation, qualité), dis-le-moi clairement.
- Quand tu cherches sur le web, privilégie les sources officielles et note toujours le lien.
- Au début de chaque nouvelle session, relis CLAUDE.md et TODO.md et dis-moi où on en est.

## PARTIE J — QUESTIONS À ME POSER AU DÉMARRAGE

1. Tutoiement ou vouvoiement dans les ebooks ?
2. Nom de la collection et marque affichée (Nova, Orion Stratégies, co-branding, autre) ?
3. Couleurs et style (charte Orion ?) ?
4. Ai-je déjà un statut pour encaisser ? Lequel ?
5. Plateforme de vente préférée, ou je te laisse comparer ?
6. Qu'est-ce que Brahim propose en échange (commission, mois offert, autre) ?
7. Qui peut relire la partie réglementaire ?
8. Est-ce que je connais des commerçants (snack, coiffeur) qui peuvent tester le pack gratuitement contre un avis honnête ?
9. Date de lancement visée ?
10. Combien de temps par jour je peux consacrer au projet ?

Commence maintenant par la Phase 0, puis pose-moi les questions de la Partie J.
