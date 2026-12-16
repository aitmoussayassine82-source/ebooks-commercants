# Prompt Base44 — site « Premier Pas » (version 1)

> **Comment l'utiliser**
> 1. Crée une nouvelle app dans Base44.
> 2. Colle **l'étape 1** dans le chat, envoie, attends que Base44 ait fini, regarde le résultat.
> 3. Passe à l'étape suivante. Une étape à la fois : Base44 travaille mieux sur des demandes courtes.
> 4. Si quelque chose ne va pas, corrige-le avant de passer à la suite (exemple : « Sur la page Catalogue, le filtre ne marche pas sur mobile, corrige-le »).
> 5. Avant de coller, remplace `[TON-EMAIL]` par ton email de contact.
>
> **Abonnement conseillé : Builder.** Il permet le déclencheur « paiement réussi » (étape 6). Avec Starter, l'étape 6 utilise seulement le « plan B » (vérification depuis la page Merci + bouton de rattrapage dans l'admin). Dans les deux cas, il faut un **nom de domaine connecté** pour pouvoir envoyer des emails à des clients qui n'ont pas de compte (voir `guide-de-test.md`).
>
> Vérifié dans la documentation Base44 le 16/12/2026. Base44 change souvent : si une étape ne marche pas comme prévu, demande au chat « Est-ce possible avec mon abonnement ? ».

---

## ÉTAPE 1 — Le projet et le style

```
Tu vas construire avec moi un site de vente d'ebooks en français appelé « Premier Pas ».
Je ne suis pas développeur : explique-moi simplement ce que tu fais, et pose-moi une question si quelque chose n'est pas clair au lieu de deviner.

LE SITE
- Promesse : « Des guides clairs pour faire le premier pas : créer ton entreprise, réussir ton projet de travaux. »
- Public : des débutants (futurs entrepreneurs, particuliers avec un projet de travaux) en France.
- Ton : simple, chaleureux, tutoiement partout, phrases courtes, aucun jargon sans explication.
- Langue : tout le site en français, y compris les messages d'erreur, les boutons et les emails. Montants en euros au format français (19,00 €), dates au format JJ/MM/AAAA.

LE STYLE (pour toutes les pages, construis maintenant le thème et la mise en page commune)
- Couleurs : bleu nuit #1f3a5f (titres, en-tête, boutons secondaires), vert #2e7d5b (boutons d'achat, réussite), orange #c05621 (alertes), fond blanc #ffffff, fond doux #f4f6f9, texte #1e2329.
- Police : Inter (Google Fonts), titres en gras.
- Style moderne et vivant : coins arrondis, ombres légères, beaucoup d'espace.
- Animations fluides et discrètes : apparition des sections au défilement, survol des cartes (léger zoom + ombre), boutons qui réagissent au clic. Toutes les animations doivent être désactivées si le visiteur a activé « réduire les animations » sur son appareil (prefers-reduced-motion).
- Mobile d'abord : tout doit être parfait sur un téléphone de 360 px de large. Boutons d'au moins 44 px de haut. Menu en « burger » sur mobile.
- Rapidité : images compressées (WebP si possible), chargement différé des images sous la ligne de flottaison, pas de vidéo en arrière-plan, pas de bibliothèque lourde inutile.
- Accessibilité : contrastes suffisants, textes alternatifs sur les images, navigation possible au clavier, champs de formulaire avec des étiquettes visibles.

EN-TÊTE (sur toutes les pages publiques)
- Logo texte « Premier Pas » à gauche (lien vers l'accueil).
- Menu : Accueil · Catalogue · Checklist gratuite · Quel guide pour moi ?
- Sur mobile : menu burger.

PIED DE PAGE (sur toutes les pages publiques)
- Liens : Mentions légales · CGV · Confidentialité · Contact ([TON-EMAIL]).
- Phrase : « Nos guides informent, ils ne remplacent pas un professionnel (avocat, expert-comptable, architecte, notaire). »
- « © Premier Pas » suivi de l'année en cours.

RÈGLES D'HONNÊTETÉ (valables pour tout le site, maintenant et plus tard)
- Aucun faux avis, aucun faux témoignage, aucune fausse note en étoiles.
- Aucun faux chiffre (« 1 000 clients satisfaits », « 50 ventes aujourd'hui »…).
- Aucun faux compte à rebours, aucune fausse rareté (« plus que 3 exemplaires »).
- Aucun logo officiel (Marianne, ministères, Urssaf…).
Si une section a besoin d'avis, laisse un emplacement vide et masqué que j'activerai moi-même quand j'aurai de vrais avis.

Pour cette étape, crée seulement le thème, l'en-tête, le pied de page et une page d'accueil vide avec le titre. On construit le reste aux étapes suivantes.
```

