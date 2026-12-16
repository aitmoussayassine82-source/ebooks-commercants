# Guide de test — site « Premier Pas »

> À suivre **après** avoir construit le site avec `prompt-base44.md` (étapes 1 à 8).
> Tout se fait en **mode test** : aucun vrai paiement, aucune vraie carte.
> Informations vérifiées le **16/12/2026** (documentation Base44, documentation Stripe, service-public.gouv.fr). Base44 change souvent : si un menu n'est pas au même endroit, cherche dans l'aide Base44 ou demande au chat de Base44.

---

## 0. Avant de commencer

Il te faut :

- [ ] Le site construit dans Base44 (étapes 1 à 8 du prompt).
- [ ] Les fichiers à mettre en ligne :
  - `ebook-creation-entreprise.pdf`
  - `ebook-urbanisme.pdf`
  - `checklist-gratuite.pdf`
  - les images de couverture et d'aperçu (dossier `a-mettre-dans-base44/` si tu les as générées, sinon des captures des PDF).
- [ ] **Deux adresses email à toi** : une pour l'admin, une autre pour jouer le « client » (par exemple une adresse Gmail personnelle). Comme ça, tu vois exactement ce que reçoit un client.
- [ ] Un abonnement Base44 payant et un **nom de domaine connecté** si tu veux tester l'envoi d'emails à une adresse qui n'a pas de compte sur ton app (voir encadré ci-dessous).

> **Pourquoi le domaine ?** D'après la documentation Base44, l'envoi d'emails à des personnes qui ne sont pas inscrites sur ton app demande un abonnement payant **et** un domaine personnalisé. Sans ça, tes clients ne recevraient pas leur guide. Les abonnements payants incluent un domaine gratuit pendant 1 an (à vérifier au moment où tu t'abonnes).

---

## 1. Mettre les PDF en ligne

1. Connecte-toi à ton app et ouvre **/admin** (avec ton compte admin).
2. Menu **Ebooks** → « Modifier » sur « Créer son entreprise en France, pas à pas ».
   - Ajoute la couverture et 3 à 5 pages d'aperçu (stockage **public**).
   - Ajoute le PDF `ebook-creation-entreprise.pdf` dans le champ PDF (stockage **privé**).
   - Vérifie le prix : **19,00 €**. Active l'ebook.
3. Fais pareil pour « Urbanisme : réussir ton projet de travaux » avec `ebook-urbanisme.pdf` (19,00 €).
4. Le **pack** (29,00 €) : vérifie qu'il contient bien les deux ebooks.
5. Menu **Paramètres** → ajoute `checklist-gratuite.pdf` et ton email de contact.

**Vérifie que le PDF est bien privé :**

- [ ] Ouvre la page publique d'un ebook, fais clic droit → « Afficher le code source » (ou ouvre les outils du navigateur) : tu ne dois trouver **aucune adresse** qui mène au PDF complet.
- [ ] Ouvre une fenêtre de navigation privée (non connecté) : tu ne dois pas pouvoir télécharger le PDF payant.

---

## 2. Connecter Stripe en mode test

1. Si ce n'est pas déjà fait, l'étape 5 du prompt a installé Stripe. Base44 crée d'abord un **compte Stripe de test** (un « bac à sable »).
2. Vérifie dans Base44 : **Tableau de bord de l'app → Intégrations → Stripe**. Tu dois voir que le mode est **test**.
3. **Publie l'app** : le paiement ne fonctionne que sur l'app **publiée**, pas dans l'aperçu de l'éditeur.
4. Base44 propose un bouton du type « **Try a test payment** » : tu peux l'utiliser pour un premier essai.

> **Important — le délai de 60 jours.** D'après la documentation Base44, le compte Stripe de test doit être « réclamé » (*claim*) dans les **60 jours** pour être conservé et passer ensuite en réel. Note la date dans ton agenda.

**Sécurité, à vérifier :**

- [ ] Aucune clé Stripe ne s'affiche dans les pages, la console du navigateur ou les adresses (une clé secrète commence en général par `sk_` : il ne doit y en avoir **aucune**).

---

## 3. Les cartes de test Stripe

Ce sont de **fausses cartes** fournies par Stripe. Elles ne marchent qu'en mode test.

Pour toutes : **date d'expiration** = n'importe quelle date future (ex. 12/34), **CVC** = 3 chiffres au choix (ex. 123), **nom** et **code postal** au choix.

