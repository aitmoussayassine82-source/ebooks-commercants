# Travailler sur Premier Pas avec Claude Code sur ton PC (PowerShell)

> 18/12/2026. Source pour l'installation : documentation officielle Claude Code (code.claude.com/docs/en/setup).
> Il faut un abonnement Claude **Pro, Max, Team ou Enterprise** (le plan gratuit n'inclut pas Claude Code).

## 1. Installer Claude Code

Ouvre **PowerShell** (pas besoin d'être administrateur) et colle :

```powershell
irm https://claude.ai/install.ps1 | iex
```

Ferme et rouvre PowerShell, puis vérifie :

```powershell
claude --version
```

Si « claude » est introuvable : lance `claude doctor`, ou regarde la page de dépannage de la doc officielle.

## 2. Installer les outils du projet

Le projet utilise Git, Python, Node.js, pandoc, WeasyPrint et LibreOffice. Avec winget (déjà présent sur Windows 10/11) :

```powershell
winget install Git.Git
winget install Python.Python.3.12
winget install OpenJS.NodeJS.LTS
winget install JohnMacFarlane.Pandoc
winget install TheDocumentFoundation.LibreOffice
```

Puis, dans un nouveau PowerShell :

```powershell
pip install openpyxl weasyprint pypdf pillow
```

[À VÉRIFIER] WeasyPrint a besoin de bibliothèques en plus sous Windows : suis la page « Installation » de la doc WeasyPrint si le PDF ne se fait pas. Les polices Fraunces et Instrument Sans sont à installer aussi (Google Fonts, gratuites).

**Le plus simple :** dans Claude Code, demande « vérifie que tous les outils du projet sont installés et installe ce qui manque ». Il te demandera la permission avant chaque commande.

## 3. Récupérer le projet

Le projet est aujourd'hui dans une session Claude Code en ligne, **pas encore sur ton PC**. Deux façons de le récupérer :

- **GitHub (conseillé)** : un dépôt **privé**. Tu as l'historique, et tu peux travailler en ligne ou sur ton PC.
  ```powershell
  cd $HOME\Documents
  git clone https://github.com/<ton-compte>/ebooks-commercants.git
  ```
- **Fichier zip** : je le dépose dans ton Drive, tu le décompresses dans `Documents`.

## 4. Lancer Claude Code dans le projet

```powershell
cd $HOME\Documents\ebooks-commercants
claude
```

Claude lit tout seul `CLAUDE.md` (la mémoire du projet) et connaît les règles : tutoiement, sources officielles, pas de chiffre inventé.

## 5. Tes « agents » Premier Pas

Ils sont dans le dossier `.claude/` du projet. Tu n'as rien à installer.

**Les commandes** (tape `/` puis le nom) :

| Commande | Ce qu'elle fait |
|---|---|
| `/nouveau-pack restaurant` | Démarre un pack : règles, plan, puis chapitres un par un |
| `/chapitre 02-ebooks/restaurant/ebook-1-hygiene 3` | Écrit un chapitre, le fait relire, te le montre |
| `/excel snack 05` | Crée ou corrige un fichier Excel, 0 erreur de formule |
| `/export snack` | Refait les PDF, PowerPoint, couvertures, check-lists |
| `/mise-a-jour "SMIC au 1er janvier 2027"` | Change une règle partout dans le projet |
| `/fin-de-phase` | Résumé fait / reste / à vérifier, TODO, commit |

**Les 3 assistants** (Claude les appelle tout seul, ou tu les nommes) :

- **verificateur-sources** : vérifie une règle sur les sites officiels et met à jour les sources.
- **redacteur** : écrit un chapitre au style Premier Pas.
- **relecteur** : relit et liste les problèmes, sans rien modifier.

Exemple : « Utilise le relecteur sur `04-gratuit/checklist-papiers.md` ».

## 6. Les bons réflexes

- Claude te demande la permission avant de modifier ou de lancer une commande : **lis avant d'accepter**.
- Rien n'est publié ni vendu sans **Brahim**. Les agents ne publient rien et n'envoient aucun email.
- Pas de mot de passe, carte bancaire ou clé secrète dans le projet.