---

## ÉTAPE 2 — Les données

```
Crée maintenant les données (entités) du site. Les champs marqués (privé) ne doivent JAMAIS être lisibles depuis les pages publiques : seuls l'admin et les fonctions côté serveur y ont accès. Configure les règles d'accès (sécurité au niveau des lignes) en conséquence.

1. Ebook
- titre (texte, obligatoire)
- slug (texte, unique, ex. « creer-son-entreprise », sert dans l'adresse de la page)
- sous_titre (texte)
- theme (choix : « Créer son entreprise », « Urbanisme et travaux », autre thème ajouté par l'admin)
- type (choix : « ebook » ou « pack »)
- ebooks_inclus (liste de références vers Ebook, seulement si type = pack)
- description_courte (texte, 200 caractères max, pour les cartes)
- description_longue (texte long)
- pour_qui (liste de textes courts)
- sommaire (liste de textes : un titre de chapitre par ligne)
- extrait (texte long : un court passage du guide)
- prix_centimes (nombre entier, ex. 1900 pour 19,00 €)
- couverture (image publique)
- apercu_pages (liste d'images publiques : 4 à 6 pages du guide pour l'aperçu à feuilleter)
- nombre_pages (nombre)
- date_mise_a_jour (date)
- fichier_pdf (privé : référence de fichier en stockage PRIVÉ, voir étape 6)
- actif (oui/non : si non, l'ebook n'apparaît pas sur le site)
- ordre_affichage (nombre)

2. Commande
- numero (texte lisible, ex. « PP-2026-0001 »)
- email_client (texte, obligatoire, toujours en minuscules) : c'est le lien entre la commande et le client. En version 2, le client se connectera avec cet email pour retrouver ses ebooks : ne le perds jamais.
- ebook (référence vers Ebook)
- titre_ebook_au_moment_achat (texte)
- montant_centimes (nombre entier, copié depuis le prix de l'ebook AU MOMENT de la création de la commande, côté serveur)
- devise (texte, « eur »)
- statut (choix : « en_attente_paiement », « payee », « livree », « paiement_refuse », « annulee », « erreur_livraison », « remboursee »)
- checkout_id (privé, texte, unique : identifiant du paiement Stripe)
- payment_id (privé, texte)
- mode (choix : « test » ou « reel »)
- accord_cgv (oui/non) et accord_cgv_date (date et heure)
- renonciation_retractation (oui/non) et renonciation_date (date et heure)
- date_paiement (date et heure)
- date_livraison (date et heure)
- verrou_livraison (privé, texte : sert à empêcher un double traitement, voir étape 6)
- nombre_envois_email (nombre)
- notes_admin (texte long)

3. LienTelechargement (entièrement privé)
- jeton (texte aléatoire d'au moins 32 caractères, unique, impossible à deviner)
- commande (référence vers Commande)
- ebook (référence vers Ebook)
- email_client (texte)
- expire_le (date et heure : 7 jours après la création)
- nombre_telechargements (nombre, commence à 0)
- maximum_telechargements (nombre, 5 par défaut)
- actif (oui/non)

4. Inscrit (privé) — les personnes qui demandent la checklist gratuite
- email (texte, unique, en minuscules)
- prenom (texte, facultatif)
- source (texte, ex. « checklist-accueil », « checklist-page »)
- accord_emails_commerciaux (oui/non : NON par défaut)
- accord_date (date et heure, seulement si oui)
- texte_accord (texte : la phrase exacte que la personne a acceptée)
- date_inscription (date et heure)
- checklist_envoyee (oui/non)
- desinscrit (oui/non) et date_desinscription

5. JournalEmail (privé)
- destinataire (texte)
- type (choix : « livraison_ebook », « renvoi_ebook », « checklist », « alerte_admin »)
- commande (référence vers Commande, facultatif)
- statut (choix : « envoye », « echec »)
- message_erreur (texte)
- date_envoi (date et heure)

6. Alerte (privé)
- type (choix : « paiement_refuse », « email_non_envoye », « commande_payee_non_livree », « erreur_technique »)
- message (texte, en français simple)
- commande (référence vers Commande, facultatif)
- resolue (oui/non)
- date_creation (date et heure)

7. Parametres (une seule ligne, privé sauf les champs publics)
- email_contact (public)
- nom_editeur, adresse_editeur, siret, hebergeur (publics, pour les mentions légales : à compléter par moi)

Ajoute ensuite deux ebooks de départ (actif = oui), sans fichier PDF pour l'instant :
- « Créer son entreprise en France, pas à pas » — slug creer-son-entreprise — thème « Créer son entreprise » — 1900 centimes.
- « Urbanisme : réussir ton projet de travaux » — slug urbanisme-projet-travaux — thème « Urbanisme et travaux » — 1900 centimes.
Et un pack : « Le pack Premier Pas (les 2 guides) » — slug pack-premier-pas — type pack — contient les deux ebooks — 2900 centimes.
Je remplirai les sommaires, extraits, couvertures et aperçus depuis l'admin.
```