| Numéro de carte | Ce qui se passe |
|---|---|
| `4242 4242 4242 4242` | Paiement **réussi** |
| `4000 0025 0000 0003` | Paiement réussi (carte française) |
| `4000 0027 6000 3184` | Demande une **validation 3D Secure** (fenêtre de confirmation) |
| `4000 0000 0000 0002` | Paiement **refusé** (refus générique) |
| `4000 0000 0000 9995` | Refusé : **fonds insuffisants** |
| `4000 0000 0000 9987` | Refusé : **carte perdue** |

Source : docs.stripe.com/testing (vérifié le 16/12/2026).

---

## 4. Test n° 1 — Un achat qui réussit

1. Ouvre l'app **publiée** dans une fenêtre de navigation privée (tu joues le client).
2. Va sur la page de l'ebook « Créer son entreprise » → **Acheter**.
3. Remplis l'email « client » deux fois, coche les **deux cases** (CGV + renonciation au droit de rétractation).
   - [ ] Le bouton « Payer 19,00 € » est grisé tant que tout n'est pas rempli.
   - [ ] Si les deux emails sont différents, un message te le dit.
4. Clique sur **Payer** → tu arrives sur la page Stripe.
   - [ ] Le montant affiché est **19,00 €**.
5. Paie avec `4242 4242 4242 4242`.
6. Tu reviens sur **/merci**.
   - [ ] D'abord « Nous attendons la confirmation de ta banque… », puis « Paiement confirmé ! Ton guide vient de partir à y***@… ».
   - [ ] **Aucun lien de téléchargement** n'apparaît sur cette page.
7. Ouvre la boîte mail « client ».
   - [ ] L'email « Ton guide Premier Pas : … » est arrivé (regarde aussi les **spams**).
   - [ ] Le numéro de commande et le montant sont corrects.
8. Clique sur **Télécharger mon guide**.
   - [ ] La page /telechargement affiche « Il te reste 4 téléchargements, jusqu'au … ».
   - [ ] Le PDF s'ouvre et c'est **le bon** guide.
9. Côté admin, menu **Ventes** :
   - [ ] La commande est en **« livrée »**, mode **test**, 19,00 €.
   - [ ] Dans sa fiche : 1 email envoyé, 1 lien de téléchargement.

**Refais le test avec le pack (29,00 €)** :

- [ ] L'email contient **deux boutons**, un par guide.
- [ ] Chaque bouton ouvre le bon PDF.

**Refais un achat avec `4000 0027 6000 3184` (3D Secure)** :

- [ ] La fenêtre de validation apparaît ; après validation, le parcours finit comme ci-dessus.

---

## 5. Test n° 2 — Un paiement refusé

1. Recommence un achat, mais paie avec `4000 0000 0000 0002`.
   - [ ] Stripe affiche un message de refus et te laisse réessayer.
   - [ ] **Aucun email** de livraison n'est envoyé.
2. Essaie aussi `4000 0000 0000 9995` (fonds insuffisants).
3. Sur la page Stripe, clique sur le lien de retour / annulation.
   - [ ] Tu arrives sur **/paiement-annule** : « Paiement non effectué. Aucun montant n'a été débité. » avec un bouton **Réessayer**.
4. Côté admin :
   - [ ] La commande est en « annulée » ou « paiement refusé » (pastille rouge), **jamais** en « livrée ».
   - [ ] Si Base44 a reçu l'événement de refus, une **alerte** « paiement refusé » apparaît.

---

## 6. Test n° 3 — Les cas pièges

| Test | Ce que tu fais | Ce qui doit se passer |
|---|---|---|
| Pas de double livraison | Après un achat réussi, **actualise /merci** plusieurs fois | Un seul email de livraison ; le compteur d'envois reste à 1 |
| Page Merci sans payer | Tape à la main `/merci?commande=n-importe-quoi` | Aucun email, aucun lien ; message d'attente ou d'erreur |
| Lien de téléchargement trafiqué | Change une lettre du jeton dans l'adresse | « Ce lien n'est pas valide… » |
| Limite de téléchargements | Télécharge 5 fois, puis une 6ᵉ | « Ce lien a expiré… » |
| Renvoi par l'admin | Ventes → fiche → **Renvoyer l'ebook** | Nouvel email ; les anciens liens ne marchent plus |
| Rattrapage | Tableau de bord → **Vérifier les paiements en attente** | Le résultat s'affiche (« X livrée(s), Y en attente ») |
| Accès admin | Ouvre /admin en navigation privée (non connecté) | « Accès réservé », aucune donnée visible |
| Mobile | Ouvre le site sur ton téléphone (ou largeur 360 px) | Aucun texte coupé, pas de défilement de côté |

> **À vérifier pendant ce test :** le déclencheur automatique « paiement réussi » (workflow) se déclenche-t-il aussi en **mode test** ? Pour le savoir : après un achat, regarde si la commande passe en « livrée » **même si tu fermes /merci tout de suite**. Si non, la livraison repose sur la page Merci et le bouton de rattrapage : c'est prévu, mais note-le.

