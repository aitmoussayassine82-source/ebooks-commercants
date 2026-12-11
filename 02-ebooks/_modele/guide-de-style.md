# Guide de style

> À respecter dans **tous** les contenus : ebooks, check-lists, emails, posts, page de vente.
> Lecteur type : **Karim**, gérant de snack, qui lit sur son téléphone entre deux services (voir `00-strategie/personas.md`).

## 1. Le ton

- **Tutoiement**, toujours. « Tu », « ton commerce », « ton salarié ».
- **Comme un ami qui s'y connaît** : chaleureux, direct, jamais condescendant.
- **Rassurant, pas alarmiste.** On parle des sanctions pour aider à les éviter, pas pour faire peur.
- **Concret d'abord** : un exemple de snack avant (ou juste après) chaque règle.
- **Honnête** : si un outil officiel gratuit existe, on le cite. Si on ne sait pas, on le dit.

## 2. Les phrases

| Règle | Exemple ❌ | Exemple ✅ |
|---|---|---|
| **20 mots maximum** par phrase (viser 12-15) | « Il convient de procéder à l'enregistrement régulier des températures des enceintes réfrigérées afin de pouvoir justifier du respect de la chaîne du froid. » | « Note les températures de tes frigos. C'est ta preuve que la chaîne du froid est respectée. » |
| **Une idée par phrase** | « Fais ta DPAE et ensuite inscris-le au registre puis organise la visite. » | « Fais la DPAE. Puis inscris ton salarié au registre. » |
| **Verbes d'action** à l'impératif | « Il est nécessaire de… » | « Fais… », « Note… », « Vérifie… » |
| **Voix active** | « Les fiches doivent être conservées. » | « Garde tes fiches. » |
| **Pas de double négation** | « Il n'est pas impossible que… » | « Il est possible que… » |

## 3. Les paragraphes et la mise en page

- **3 à 4 lignes maximum** par paragraphe (sur téléphone, ça fait déjà un écran).
- **Un titre tous les 2 à 4 paragraphes.**
- **Des listes** dès qu'il y a plus de 2 éléments.
- **Des tableaux** pour comparer (températures, types de contrats…). 4 colonnes maximum, sinon c'est illisible sur téléphone.
- **Le gras** sert aux mots-clés seulement : 1 ou 2 par paragraphe, pas plus.

## 4. Les mots