---

## ÉTAPE 3 — Les pages publiques

```
Construis maintenant les pages publiques. Elles lisent seulement les champs publics des ebooks actifs.

1. ACCUEIL (/)
- Bandeau principal : titre « Fais le premier pas, sans te perdre dans la paperasse », sous-titre « Des guides clairs et vérifiés pour créer ton entreprise ou réussir ton projet de travaux. », deux boutons : « Voir les guides » (vers /catalogue) et « Quel guide pour moi ? » (fait défiler jusqu'au quiz).
- Section « Nos guides » : une carte par ebook actif (couverture, titre, description courte, prix, bouton « Découvrir »). Au survol (ou au toucher sur mobile), la couverture s'incline légèrement en 3D.
- Section « Pourquoi ces guides » : 3 blocs avec icône — « Vérifiés sur les sites officiels », « Écrits simplement », « Des check-lists pour passer à l'action ». Aucun chiffre inventé.
- Section mini-quiz « Quel guide est fait pour toi ? » (voir plus bas).
- Section checklist gratuite : titre « Reçois gratuitement la checklist : les étapes pour créer ton entreprise », le formulaire décrit à l'étape 4.
- Questions fréquentes (accordéon) : « Comment je reçois mon guide ? » (par email, juste après la confirmation du paiement, avec un lien valable 7 jours), « Sous quel format ? » (PDF, lisible sur téléphone, tablette, ordinateur), « Le guide remplace-t-il un professionnel ? » (non, il informe), « Le paiement est-il sécurisé ? » (oui, il passe par Stripe ; nous ne voyons jamais ta carte), « Je n'ai rien reçu, que faire ? » (vérifie tes spams puis écris à l'email de contact).

2. MINI-QUIZ « Quel guide est fait pour toi ? » (composant sur l'accueil + page /quiz)
- 3 questions, une à la fois, avec une barre de progression et une transition glissée entre les questions :
  Q1 « Quel est ton projet ? » : Lancer une activité / Faire des travaux chez moi / Les deux.
  Q2 « Où en es-tu ? » : Juste une idée / Je prépare / Je me lance très bientôt.
  Q3 « Qu'est-ce qui te bloque le plus ? » : Les démarches / Les règles et les délais / Ne pas savoir par où commencer.
- Résultat : Q1 = activité → guide « Créer son entreprise » ; travaux → guide « Urbanisme » ; les deux → le pack. Les réponses Q2 et Q3 changent seulement la phrase d'encouragement affichée (ex. « Juste une idée ? Commence par le chapitre 1 : valider ton idée. »).
- Résultat affiché avec la couverture, le prix, un bouton « Voir ce guide » et un lien « Recommencer le quiz ».
- Le quiz ne collecte aucune donnée.

3. CATALOGUE (/catalogue)
- Barre de recherche (cherche dans le titre, le sous-titre, la description et le sommaire, sans tenir compte des accents ni des majuscules ; résultats mis à jour pendant la frappe).
- Filtres par thème sous forme de pastilles cliquables (« Tous », puis un par thème existant).
- Grille de cartes (1 colonne sur mobile, 2 sur tablette, 3 sur ordinateur), triées par ordre_affichage.
- Si aucun résultat : « Aucun guide ne correspond à ta recherche. Essaie un autre mot ou affiche tous les guides. » avec un bouton « Tout afficher ».

4. PAGE D'UN EBOOK (/ebook/[slug])
- Couverture en grand, titre, sous-titre, thème, nombre de pages, date de mise à jour (« À jour au JJ/MM/AAAA »).
- APERÇU À FEUILLETER : les images apercu_pages affichées comme un petit livre. Sur ordinateur : flèches et clic pour tourner la page avec une animation de page qui tourne. Sur mobile : glisser du doigt. Indicateur « Page 2 / 5 ». Les images se chargent seulement quand on ouvre l'aperçu.
- « Pour qui ? » (liste pour_qui), « Au sommaire » (liste numérotée), « Extrait » (bloc citation dépliable « Lire l'extrait »).
- Bloc d'achat (fixe en bas de l'écran sur mobile, dans une colonne à droite sur ordinateur) : prix, bouton vert « Acheter — 19,00 € », mention « Paiement sécurisé par Stripe · PDF envoyé par email ».
- Pour un pack : afficher les guides inclus avec leurs couvertures.
- Mention en bas : « Ce guide informe, il ne remplace pas un professionnel. »
- Si le slug n'existe pas ou que l'ebook n'est pas actif : page « Ce guide n'existe pas (ou plus). » avec un bouton vers le catalogue.

5. PAGE 404 pour toute adresse inconnue, avec un bouton « Revenir à l'accueil ».
```

