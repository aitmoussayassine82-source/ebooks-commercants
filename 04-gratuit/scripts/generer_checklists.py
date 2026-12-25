"""Génère les check-lists gratuites (Premier Pas) :
- 04-gratuit/checklist-controle-hygiene.md + .html
- 04-gratuit/checklist-papiers.md + .html
- 04-gratuit/checklist-salon-coiffure.md + .html
- 04-gratuit/checklist-soins-esthetique.md + .html
Le PDF se fait ensuite avec rendu_pdf.js (Playwright, A4).
Règles utilisées : voir 01-sources/sources-officielles.md (H, S, D, P1).
"""
from pathlib import Path
import html

ICI = Path(__file__).resolve().parent.parent
DATE = "18/12/2026"
VERSION = "v0.9"
ORION = "https://orionfrance.eu/offre?utm_source=gratuit&utm_medium=pdf&utm_campaign="

PACK = ("Le pack Snack de Premier Pas",
        "3 guides courts (contrôle d'hygiène, premier salarié, document unique) "
        "+ 8 fichiers Excel prêts à remplir (températures, nettoyage, traçabilité, allergènes, planning, congés, document unique, tableau de bord) "
        "+ l'affiche « Quand se laver les mains ? ». Chaque règle avec sa source officielle.")

# ---------------------------------------------------------------- HYGIÈNE
HYG = {
    "regles": "H1-H5, H9, H11, H14, H15, H19, H24-H31",
    "coin": "Semaine du ___/___/______<br>Fait par : ____________",
    "encadre": "<b>Ce qui n'est pas coché ?</b> Note-le sur un post-it et règle-le dans la semaine. "
               "Refais cette check-list <b>chaque semaine</b>, à jour fixe.",
    "titre": "Prêt pour le contrôle d'hygiène ?",
    "sous": "28 points à cocher <b>chaque semaine</b>, en 30 minutes. Le contrôle arrive <b>sans prévenir</b>.",
    "pages": [
        [
            ("1", "Les papiers (le classeur)", [
                "La <b>déclaration d'activité</b> faite à la DDPP avant l'ouverture.",
                "L'<b>attestation de formation hygiène</b> d'au moins une personne (ou la preuve de dispense).",
                "Ton <b>plan de maîtrise sanitaire</b> : bonnes pratiques, procédures, nom du responsable.",
                "Le classeur est <b>au snack</b>, et toute l'équipe sait <b>où il est</b>.",
            ]),
            ("2", "Le froid", [
                "Un <b>thermomètre</b> dans la chambre froide.",
                "Les <b>fiches de températures</b> remplies chaque jour, sans trou.",
                "Quand c'était trop chaud : l'<b>action</b> est notée sur la fiche.",
                "Chaque frigo est <b>à la bonne température</b> (celle du produit le plus fragile).",
                "Rien de <b>périmé</b>. Entamés et décongelés <b>étiquetés</b>. Rien <b>par terre</b>.",
            ]),
            ("3", "Les livraisons", [
                "La <b>liste des fournisseurs</b> à jour (nom, adresse, produits).",
                "Les <b>bons de livraison</b> rangés par date.",
                "Les <b>étiquettes</b> des produits (lot, date limite) gardées.",
                "L'<b>origine des viandes</b> affichée et à jour.",
            ]),
            ("4", "Le nettoyage", [
                "Le <b>plan de nettoyage</b> affiché, les fiches cochées et signées.",
                "Des produits <b>aptes au contact alimentaire</b>, avec leurs fiches techniques.",
                "Pas d'éponge, de serpillière ni de torchon. Produits rangés <b>à part</b>.",
                "Fiches d'<b>huile de friture</b> et d'<b>entretien des hottes</b>. <b>Bac à graisse</b> en place.",
                "Propre aussi <b>sous et derrière</b> les appareils.",
            ]),
        ],
        [
            ("5", "Les allergènes", [
                "Le <b>tableau des 14 allergènes</b> affiché ou en libre accès, <b>à jour</b>.",
                "Les allergènes remplis sur les <b>plateformes de commande en ligne</b>.",
            ]),
            ("6", "Les nuisibles", [
                "Le <b>contrat</b> et les <b>fiches de passage</b> du professionnel (ou ton plan écrit).",
                "<b>Aucune trace</b> : derrière les frigos, sous l'évier, dans la réserve.",
                "<b>Poubelles fermées</b>, portes fermées.",
            ]),
            ("7", "L'équipe et les gestes", [
                "<b>Tenues propres</b>, cheveux couverts ou attachés, pas de bijoux.",
                "<b>Lave-mains</b> à commande non manuelle, avec savon et papier.",
                "Personne de <b>malade</b> ne touche les aliments.",
                "Le <b>sale ne croise pas le propre</b> (marche en avant).",
                "Chaque équipier sait <b>où est le classeur</b> et explique ce qu'il fait.",
            ]),
        ],
    ],
    "jour": [
        "<b>Reste calme et poli.</b> Le contrôleur fait son travail.",
        "<b>Accompagne-le</b> et montre ton classeur.",
        "<b>Ne cache rien, n'invente rien.</b> Si un papier manque, dis-le.",
        "<b>Note</b> ce qu'il te signale, pour corriger vite.",
    ],
    "orion_txt": "Le jour où tu embauches, la paperasse change : contrat, paie, déclarations (DSN, Urssaf). "
                 "<b>Orion</b> t'aide à les faire. 7 jours d'essai gratuit.",
    "utm": "checklist-controle",
    "sources": "Règles d'hygiène dans un restaurant, entreprendre.service-public.gouv.fr (F32189) ; "
               "Guide de bonnes pratiques d'hygiène de la restauration rapide (2024), ministère de l'Agriculture ; "
               "Alim'confiance (F34201).",
    "limite": "Elle ne remplace pas la formation hygiène, le plan de maîtrise sanitaire ni l'avis d'un professionnel, "
              "et ne garantit pas le résultat d'un contrôle.",
}