### Mots et formules interdits
| Interdit | Pourquoi | À la place |
|---|---|---|
| « garanti », « 100 % conforme », « zéro risque », « sans amende » | Personne ne peut le promettre (risque juridique) | « pour t'aider à être en règle » |
| « agréé », « certifié », « officiel » (pour notre produit) | Fait croire à un document de l'administration | « basé sur les sources officielles » |
| « PMS clé en main » | Un PMS dépend de chaque établissement | « les outils pour construire et tenir ton PMS » |
| « il convient de », « afin de », « nonobstant », « en vertu de » | Langage administratif | « il faut », « pour », « malgré », « selon » |
| « simplement », « il suffit de », « facile » (quand ça ne l'est pas) | Peut vexer si le lecteur bloque | Donner les étapes, tout simplement |
| « la plupart des contrôles », « souvent », « 80 % des… » sans source | Chiffre ou fréquence inventés | Ne rien affirmer, ou citer la source |

### Sigles et jargon
- **Toujours expliquer un sigle la 1re fois** dans chaque ebook : « la DPAE (déclaration préalable à l'embauche) ».
- Ensuite on peut utiliser le sigle seul.
- Le **glossaire** en fin d'ebook reprend tous les sigles.

### Chiffres, dates et unités
- Chiffres **en chiffres** : « 3 mois », « 14 heures », « 1 500 € ».
- Espace avant € et °C : « 4 °C », « 1 500 € ». Séparateur des milliers : une espace (« 1 500 »).
- Dates : « 1er décembre 2026 » dans le texte, « 01/12/2026 » dans les tableaux.
- **Tout chiffre réglementaire doit venir d'une ligne ✅ de `01-sources/sources-officielles.md`.** Sinon : `[À VÉRIFIER]` + une ligne dans `a-verifier.md`.

## 5. Distinguer l'obligation du conseil

C'est **très important** pour la fiabilité.

- **Obligation** (vient d'un texte) : « Tu **dois**… », suivie du renvoi à la source en bas de chapitre.
- **Conseil** (notre recommandation pratique) : « On te **conseille** de… », « **Bonne pratique** : … »
- Ne jamais transformer un conseil en obligation. Exemple : la loi n'impose pas une heure précise pour relever les températures. On écrit donc : « Choisis un moment fixe (par exemple à l'ouverture et à la fermeture) et tiens-le. »

## 5 ter. Accrocher : « Ce qui peut t'arriver »

Chaque chapitre commence par ce que le commerçant **risque** s'il ne fait pas la tâche. Le but : qu'il se sente concerné tout de suite.

- Une **scène courte** (4 à 6 lignes), concrète, dans son commerce. Elle est **inventée** et le texte le dit.
- Puis la liste **« Ce que tu risques, du plus léger au plus grave »**. Chaque risque vient d'une ligne ✅. Un montant non vérifié s'écrit `[À VÉRIFIER]`.
- Toujours finir par **« La bonne nouvelle »** : on fait réagir, on ne fait pas paniquer.
- Interdit : exagérer, inventer une amende, une durée ou un fait divers, ou écrire « tu vas fermer ». On écrit « tu risques », « peut ».
- Cette partie remplace l'encadré ⚠️ sanction quand elle dit déjà la même chose (pas de doublon).

## 5 bis. Donner du sens et montrer en image

- Chaque chapitre a une partie **« Pourquoi c'est important »** juste après la règle : 2 à 4 phrases qui expliquent **à quoi sert** la règle (le risque qu'elle évite). Un commerçant applique mieux une règle qu'il comprend.
- Au moins **un schéma par chapitre** quand le sujet s'y prête : échelle de températures, étapes, calendrier, avant/après.
- Les schémas sont en **SVG** (net à toutes les tailles), rangés dans `02-ebooks/<metier>/images/`, noms en minuscules avec tirets.
- Un schéma ne contient **que des chiffres ✅** déjà présents dans le texte, avec la source en petit en bas.
- Couleurs du schéma = couleurs de la charte (`style.css`). Pas de logo officiel, pas d'image prise sur Internet.
- Les mêmes schémas servent dans la **version PowerPoint** (convertis en PNG).

## 6. Les encadrés

| Encadré | Quand l'utiliser | Longueur |
|---|---|---|
| 🔍 **Ce que regarde le contrôleur** | Ce qu'un contrôleur demande ou vérifie (d'après une source) | 2 à 5 points |
| ⚠️ **Attention : sanction possible** | Une sanction **sourcée** (montant exact ou type de sanction) | 1 à 3 phrases |
| ✅ **En 5 minutes** | Une action immédiate que Karim peut faire maintenant | 1 à 3 étapes |
| 💼 **Gagne du temps avec Orion** | Seulement si Orion aide **vraiment** sur ce sujet (voir `00-strategie/lien-orion.md`) | 2 à 3 phrases + lien suivi |

- **Maximum 3 encadrés par chapitre**, sinon ils perdent leur effet.
- Les **emojis** ne servent qu'à repérer les encadrés. Pas d'emojis dans le texte courant.

## 7. Les sources

- En bas de chaque chapitre : un bloc **« Sources officielles »** avec le nom de la page, le lien et la date de la page.
- Format : `Nom de la page — site (page vérifiée le JJ/MM/AAAA)`.
- On ne cite **que** des sources de la liste du cahier des charges (service-public, code.travail, Légifrance, agriculture.gouv, INRS, etc.).

## 8. Les liens

- Liens Orion : **toujours** avec les paramètres de suivi (voir `00-strategie/lien-orion.md`).
- Dans le PDF, un **QR code** accompagnera les liens importants (Phase 8).
- Pas de liens raccourcis douteux (bit.ly…) : ils inspirent moins confiance.

## 9. Check-list avant de valider un chapitre

- [ ] Structure respectée (ce qui peut t'arriver → règle en 3 phrases → pourquoi c'est important → pour ton commerce → ce que tu dois faire → le fichier qui t'aide → erreurs fréquentes → sources).
- [ ] Phrases de 20 mots maximum, paragraphes de 4 lignes maximum.
- [ ] Chaque chiffre réglementaire = une ligne ✅ dans `sources-officielles.md`.
- [ ] Obligations et conseils clairement distingués.
- [ ] Sigles expliqués à la 1re apparition.
- [ ] 3 encadrés maximum ; encadré Orion seulement s'il est utile.
- [ ] Aucun mot interdit.
- [ ] Les `[À VÉRIFIER]` restants sont listés dans `a-verifier.md`.