---

## 7. Test n° 4 — La checklist gratuite

1. En navigation privée, va sur **/checklist-gratuite**.
2. Entre un email **sans** cocher la case « emails de Premier Pas ».
   - [ ] Message « C'est envoyé ! » + bouton « Télécharger tout de suite ».
   - [ ] L'email « Ta checklist Premier Pas est là » arrive, avec le bon PDF.
   - [ ] Admin → Inscrits : emails commerciaux = **non**.
3. Recommence avec un autre email, **en cochant** la case.
   - [ ] Admin → Inscrits : emails commerciaux = **oui**, avec la date.
4. Entre un email mal écrit (ex. `prenom@exemple`).
   - [ ] Message « Cet email ne semble pas valide… ».
5. Envoie 4 fois de suite le même email.
   - [ ] La 4ᵉ fois, la demande est bloquée (limite de 3 par heure).
6. Teste la **désinscription** (lien en bas d'un email commercial, ou page /desinscription).
   - [ ] Admin → Inscrits : désinscrit = **oui**, emails commerciaux = **non**.
7. Export CSV « marketing » :
   - [ ] Il ne contient **que** les personnes qui ont accepté et ne se sont pas désinscrites.

---

## 8. Test n° 5 — Les alertes

- [ ] Admin → **Emails** : tous les envois de tes tests apparaissent, avec leur statut.
- [ ] Admin → **Alertes** : les alertes de tes tests (paiement refusé…) apparaissent ; « Marquer comme résolue » fonctionne.
- [ ] Tu reçois un email d'alerte sur ton adresse de contact (au maximum un par heure pour le même type).

**Quand tu as fini les tests :** passe le sélecteur du tableau de bord sur « réel » : il doit afficher **0 vente** (les tests ne doivent pas se mélanger aux vraies ventes).

---

## 9. Avant d'accepter de vrais paiements

> Ne passe **pas** en mode réel tant que toutes ces cases ne sont pas cochées. Ce guide t'informe ; pour les points juridiques et fiscaux, fais-toi confirmer par un professionnel (expert-comptable, avocat, ou les services gratuits de ta CCI).

### 9.1 Ton entreprise

- [ ] **Tu as une entreprise déclarée** (par exemple une micro-entreprise, sur formalites.entreprises.gouv.fr) **avant** la première vente réelle. Vendre des guides de façon régulière est une activité professionnelle.
- [ ] Tu as ton numéro **SIREN/SIRET** et tu l'as mis dans Admin → Paramètres (il apparaît dans les mentions légales).
- [ ] Tu sais comment tu vas **déclarer ton chiffre d'affaires** (Urssaf) et tu as un **compte bancaire** dédié pour recevoir les virements de Stripe.

### 9.2 La TVA

- [ ] Si tu es en **franchise en base de TVA**, tes prix s'affichent sans TVA, et tes factures portent la mention : « TVA non applicable, art. L. 223 et s. du code des impositions sur les biens et services (CIBS) » (l'ancienne mention « art. 293 B du CGI » est tolérée jusqu'au 31/12/2027). Mets la bonne mention dans tes **CGV**.
- [ ] **À vérifier :** le **seuil de franchise** qui s'applique à la vente de guides PDF (vente de biens ou prestation de services ?) et le **taux de TVA** applicable aux ebooks si tu dépasses ce seuil. Pose la question à ton service des impôts des entreprises (SIE) ou à un expert-comptable.
- [ ] **À vérifier :** les règles de TVA si tu vends à des clients **hors de France** (autres pays de l'UE).

### 9.3 Les pages légales (étape 8 du prompt)

- [ ] **Mentions légales** complétées : nom, statut, adresse, SIRET, email, hébergeur. D'après le site officiel, l'absence de ces informations est sanctionnée (jusqu'à 75 000 € d'amende pour une entreprise individuelle, 375 000 € pour une société).
- [ ] **CGV** complétées, sans aucun « [À COMPLÉTER] » restant : prix, paiement, livraison, rétractation, réclamations, **médiateur**.
- [ ] **Médiateur de la consommation** : tout professionnel qui vend à des consommateurs doit en **désigner un** (référencé par la CECMC) et donner ses coordonnées à ses clients. Choisis-en un et ajoute-le dans les CGV.
- [ ] **Politique de confidentialité** complétée : durée de conservation, sous-traitants (Base44, Stripe, service d'emails), transferts hors UE.
- [ ] Le **bandeau jaune** « Page à compléter » est retiré seulement quand tout est rempli et relu.

### 9.4 Le droit de rétractation (contenu numérique)

D'après service-public.gouv.fr : pour un achat en ligne, le client a en principe **14 jours** pour changer d'avis. **Exception** : un contenu numérique fourni sans support matériel, dont la fourniture a commencé **avec l'accord** du client et pour lequel il a **renoncé** à son droit de rétractation. Si le vendeur n'informe pas le client de son droit, le délai est **prolongé de 12 mois**.

- [ ] La case de renonciation est **obligatoire** au moment de l'achat (étape 5 du prompt) et son texte est enregistré avec la date dans la commande.
- [ ] Les CGV expliquent clairement cette exception.
- [ ] **À vérifier avec un professionnel :** depuis le **19 juin 2026**, les sites qui vendent en ligne doivent proposer une **fonction pour se rétracter en ligne** (« un clic pour se rétracter »), d'après la fiche officielle sur les CGV. Fais confirmer si, et comment, cette obligation s'applique à un guide PDF livré immédiatement après renonciation. Si oui, tu peux demander à Base44 :

```
Ajoute une page /retractation accessible depuis le pied de page et depuis l'email de livraison : un formulaire « Je veux exercer mon droit de rétractation » avec l'email et le numéro de commande, qui crée une Alerte « demande_retractation » et envoie un accusé de réception au client. Ne rembourse rien automatiquement : je traiterai chaque demande à la main.
```

### 9.5 Les données personnelles (RGPD)

- [ ] La case « emails commerciaux » n'est **jamais** cochée par défaut, et la checklist s'obtient sans l'accepter.
- [ ] Chaque email commercial contient un lien de **désinscription**.
- [ ] Tu sais **supprimer** une personne qui le demande (Admin → Inscrits → Supprimer).
- [ ] Si ton site utilise des **cookies** autres que ceux nécessaires au fonctionnement (statistiques, publicité), il faut un bandeau de consentement. Vérifie avec le chat Base44 quels cookies l'app dépose.
- [ ] **À vérifier :** l'obligation d'**accessibilité** des sites de vente en ligne (en vigueur depuis le 28/06/2025 d'après le site officiel) et si ta petite entreprise en est dispensée.

### 9.6 Stripe et Base44

- [ ] Tu as **réclamé** (*claim*) ton compte Stripe de test dans les 60 jours, puis activé le compte réel avec **tes** informations (identité, SIRET, IBAN). Stripe te demandera ces informations directement : ne les donne qu'à Stripe.
- [ ] Tu connais les **frais Stripe** : 1,5 % + 0,25 € par paiement avec une carte européenne standard (stripe.com/fr/pricing, vérifié le 16/12/2026). Sur un ebook à 19 €, cela fait environ **0,54 €**.
- [ ] **À vérifier :** si Base44 prend une **commission** en plus sur les paiements (rien de clair dans la documentation au 16/12/2026).
- [ ] **À vérifier :** ton abonnement permet bien les **fonctions côté serveur** et le **déclencheur de paiement** (la documentation Base44 n'est pas cohérente sur ce point : Builder recommandé).
- [ ] Le **nom de domaine** est connecté et les emails partent bien depuis ce domaine.
- [ ] Tu as refait **un achat réel de 19 €** avec ta propre carte, vérifié la réception, puis remboursé (depuis Stripe) — ou gardé comme premier test réel.

### 9.7 Le jour J

- [ ] Passe Stripe en **mode réel** dans Base44 (Intégrations → Stripe).
- [ ] Refais le test n° 1 avec une vraie carte (achat réel).
- [ ] Vérifie Admin → Ventes : la commande est en mode **réel**.
- [ ] Garde ce guide : refais les tests 1, 2 et 4 après chaque grosse modification du site.

---

## Récap des coûts à prévoir (vérifiés le 16/12/2026)

| Poste | Montant | Remarque |
|---|---|---|
| Base44 Builder | 40 $/mois (facturé à l'année) | Recommandé (déclencheur « paiement réussi ») |
| Base44 Starter (plan B) | 16 $/mois (facturé à l'année) | Livraison via la page Merci + bouton de rattrapage |
| Nom de domaine | Inclus 1 an avec un abonnement payant | Puis prix du renouvellement à vérifier |
| Stripe | 1,5 % + 0,25 € par paiement (carte UE standard) | Pas d'abonnement |
| Emails | Crédits Base44 (environ 1 à 2 crédits par email) | À surveiller si beaucoup d'envois |

*Ce guide t'aide à tester ton site. Il ne remplace pas l'avis d'un expert-comptable ou d'un avocat pour les questions fiscales et juridiques.*