# ---------------------------------------------------------------- PAPIERS
# (document, durée). Durée None = « au classeur » (à avoir, pas de durée officielle trouvée).
PAP = {
    "titre": "PAPIERS",
    "sous": "Ce que ton snack doit <b>avoir</b>, et combien de temps le <b>garder</b>. Coche ce que tu as.",
    "pages": [
        [
            ("1", "Hygiène", [
                ("Déclaration d'activité à la DDPP (faite avant l'ouverture)", None),
                ("Plan de maîtrise sanitaire, tableau des allergènes à jour", None),
                ("Attestation de formation hygiène", "3 ans minimum"),
                ("Fiches de températures, d'huile de friture, de nettoyage", "3 ans minimum"),
                ("Fiches de ce que tu as corrigé (actions correctives)", "3 ans"),
                ("Contrat et bons de passage du professionnel des nuisibles", "3 ans"),
                ("Étiquettes et papiers de traçabilité des produits périssables", "6 mois après la livraison"),
                ("Étiquettes et papiers de traçabilité des autres produits", "5 ans"),
            ]),
            ("2", "Salariés", [
                ("Accusé de réception de chaque DPAE", None),
                ("Document unique (DUERP) et ses anciennes versions", "40 ans"),
                ("Registre unique du personnel", "5 ans après le départ du salarié"),
                ("Doubles des fiches de paie", "5 ans"),
                ("Contrats de travail, salaires, primes, soldes de tout compte", "5 ans"),
                ("Déclarations d'accident du travail", "5 ans"),
                ("Courriers de l'inspection du travail", "5 ans"),
                ("Documents sur les cotisations sociales", "3 ans"),
                ("Relevés des horaires des salariés", "1 an"),
            ]),
        ],
        [
            ("3", "Comptabilité et impôts", [
                ("Livres comptables (livre journal, grand livre…)", "10 ans après la clôture de l'exercice"),
                ("Factures clients et fournisseurs, bons de commande et de livraison", "10 ans après la clôture de l'exercice"),
                ("Comptes annuels (bilan, compte de résultat…)", "10 ans après la clôture de l'exercice"),
                ("Documents des impôts : impôt sur le revenu ou sur les sociétés, TVA, CFE", "6 ans"),
            ]),
            ("4", "Banque, contrats, assurances", [
                ("Relevés bancaires, talons de chèque", "5 ans"),
                ("Contrats avec tes fournisseurs, courriers commerciaux", "5 ans"),
                ("Contrats d'assurance", "2 ans après la résiliation"),
                ("Statuts de la société (si tu as une société)", "5 ans après la radiation"),
            ]),
        ],
    ],
    "deux_regles": "<b>Un papier, deux règles ?</b> Garde-le le plus longtemps. Exemple : un bon de livraison, "
                   "c'est 3 ans pour l'hygiène (s'il porte la température), mais <b>10 ans</b> pour la compta. Donc 10 ans.",
    "micro": "<b>Tu es micro-entrepreneur ?</b> Certaines règles sont différentes : il existe une fiche officielle à part "
             "sur entreprendre.service-public.gouv.fr. Demande aussi à ton comptable.",
    "orion_txt": "Les factures, la paie et les déclarations, c'est le plus lourd à tenir. <b>Orion</b> t'aide à faire tes factures, "
                 "lit automatiquement tes factures fournisseurs, fait la paie et les déclarations (DSN, Urssaf). 7 jours d'essai gratuit.",
    "utm": "checklist-papiers",
    "sources": "Durée de conservation des documents d'une entreprise, entreprendre.service-public.gouv.fr (F10029) ; "
               "Guide de bonnes pratiques d'hygiène de la restauration rapide (2024), p. 84 et 237 ; "
               "Document unique (F35360) ; Fiche de paie (F559).",
    "limite": "Elle ne remplace pas un expert-comptable, un avocat ou l'administration. Les durées sont celles des pages "
              "officielles citées : si ta situation est particulière, vérifie avec ton comptable.",
}