---

## ÉTAPE 4 — La checklist gratuite

```
Construis la checklist gratuite : une page /checklist-gratuite et le même formulaire sur l'accueil.

LE FORMULAIRE
- Titre : « La checklist gratuite : les étapes pour créer ton entreprise »
- Champ « Ton prénom » (facultatif).
- Champ « Ton email » (obligatoire).
- Case à cocher, NON cochée par défaut, séparée et facultative : « J'accepte de recevoir de temps en temps des emails de Premier Pas (conseils, nouveaux guides). Je peux me désinscrire à tout moment. »
- Bouton : « Recevoir ma checklist ».
- Petit texte sous le bouton : « Ton email sert à t'envoyer la checklist. Détails dans notre politique de confidentialité. » (lien vers /confidentialite).
- Recevoir la checklist ne dépend PAS de la case : on peut la recevoir sans accepter les emails commerciaux.

LE FICHIER
- La checklist est un PDF gratuit : mets-le en stockage de fichier (je l'ajouterai depuis l'admin, champ « PDF de la checklist » dans Parametres).

CE QUI SE PASSE AU CLIC (dans une fonction côté serveur « inscrireChecklist »)
1. Vérifier le format de l'email. Si invalide : message sous le champ « Cet email ne semble pas valide. Vérifie-le (exemple : prenom@exemple.fr). »
2. Protection anti-abus : pas plus de 3 demandes par email et par heure ; un champ caché anti-robot (si rempli, ne rien faire mais afficher le message de succès).
3. Créer l'Inscrit, ou le mettre à jour s'il existe déjà. Si la case est cochée : accord_emails_commerciaux = oui, accord_date = maintenant, texte_accord = la phrase exacte. Si la case n'est pas cochée : ne JAMAIS passer un accord existant de non à oui, et ne pas effacer un accord déjà donné.
4. Envoyer l'email « Ta checklist Premier Pas » avec le lien vers le PDF, et l'enregistrer dans JournalEmail.
5. Si l'envoi réussit : checklist_envoyee = oui. Message à l'écran : « C'est envoyé ! Regarde ta boîte mail (et tes spams). » + un bouton « Télécharger tout de suite » pour l'avoir sans attendre.
6. Si l'envoi échoue : JournalEmail en « echec », créer une Alerte « email_non_envoye », et afficher : « Oups, l'email n'est pas parti. Tu peux télécharger la checklist ici : » + bouton de téléchargement. « Si le problème continue, écris-nous à [TON-EMAIL]. »

L'EMAIL DE LA CHECKLIST
- Objet : « Ta checklist Premier Pas est là »
- Texte : « Bonjour [prénom ou rien], voici ta checklist « Les étapes pour créer ton entreprise » : [bouton Télécharger la checklist]. Coche les étapes au fur et à mesure. Tu veux aller plus loin ? Le guide complet « Créer son entreprise en France, pas à pas » t'explique chaque étape : [lien vers la page du guide]. À bientôt, Premier Pas. »
- En bas de chaque email commercial futur : un lien de désinscription en un clic (page /desinscription?jeton=… qui passe desinscrit = oui et accord_emails_commerciaux = non). Prévois cette page dès maintenant.
```