# ---------------------------------------------------------------- COIFFEUR (ebook 1, chapitre 8)
SAL = {
    "metier": "Coiffeur", "campagne": "coiffeur", "date": "25/12/2026", "regles": "C1-C8, C19-C25, D10, D17, D18",
    "titre": "Ton salon est-il en règle ?",
    "sous": "Le tour complet, <b>une fois par an</b>. Range la feuille dans le classeur du salon.",
    "coin": "Fait le ___/___/______<br>Par : ____________",
    "pages": [
        [
            ("1", "Ma qualification", [
                "J'ai un <b>CAP</b>, un <b>BP</b>, un diplôme supérieur en coiffure, ou une <b>attestation</b> de la chambre de métiers (CMA).",
                "Une <b>copie</b> est rangée au salon.",
                "Je ne suis pas <b>interdite de gérer</b> une entreprise.",
            ]),
            ("2", "Mes prix", [
                "Affiche en <b>vitrine</b>, lisible depuis la rue.",
                "Affiche près de la <b>caisse</b>, à hauteur des yeux.",
                "<b>Carte des prestations</b> à disposition.",
                "Au moins <b>10 prix</b> (<b>20</b> si le salon est mixte), <b>TTC</b>, forfaits détaillés.",
            ]),
            ("3", "Mes notes", [
                "Une note pour toute prestation de <b>plus de 25 € TTC</b>, ou si on me la demande.",
                "<b>2 exemplaires</b>, avec toutes les mentions.",
                "La phrase d'information est affichée à la caisse.",
                "Mes copies sont gardées <b>2 ans</b>.",
            ]),
            ("4", "La musique", [
                "Déclaration <b>Sacem</b> faite (ou pas de musique du tout).",
                "Factures Sacem et Spré payées.",
            ]),
        ],
        [
            ("5", "Mon local", [
                "<b>Extincteur</b> visible ou signalé, un par niveau, vérifié.",
                "<b>Alarme</b> qui fonctionne, <b>consignes</b> affichées, équipe formée.",
                "<b>Registre de sécurité</b> ouvert.",
                "<b>Registre public d'accessibilité</b> à l'accueil.",
                "<b>Attestation d'accessibilité</b> faite.",
            ]),
            ("6", "Hygiène, produits, assurances", [
                "<b>Fiches de données de sécurité</b> des produits disponibles.",
                "<b>Gants</b> adaptés fournis (obligatoire si tu as des salariés).",
                "Coin aéré pour préparer les couleurs.",
                "<b>Conseil</b> : routine de nettoyage affichée.",
                "<b>Conseil</b> : responsabilité civile pro et multirisque, attestation rangée.",
            ]),
        ],
    ],
    "encadre": "<b>Ce qui n'est pas coché ?</b> Entoure-le : c'est ta liste de tâches du mois.",
    "pack": ("Le pack Coiffeur de Premier Pas",
             "3 guides courts : ton salon en règle, ta première apprentie, document unique et santé. "
             "Chaque règle avec sa source officielle."),
    "orion_txt": "Le jour où tu embauches, la paperasse change : contrat, paie, déclarations (DSN, Urssaf). "
                 "<b>Orion</b> t'aide à les faire. 7 jours d'essai gratuit.",
    "utm": "checklist-salon",
    "sources": "Coiffeur en salon, entreprendre.service-public.gouv.fr (F39127) ; Code du travail (R4227-29, R4321-4, R4412-38).",
    "limite": "Elle ne remplace pas l'avis d'un professionnel et ne garantit pas le résultat d'un contrôle.",
}