---

## ÉTAPE 5 — Le paiement Stripe (mode TEST uniquement)

```
Installe Stripe pour mon app, en MODE TEST uniquement. Je ne veux aucun paiement réel pour l'instant. Ne passe pas en mode réel et ne me demande pas de clés réelles.

LE PARCOURS D'ACHAT
1. Sur la page d'un ebook, le bouton « Acheter » ouvre une fenêtre (ou une page /commande/[slug] sur mobile) avec :
   - Le récapitulatif : couverture, titre, prix.
   - Champ « Ton email » (obligatoire) : « C'est à cette adresse que tu recevras ton guide. » + champ « Confirme ton email » (les deux doivent être identiques).
   - Case obligatoire : « J'ai lu et j'accepte les conditions générales de vente » (lien vers /cgv, s'ouvre dans un nouvel onglet).
   - Case obligatoire : « Je demande à recevoir le guide tout de suite après le paiement et je reconnais que je perds alors mon droit de rétractation. »
   - Bouton vert « Payer 19,00 € » (montant réel de l'ebook), désactivé tant que les champs et les deux cases ne sont pas remplis.
   - Mention : « Tu vas être redirigé vers Stripe, notre prestataire de paiement sécurisé. »
2. Au clic, appeler une fonction côté serveur « creerPaiement » qui :
   - reçoit SEULEMENT l'identifiant de l'ebook, l'email et les deux accords (jamais un prix envoyé par la page) ;
   - relit l'ebook dans la base et vérifie qu'il est actif ;
   - crée une Commande : statut « en_attente_paiement », montant = prix actuel de l'ebook lu côté serveur, email en minuscules, accords avec leur date et heure, mode = test ;
   - crée le paiement Stripe avec base44.asServiceRole.payments.createCheckout : items = [{ name: titre de l'ebook, amount: prix_centimes, quantity: 1 }], currency « eur », presentation « redirect », buyer.email = l'email du client, metadata = { commande_id, ebook_id }, idempotency_key = l'identifiant de la commande, success_path = « /merci?commande=[id de la commande] », cancel_path = « /paiement-annule?commande=[id] » ;
   - enregistre le checkout_id dans la Commande ;
   - renvoie seulement l'adresse de redirection vers Stripe.
3. La page redirige le client vers la page de paiement Stripe.

SI LA CRÉATION DU PAIEMENT ÉCHOUE
- Message : « Le paiement n'a pas pu démarrer. Rien n'a été débité. Réessaie dans un instant. Si ça continue, écris-nous à [TON-EMAIL]. »
- Créer une Alerte « erreur_technique » avec le détail.

PAIEMENT REFUSÉ PAR LA BANQUE
- Stripe affiche lui-même le refus sur sa page et laisse le client réessayer avec une autre carte.
- Si le client abandonne et revient sur /paiement-annule : page « Paiement non effectué. Aucun montant n'a été débité. » avec un bouton « Réessayer » (relance le parcours pour le même ebook) et un lien vers le contact. Passer la commande en « annulee ».
- Si Base44 reçoit un événement de paiement échoué ou refusé (payment_failed / payment_declined) : passer la commande en « paiement_refuse » et créer une Alerte « paiement_refuse ».

SÉCURITÉ
- Aucune clé secrète Stripe (ni aucune autre clé) ne doit apparaître dans le code des pages, dans la console du navigateur, ni dans une adresse. Les clés restent dans les secrets gérés par Base44.
- Toutes les opérations de paiement se font dans des fonctions côté serveur.
```

---

## ÉTAPE 6 — Confirmer le paiement et livrer l'ebook