# ---------------------------------------------------------------- ESTHÉTIQUE (ebook 1, chapitre 1)
SOI = {
    "metier": "Esthétique", "campagne": "esthetique", "date": "25/12/2026", "regles": "ES1-ES9",
    "titre": "Tes soins : permis ou interdits ?",
    "sous": "Coche les soins de <b>ta carte</b>, puis regarde ce que dit la règle.",
    "pages": [
        [
            ("1", "Permis avec ton CAP esthétique", [
                "Nettoyage de peau, épilation à la <b>cire</b>, <b>manucure</b>",
                "Modelage, palper-rouler, madérothérapie",
                "Faux ongles, faux cils, teinture des sourcils <b>(permis même sans CAP)</b>",
            ]),
            ("2", "Permis avec une formation en plus", [
                "Épilation à la <b>lumière pulsée</b> : 2 jours et demi de formation, plus une journée de premiers secours",
                "Épilation au <b>laser</b> : 4 jours, plus une journée de premiers secours",
                "<b>Maquillage permanent</b> : déclaration à l'agence régionale de santé et formation d'hygiène",
            ]),
            ("3", "Interdit, même avec ton CAP", [
                "<b>Injections</b> (botox, acide hyaluronique) : médecin seulement",
                "<b>Microneedling</b> pour la peau",
                "Épilation par <b>électrolyse</b>, <b>détatouage</b> : médecin",
                "<b>Lipocavitation</b> par ultrasons : médecin ou kiné",
            ]),
        ],
    ],
    "encadre": "<b>Une case cochée dans la partie 3 ?</b> Retire ce soin de ta carte et de tes réseaux. "
               "<b>Lumière pulsée ou laser ?</b> Tu dois être formée avant le <b>1er septembre 2027</b>.",
    "pack": ("Premier Pas prépare le pack Esthétique",
             "Des guides courts pour les esthéticiennes à leur compte. Chaque règle avec sa source officielle."),
    "orion_txt": "Tu lances ton activité ? <b>Orion</b> t'aide pour les factures et les déclarations. 7 jours d'essai gratuit.",
    "utm": "checklist-soins",
    "sources": "Encadrement des soins esthétiques, DGCCRF (20/11/2026) ; Code de l'artisanat (L121-1, R121-1) ; décret n° 2024-470.",
    "limite": "Elle ne remplace pas l'avis d'un professionnel. « CAP » : ou un diplôme équivalent, ou 3 ans d'expérience réelle.",
}

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Instrument Sans", Arial, sans-serif; color: #17171a; background: #fff; }
.page { width: 210mm; height: 297mm; padding: 13mm 14mm 9mm; display: flex; flex-direction: column; page-break-after: always; overflow: hidden; }
.page:last-child { page-break-after: auto; }
header { display: flex; align-items: center; gap: 6mm; margin-bottom: 5mm; }
.rond { width: 24mm; height: 24mm; flex: none; }
.gratuit { display: inline-block; background: #17171a; color: #fff; font-size: 8pt; font-weight: 700; letter-spacing: .8pt;
           text-transform: uppercase; padding: 1mm 2.5mm; border-radius: 3mm; margin-bottom: 2mm; }