```
Construis maintenant la livraison de l'ebook. Règle d'or : l'ebook n'est envoyé QUE lorsqu'un appel côté serveur a confirmé auprès de Stripe que le paiement est « paid ». Afficher la page Merci ne doit JAMAIS suffire à livrer.

A. FICHIERS PDF PRIVÉS
- Les PDF des ebooks sont envoyés depuis l'admin avec UploadPrivateFile (stockage PRIVÉ). On garde seulement leur référence (file_uri) dans Ebook.fichier_pdf.
- Aucune page publique ne doit pouvoir lire ce champ.

B. FONCTION CÔTÉ SERVEUR « livrerCommande(commande_id) » — c'est la SEULE fonction qui livre
1. Relire la Commande. Si son statut est déjà « livree » : ne rien faire et renvoyer « déjà livrée » (une même commande n'est JAMAIS traitée deux fois).
2. Vérifier le paiement auprès de Stripe avec base44.asServiceRole.payments.listPurchases({ checkout_id }) : le statut doit être « paid » et le montant doit correspondre à montant_centimes. Sinon : ne rien envoyer.
3. Poser le verrou : si verrou_livraison est déjà rempli depuis moins de 2 minutes, s'arrêter (une autre livraison est en cours) ; sinon écrire un identifiant unique dans verrou_livraison, relire la commande et continuer seulement si c'est bien notre identifiant.
4. Passer la commande en « payee » (avec date_paiement et payment_id).
5. Créer un LienTelechargement par fichier : un seul pour un ebook, un par ebook inclus pour un pack. Jeton aléatoire d'au moins 32 caractères, expire dans 7 jours, 5 téléchargements maximum.
6. Envoyer l'email de livraison (voir D) au email_client de la commande. Enregistrer l'envoi dans JournalEmail.
7. Si l'email part : statut « livree », date_livraison = maintenant, nombre_envois_email + 1, vider le verrou.
8. Si l'email échoue : statut « erreur_livraison », JournalEmail en « echec », Alerte « email_non_envoye » avec le numéro de commande, vider le verrou. Le client voit le message prévu sur la page Merci (voir C).

C. DEUX CHEMINS QUI APPELLENT livrerCommande (les deux peuvent arriver, la fonction gère les doublons)
1. Déclencheur automatique côté serveur (workflow) : « quand un paiement réussit » (événement app_payment / payment_succeeded), retrouver la commande grâce au checkout_id ou à metadata.commande_id et appeler livrerCommande. Il doit marcher en mode test comme en mode réel. Si ce déclencheur n'est pas disponible avec mon abonnement, dis-le-moi et utilise seulement les chemins 2 et 3.
2. Page Merci (/merci?commande=…) : la page appelle une fonction côté serveur « verifierCommande(commande_id) ». Cette fonction vérifie le paiement auprès de Stripe (listPurchases) et appelle livrerCommande si c'est payé. Elle renvoie seulement le statut, jamais de lien de téléchargement.
3. Admin : bouton « Vérifier les paiements en attente » (voir étape 7).

D. L'EMAIL DE LIVRAISON
- Objet : « Ton guide Premier Pas : [titre] »
- Texte : « Bonjour, merci pour ton achat ! Commande n° [numero] — [titre] — [montant] €. Télécharge ton guide ici : [bouton Télécharger mon guide] (un bouton par guide pour un pack). Ce lien est valable 7 jours et permet 5 téléchargements : enregistre le PDF sur ton téléphone ou ton ordinateur. Un souci ? Réponds à cet email ou écris à [TON-EMAIL] en indiquant ton numéro de commande. Premier Pas. »
- Le bouton pointe vers /telechargement?jeton=[jeton] (pas directement vers le fichier).

E. PAGE MERCI (/merci?commande=…)
Elle appelle verifierCommande toutes les 3 secondes pendant 60 secondes maximum, et affiche selon le statut :
- en attente : animation de chargement + « Nous attendons la confirmation de ta banque… Ne ferme pas cette page. »
- livree : animation de réussite + « Paiement confirmé ! Ton guide vient de partir à [email masqué, ex. y***@gmail.com]. Regarde ta boîte mail (et tes spams). »
- erreur_livraison : « Ton paiement est bien confirmé, mais l'email n'est pas parti. Pas d'inquiétude : nous avons été prévenus et nous t'envoyons ton guide au plus vite. Ton numéro de commande : [numero]. »
- paiement_refuse ou annulee : « Le paiement n'a pas abouti. Aucun montant n'a été débité. » + bouton « Réessayer ».
- toujours en attente après 60 secondes : « La confirmation prend plus de temps que prévu. Dès que ta banque confirme, tu reçois ton guide par email. Garde ton numéro de commande : [numero]. » et créer une Alerte « commande_payee_non_livree » si Stripe dit payé mais que la livraison n'est pas faite.
La page ne montre jamais de lien de téléchargement.

F. PAGE TÉLÉCHARGEMENT (/telechargement?jeton=…)
Elle appelle une fonction côté serveur « obtenirTelechargement(jeton) » qui :
- vérifie que le jeton existe, est actif, n'est pas expiré, n'a pas dépassé le maximum, et que la commande est « livree » ou « payee » ;
- augmente nombre_telechargements de 1 ;
- crée un lien temporaire avec CreateFileSignedUrl (expires_in = 300 secondes) et le renvoie.
La page affiche la couverture, le titre et un bouton « Télécharger le PDF » (« Il te reste X téléchargements, jusqu'au JJ/MM/AAAA »).
Messages d'erreur :
- jeton inconnu : « Ce lien n'est pas valide. Vérifie que tu as copié l'adresse en entier. »
- expiré ou maximum atteint : « Ce lien a expiré. Écris-nous à [TON-EMAIL] avec ton numéro de commande : on te renvoie ton guide. »
```

---

## ÉTAPE 7 — L'espace admin

```
Construis l'espace admin sous /admin. Il est réservé aux utilisateurs connectés avec le rôle « admin » (moi seul). Toute personne non connectée ou non admin qui ouvre /admin voit « Accès réservé » avec un bouton de connexion, et aucune donnée. Chaque fonction côté serveur de l'admin vérifie AUSSI elle-même que l'utilisateur est admin (ne pas se fier seulement à la page).

MENU DE L'ADMIN : Tableau de bord · Ebooks · Ventes · Inscrits · Emails · Alertes · Paramètres

1. TABLEAU DE BORD
- Chiffres réels uniquement : nombre de ventes et total encaissé (aujourd'hui, 30 derniers jours, depuis le début), avec un sélecteur « test / réel » (mode test par défaut).
- Nombre d'inscrits à la checklist, et combien ont accepté les emails commerciaux.
- Bandeau orange en haut si des alertes ne sont pas résolues : « 2 alertes à traiter » (lien vers Alertes).
- Bouton « Vérifier les paiements en attente » : pour chaque commande « en_attente_paiement » ou « payee » de moins de 7 jours, appelle verifierCommande puis livrerCommande si c'est payé. Affiche le résultat (« 1 commande livrée, 3 toujours en attente »).

2. EBOOKS
- Liste avec couverture, titre, prix, statut actif, nombre de ventes.
- Bouton « Ajouter un ebook » et bouton « Modifier » : formulaire avec tous les champs de l'entité Ebook. Téléversement de la couverture et des pages d'aperçu (stockage public) et du PDF (stockage PRIVÉ via UploadPrivateFile). Prix saisi en euros (ex. 19,00), enregistré en centimes.
- Changer un prix ne change PAS le montant des commandes déjà créées.
- Interrupteur actif / inactif.
- Bouton « Voir la page » pour ouvrir la page publique.
- Vérifications : titre et slug obligatoires, slug unique, prix supérieur à 0, PDF obligatoire pour activer un ebook (« Ajoute le PDF avant d'activer cet ebook »).

3. VENTES
- Tableau : date, numéro, email, ebook, montant, mode (test/réel), statut (pastille de couleur : vert livrée, orange en attente, rouge erreur/refusé).
- Filtres : statut, ebook, mode, période ; recherche par email ou numéro. Export CSV.
- Fiche d'une commande : tous les détails, l'historique des emails (JournalEmail) et des liens de téléchargement (téléchargements utilisés, date d'expiration).
- Bouton « Renvoyer l'ebook » : demande confirmation (« Renvoyer le guide à client@exemple.fr ? »), désactive les anciens liens, crée de nouveaux liens (7 jours, 5 téléchargements) et renvoie l'email (type « renvoi_ebook »). Possible seulement si le paiement est confirmé par Stripe. Champ facultatif pour corriger l'email du client (le nouvel email est enregistré et l'ancien gardé dans notes_admin).
- Zone notes_admin.

4. INSCRITS
- Tableau : date, email, prénom, source, emails commerciaux (oui/non + date de l'accord), checklist envoyée, désinscrit.
- Filtre « a accepté les emails commerciaux » et export CSV (l'export marketing ne contient QUE les personnes qui ont accepté et ne sont pas désinscrites).
- Bouton « Renvoyer la checklist » et bouton « Supprimer cette personne » (droit à l'effacement), avec confirmation.

5. EMAILS
- Journal de tous les emails envoyés : date, destinataire, type, statut, message d'erreur. Filtre « échecs seulement ».

6. ALERTES
- Liste des alertes non résolues en premier, avec le message en français, le lien vers la commande et un bouton « Marquer comme résolue ».
- Chaque nouvelle alerte envoie aussi un email à l'adresse de contact (type « alerte_admin »), au maximum un par heure pour le même type d'alerte.

7. PARAMÈTRES
- Email de contact, nom de l'éditeur, adresse, SIRET, hébergeur (utilisés dans les mentions légales).
- PDF de la checklist gratuite.
```