h1 { font-family: "Fraunces", Georgia, serif; font-weight: 700; font-size: 28pt; line-height: 1.02; letter-spacing: -.4pt; }
.sous { font-size: 12pt; color: #5d5f66; margin-top: 2mm; line-height: 1.3; }
.sous b { color: #17171a; }
.semaine { margin-left: auto; align-self: flex-start; font-size: 9.5pt; color: #5d5f66; border: .4mm solid #17171a; border-radius: 3mm; padding: 2.5mm 3.5mm; line-height: 1.7; white-space: nowrap; }
.suite { display: flex; justify-content: space-between; align-items: baseline; font-size: 10pt; color: #5d5f66; margin-bottom: 5mm; }
.suite b { font-family: "Fraunces", Georgia, serif; font-size: 15pt; color: #17171a; }
.bloc { margin-bottom: 3.6mm; break-inside: avoid; }
h2 { font-family: "Fraunces", Georgia, serif; font-weight: 600; font-size: 15pt; display: flex; align-items: center; gap: 2.5mm; margin-bottom: 2mm; }
h2 .n { width: 7.5mm; height: 7.5mm; border-radius: 50%; background: #ffd447; font-family: "Instrument Sans", Arial, sans-serif;
        font-size: 10.5pt; font-weight: 700; display: flex; align-items: center; justify-content: center; }
ul { list-style: none; background: #f4f2ec; border-radius: 3.5mm; padding: 2mm 4mm; }
li { display: flex; gap: 3mm; align-items: flex-start; font-size: 10.8pt; line-height: 1.3; padding: 1.1mm 0; border-bottom: .25mm solid #e2ded3; }
li:last-child { border-bottom: 0; }
.case { flex: none; width: 4.4mm; height: 4.4mm; border: .45mm solid #17171a; border-radius: 1mm; margin-top: .4mm; background: #fff; }
.doc { flex: 1; }
.duree { flex: none; width: 46mm; text-align: right; font-weight: 700; }
.duree.classeur { font-weight: 400; color: #5d5f66; font-style: italic; }
.entete { display: flex; font-size: 8.5pt; color: #5d5f66; text-transform: uppercase; letter-spacing: .6pt; padding: 0 4mm 1mm 11.4mm; }
.entete span:first-child { flex: 1; }
.encadre { border-radius: 3.5mm; padding: 3.5mm 4.5mm; font-size: 10.5pt; line-height: 1.35; margin-bottom: 4mm; }
.encadre.jaune { background: #fff4c9; }
.encadre.vert { background: #dcf2e3; }
.encadre.trait { border: .5mm solid #17171a; }
.encadre h3 { font-family: "Fraunces", Georgia, serif; font-size: 13pt; margin-bottom: 1.5mm; }
.jour { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5mm 5mm; }
.fin + footer { margin-top: 0; }
.fin { display: grid; grid-template-columns: 1.25fr 1fr; gap: 4mm; margin-top: auto; margin-bottom: 4mm; }
.fin .pack { background: #17171a; color: #fff; border-radius: 3.5mm; padding: 4mm 5mm; font-size: 10pt; line-height: 1.38; }
.fin .pack h3 { font-family: "Fraunces", Georgia, serif; font-size: 14pt; color: #ffd447; margin-bottom: 1.5mm; }
.fin .orion { background: #ffe5db; border-radius: 3.5mm; padding: 4mm 5mm; font-size: 10pt; line-height: 1.38; }
.fin .orion h3 { font-family: "Fraunces", Georgia, serif; font-size: 13pt; margin-bottom: 1.5mm; }
.fin .orion a { color: #17171a; font-weight: 700; }
footer { margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end; gap: 8mm; font-size: 7.6pt; color: #5d5f66; line-height: 1.38; border-top: .3mm solid #e2ded3; padding-top: 2.5mm; }
.marque { font-family: "Fraunces", Georgia, serif; font-weight: 600; font-size: 12pt; color: #17171a; display: flex; align-items: center; gap: 2mm; white-space: nowrap; }
.pastille { width: 4.5mm; height: 4.5mm; border-radius: 50%; background: #ffd447; display: inline-block; }
.pied { margin-top: auto; display: flex; justify-content: space-between; font-size: 8pt; color: #5d5f66; }
"""

SVG_HYG = """<svg class="rond" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48" fill="#ffd447"/>
<rect x="30" y="22" width="40" height="56" rx="4" fill="#fff" stroke="#17171a" stroke-width="4"/>
<rect x="40" y="16" width="20" height="10" rx="3" fill="#17171a"/>
<path d="M38 42l4 4 8-8M38 58l4 4 8-8" fill="none" stroke="#2f8f5b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M54 44h8M54 60h8" stroke="#17171a" stroke-width="4" stroke-linecap="round"/></svg>"""
SVG_PAP = """<svg class="rond" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48" fill="#ffd447"/>
<path d="M22 34h22l5 6h29v34a4 4 0 0 1-4 4H26a4 4 0 0 1-4-4z" fill="#fff" stroke="#17171a" stroke-width="4" stroke-linejoin="round"/>
<path d="M32 30V22h30l8 8v10" fill="none" stroke="#17171a" stroke-width="4" stroke-linejoin="round"/>
<path d="M36 58h28M36 67h18" stroke="#17171a" stroke-width="4" stroke-linecap="round"/></svg>"""


def texte(s):  # HTML -> markdown
    return s.replace("<b>", "**").replace("</b>", "**")


def lien(d):
    return f"{ORION}{d.get('campagne', 'snack')}&utm_content={d['utm']}"


def pied(d, num, total):
    return f"""<footer><div>Check-list d'information générale, <b>à jour au {d.get('date', DATE)}</b> · {VERSION} · page {num}/{total}. {d['limite']}<br>
Sources : {d['sources']} Document indépendant de l'administration.</div>
<div class="marque"><span class="pastille"></span>Premier Pas</div></footer>"""


def fin(d):
    url, pack = lien(d), d.get("pack", PACK)
    return f"""<div class="fin"><div class="pack"><h3>{pack[0]}</h3>{pack[1]}</div>
<div class="orion"><h3>Et pour la paperasse ?</h3>{d['orion_txt']}<br><a href="{url}">orionfrance.eu/offre</a></div></div>"""


def html_hyg(d):
    pages = []
    total = len(d["pages"])
    for i, blocs in enumerate(d["pages"], 1):
        h = ['<div class="page">']
        if i == 1:
            h.append(f'<header>{SVG_HYG}<div><span class="gratuit">Check-list gratuite · {d.get("metier", "Snack")}</span><h1>{d["titre"]}</h1>'
                     f'<p class="sous">{d["sous"]}</p></div>' + (f'<div class="semaine">{d["coin"]}</div>' if d.get("coin") else "") + '</header>')
        else:
            h.append(f'<div class="suite"><b>{d["titre"]}</b><span>suite</span></div>')
        for n, t, items in blocs:
            lis = "".join(f'<li><span class="case"></span><span class="doc">{x}</span></li>' for x in items)
            h.append(f'<div class="bloc"><h2><span class="n">{n}</span>{t}</h2><ul>{lis}</ul></div>')
        if i == total:
            if d.get("jour"):
                jour = "".join(f"<div>• {x}</div>" for x in d["jour"])
                h.append(f'<div class="encadre jaune"><h3>Le jour du contrôle</h3><div class="jour">{jour}</div></div>')
            h.append(f'<div class="encadre trait">{d["encadre"]}</div>')
            h.append(fin(d))
        h.append(pied(d, i, total))
        h.append("</div>")
        pages.append("\n".join(h))
    return pages


def html_pap(d):
    pages = []
    total = len(d["pages"])
    for i, blocs in enumerate(d["pages"], 1):
        h = ['<div class="page">']
        if i == 1:
            h.append(f'<header>{SVG_PAP}<div><span class="gratuit">Check-list gratuite · Snack</span><h1>{d["titre"]}</h1>'
                     f'<p class="sous">{d["sous"]}</p></div></header>')
        else:
            h.append(f'<div class="suite"><b>{d["titre"]}</b><span>suite</span></div>')
        for n, t, items in blocs:
            lis = "".join(
                f'<li><span class="case"></span><span class="doc">{doc}</span>'
                + (f'<span class="duree">{du}</span>' if du else '<span class="duree classeur">au classeur</span>')
                + "</li>" for doc, du in items)
            h.append(f'<div class="bloc"><h2><span class="n">{n}</span>{t}</h2>'
                     f'<div class="entete"><span>Document</span><span>À garder</span></div><ul>{lis}</ul></div>')
        if i == 1:
            h.append(f'<div class="encadre vert">{d["deux_regles"]}</div>')
        if i == total:
            h.append(f'<div class="encadre jaune">{d["micro"]}</div>')
            h.append('<div class="encadre trait"><b>Le bon réflexe :</b> un classeur par sujet (hygiène, salariés, compta), '
                     'rangé par année. Chaque année, jette seulement ce qui a <b>dépassé sa durée</b>. '
                     '« Au classeur » = à avoir et à tenir à jour.</div>')
            h.append(fin(d))
        h.append(pied(d, i, total))
        h.append("</div>")
        pages.append("\n".join(h))
    return pages


def espaces(t):
    # espace insécable avant ? : ; ! (typographie française), hors balises
    import re
    return re.sub(r" ([?:;!])(?=[^<>]*(<|$))", r"&nbsp;\1", t)


def page_html(titre, pages):
    return f"""<!DOCTYPE html>
<!-- Généré par 04-gratuit/scripts/generer_checklists.py : ne pas modifier à la main. -->
<html lang="fr"><head><meta charset="utf-8"><title>{html.escape(titre)} — Premier Pas</title>
<style>{CSS}</style></head><body>
{espaces(chr(10).join(pages))}
</body></html>"""


def md_fin(d):
    pack = d.get("pack", PACK)
    return (f"\n## {pack[0]}\n\n{pack[1]}\n\n## Et pour la paperasse ?\n\n{texte(d['orion_txt'])}\n"
            f"Lien : {lien(d)}\n\n---\n\nCheck-list d'information générale, à jour au {d.get('date', DATE)} ({VERSION}). "
            f"{d['limite']}\n\nSources : {d['sources']} Document indépendant de l'administration. © Premier Pas.\n")


def md_hyg(d):
    out = [f"<!-- Généré par scripts/generer_checklists.py. Règles : {d['regles']} "
           f"(01-sources/sources-officielles.md). {VERSION} — {d.get('date', DATE)}. -->\n",
           f"# {d['titre']}\n", texte(d["sous"].replace("<b>", "").replace("</b>", "")) + "\n"]
    if d.get("coin"):
        out.append(d["coin"].replace("<br>", " · ") + "\n")
    for blocs in d["pages"]:
        for n, t, items in blocs:
            out.append(f"## {n}. {t}\n")
            out += [f"- [ ] {texte(x)}" for x in items]
            out.append("")
    if d.get("jour"):
        out.append("## Le jour du contrôle\n")
        out += [f"- {texte(x)}" for x in d["jour"]]
        out.append("")
    out.append(texte(d["encadre"]))
    return "\n".join(out) + md_fin(d)


def md_pap(d):
    out = [f"<!-- Généré par scripts/generer_checklists.py. Règles : P1 (F10029), H25, H28, D3, S31, H9, S2 "
           f"(01-sources/sources-officielles.md). {VERSION} — {DATE}. -->\n",
           f"# {d['titre']}\n", texte(d["sous"]) + "\n"]
    for blocs in d["pages"]:
        for n, t, items in blocs:
            out.append(f"## {n}. {t}\n\n| ☐ | Document | À garder |\n|---|----------------------------|--------------|")
            out += [f"| ☐ | {doc} | {du or 'au classeur'} |" for doc, du in items]
            out.append("")
    out += [texte(d["deux_regles"]) + "\n", texte(d["micro"]) + "\n",
            "**Le bon réflexe :** un classeur par sujet (hygiène, salariés, compta), rangé par année. "
            "Chaque année, jette seulement ce qui a **dépassé sa durée**. « Au classeur » = à avoir et à tenir à jour.\n"]
    return "\n".join(out) + md_fin(d)


if __name__ == "__main__":
    for nom, d, fh, fm in [("checklist-controle-hygiene", HYG, html_hyg, md_hyg),
                           ("checklist-papiers", PAP, html_pap, md_pap),
                           ("checklist-salon-coiffure", SAL, html_hyg, md_hyg),
                           ("checklist-soins-esthetique", SOI, html_hyg, md_hyg)]:
        (ICI / f"{nom}.html").write_text(page_html(d["titre"], fh(d)), encoding="utf-8")
        (ICI / f"{nom}.md").write_text(fm(d), encoding="utf-8")
        print("ok", nom)