---

## ÉTAPE 8 — Pages légales et vérification finale

```
1. Crée trois pages légales, dans un style sobre et lisible, avec un bandeau jaune en haut : « Page à compléter et à faire relire avant toute vente réelle. »

MENTIONS LÉGALES (/mentions-legales)
Sections avec des emplacements [À COMPLÉTER] : éditeur du site (nom ou raison sociale, statut, adresse, SIRET, email de contact — repris depuis Parametres), directeur de la publication, hébergeur (nom, adresse, téléphone), propriété intellectuelle (les guides et textes du site sont protégés, toute copie ou revente est interdite).

CGV (/cgv)
Sections avec des emplacements [À COMPLÉTER] : objet ; produits (guides numériques au format PDF) ; prix (en euros, [TTC / TVA non applicable — à compléter]) ; commande ; paiement (Stripe) ; livraison (email avec lien de téléchargement valable 7 jours et 5 téléchargements) ; droit de rétractation (pour un contenu numérique fourni immédiatement, le client demande l'exécution immédiate et reconnaît perdre son droit de rétractation, conformément au Code de la consommation — [À COMPLÉTER / FAIRE VALIDER]) ; problème de téléchargement ; responsabilité (les guides informent et ne remplacent pas un professionnel) ; données personnelles (renvoi vers la politique de confidentialité) ; médiation de la consommation [À COMPLÉTER] ; droit applicable.

CONFIDENTIALITÉ (/confidentialite)
Sections avec des emplacements [À COMPLÉTER] : responsable du traitement ; données collectées (email, prénom facultatif, données de commande ; les données de carte sont traitées par Stripe, jamais par nous) ; pourquoi (livrer les guides, envoyer la checklist, emails commerciaux seulement avec accord) ; base légale ; durée de conservation [À COMPLÉTER] ; destinataires et sous-traitants (Base44 pour l'hébergement, Stripe pour le paiement, le service d'envoi d'emails) ; transferts hors de l'Union européenne [À COMPLÉTER] ; tes droits (accès, rectification, effacement, opposition, retrait du consentement, réclamation auprès de la CNIL) ; contact.

2. Vérification finale : fais une relecture de tout le site et donne-moi une liste courte de :
- tout ce qui ne marche pas encore ou n'a pas pu être construit avec mon abonnement ;
- toute clé ou donnée privée qui serait visible côté navigateur (il ne doit y en avoir aucune) ;
- les textes encore en anglais (il ne doit y en avoir aucun) ;
- l'affichage sur un écran de 360 px de large (aucun texte coupé, aucun défilement horizontal).
```

---

## VERSION 2 — à prévoir, NE PAS construire maintenant

> Ne colle pas ce bloc dans Base44 pour l'instant. Il sert à savoir où on va.

- Espace client : le client se connecte avec l'email de sa commande (lien magique par email) et retrouve « Mes guides » : toutes ses commandes livrées, avec un bouton de téléchargement qui crée un lien temporaire à chaque clic.
- C'est possible parce que, dès la version 1, chaque Commande garde `email_client` en minuscules.
- Base44 : `base44.payments.listPurchases()` liste les achats de l'utilisateur connecté faits avec son email.
- À prévoir aussi : les mises à jour des guides (« une nouvelle version est disponible »), et les factures téléchargeables.
