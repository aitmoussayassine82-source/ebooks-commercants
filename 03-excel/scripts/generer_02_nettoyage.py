"""Fichier 2 du pack Snack : plan de nettoyage et désinfection.

Sources (voir 01-sources/sources-officielles.md) :
- H29 : plan de nettoyage-désinfection (quoi, quand, avec quel produit, comment, qui),
        produits aptes au contact alimentaire, matériel nettoyé avant et à la fin de
        chaque journée, lave-vaisselle nettoyé au moins une fois par jour,
        balayage à sec interdit pendant la production (GBPH restauration rapide 2024)
- H25 : garder les fiches du plan de nettoyage 3 ans minimum
"""
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from commun import *  # noqa

SORTIE = Path(__file__).resolve().parents[1] / "sortie" / "snack" / "02-plan-nettoyage.xlsx"
FREQUENCES = ["Après chaque utilisation", "Chaque jour", "Chaque semaine", "Chaque mois"]
NB_TACHES = 30
P1 = 7  # première ligne du plan
JOURS = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]
COLS_J = list("DEFGHIJ")

DD = "Détergent-désinfectant apte au contact alimentaire"
PLAN_TYPE = [
    ("Plans de travail", "Après chaque utilisation", DD, "Enlever les déchets, nettoyer, laisser agir le temps indiqué sur le produit, rincer si besoin, sécher (papier à usage unique)", "Équipier du poste"),
    ("Planches à découper et couteaux", "Après chaque utilisation", "Lave-vaisselle, ou plonge + " + DD.lower(), "Laver, désinfecter, rincer, laisser sécher à l'air", "Équipier du poste"),
    ("Petit matériel et ustensiles (pinces, louches, bacs)", "Chaque jour", "Lave-vaisselle", "Avant le service et à la fin de la journée", "Équipier"),
    ("Plancha, grill, four", "Chaque jour", "Dégraissant adapté (contact alimentaire)", "À froid ou tiède selon le fabricant, gratter, nettoyer, rincer", "Fermeture"),
    ("Friteuse (extérieur et alentours)", "Chaque jour", "Dégraissant adapté (contact alimentaire)", "Machine éteinte et froide. Suivre la notice du fabricant", "Fermeture"),
    ("Trancheuse, coupe-légumes", "Après chaque utilisation", DD, "Débrancher, démonter, nettoyer chaque pièce, désinfecter, rincer, sécher", "Équipier du poste"),
    ("Lave-mains, distributeurs savon et essuie-mains", "Chaque jour", DD, "Nettoyer, vérifier savon et papier", "Fermeture"),
    ("Lave-vaisselle", "Chaque jour", "Produit indiqué par le fabricant", "Vider, nettoyer filtres et bras, laisser ouvert pour sécher", "Fermeture"),
    ("Sols de la cuisine", "Chaque jour", "Détergent sols", "Lavage humide avec raclette. Pas de balayage à sec pendant la production", "Fermeture"),
    ("Poubelles et supports", "Chaque jour", DD, "Vider, nettoyer et désinfecter les supports et couvercles", "Fermeture"),
    ("Poignées (portes, frigos, tiroirs)", "Chaque jour", DD, "Nettoyer, désinfecter", "Fermeture"),
    ("Comptoir de vente et tables de la salle", "Après chaque utilisation", DD, "Nettoyer, désinfecter, essuyer", "Équipier salle"),
    ("Toilettes", "Chaque jour", "Produit sanitaire", "Nettoyer, désinfecter, vérifier papier et savon", "Fermeture"),
    ("Intérieur des frigos", "Chaque semaine", DD, "Sortir les produits (au froid), retirer les périmés, nettoyer, rincer, sécher, ranger", "Responsable"),
    ("Hotte et filtres", "Chaque semaine", "Dégraissant adapté", "Démonter les filtres, tremper, rincer, sécher (selon le fabricant)", "Responsable"),
    ("Murs et faïence de la cuisine", "Chaque semaine", "Détergent", "Nettoyer de haut en bas, rincer", "Fermeture"),
    ("Congélateur (dégivrage)", "Chaque mois", DD, "Mettre les produits au froid ailleurs, dégivrer, nettoyer, sécher, remettre en route", "Responsable"),
    ("Réserve sèche et étagères", "Chaque mois", "Détergent", "Vider les étagères, nettoyer, vérifier les dates", "Responsable"),
]


def mode(wb):
    mode_emploi(wb, "Plan de nettoyage et désinfection", 2, [
        ("À quoi sert ce fichier ?", [
            "À écrire ton plan de nettoyage (quoi, quand, avec quel produit, comment, qui) et à cocher chaque semaine "
            "ce qui a été fait. Le fichier calcule ton taux de réalisation et te montre ce qui a été oublié.",
        ]),
        ("Comment le remplir, en 3 étapes", [
            "1. Onglet « Mon plan » : relis les lignes déjà écrites (un exemple pour un snack). Modifie-les, supprime le "
            "texte de celles qui ne te concernent pas, ajoute les tiennes. Choisis la fréquence dans la liste.",
            "2. Onglet « À cocher » : écris la date du lundi, puis indique les jours où le snack est ouvert. "
            "Les tâches de ton plan s'affichent toutes seules.",
            "3. Chaque jour, la personne qui a fait la tâche met une marque (✓ ou ses initiales) dans la case du jour.",
            ("Les cases à remplir sont en jaune clair. Le reste se calcule tout seul. "
             "Regarde l'onglet « Exemple rempli » pour voir comment faire.", {"italique": True, "couleur": GRIS}),
            ("Pour garder l'historique : imprime l'onglet « À cocher » chaque semaine, ou fais-en une copie "
             "(clic droit sur l'onglet > Déplacer ou copier > Créer une copie).", {"italique": True, "couleur": GRIS}),
        ]),
        ("La règle officielle, en clair", [
            "• Ton plan de nettoyage dit : quoi, quand, avec quel produit, comment, et qui le fait.",
            "• Nettoyer, c'est enlever la saleté. Désinfecter, c'est réduire les microbes. "
            "Désinfecter une surface sale ne sert à rien : on nettoie d'abord.",
            "• Les produits doivent être autorisés au contact des aliments (les produits ménagers classiques ne le sont pas). "
            "Respecte la dose et le temps de contact indiqués par le fabricant.",
            "• Le matériel et les ustensiles se nettoient avant et à la fin de chaque journée. "
            "Le lave-vaisselle se nettoie au moins une fois par jour.",
            "• Pas d'éponge, de serpillière, de chiffon ni de spirale inox : préfère les lavettes, les raclettes et le papier à usage unique.",
            "• Range les produits à part, loin des aliments. Ne les mélange jamais. Garde leurs fiches de sécurité.",
            "• Pas de balayage à sec pendant la production.",
            ("• Garde tes fiches de nettoyage au moins 3 ans.", {"gras": True}),
            ("Les fréquences du plan type sont des propositions : adapte-les à ton activité et à la notice de tes machines.",
             {"italique": True, "couleur": GRIS}),
        ]),
    ], [
        ("Guide de bonnes pratiques d'hygiène, restauration rapide 2024 (PDF, p. 60-66 et 84)", "https://agriculture.gouv.fr/telecharger/144282"),
        ("Règles d'hygiène en restauration, fiche F32189 (entreprendre.service-public.gouv.fr)", "https://entreprendre.service-public.gouv.fr/vosdroits/F32189"),
    ])


def feuille_plan(wb, exemple=False):
    ws = wb.create_sheet("Exemple plan" if exemple else "Mon plan")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "B2", ("EXEMPLE · " if exemple else "") + "Mon plan de nettoyage et désinfection", 16, True)
    ecrire(ws, "B3", "Nom du commerce :", 11, True)
    case_a_remplir(ws["D3"], align="left")
    ecrire(ws, "B4", "Plan type pour un snack, à adapter : modifie, efface ou ajoute des lignes. "
           "Choisis la fréquence dans la liste.", 10, couleur=GRIS, italique=True)
    entete_tableau(ws, 6, [("A", "", 2), ("B", "Quoi (surface, matériel)", 32), ("C", "Quand", 22),
                           ("D", "Avec quel produit", 30), ("E", "Comment", 52), ("F", "Qui", 16)])
    ws["A6"].fill = fond(BLANC)
    dv = DataValidation(type="list", formula1='"' + ",".join(FREQUENCES) + '"', allow_blank=True,
                        error="Choisis une fréquence dans la liste.", showErrorMessage=True)
    ws.add_data_validation(dv)
    for i in range(NB_TACHES):
        r = P1 + i
        for col in "BCDEF":
            case_a_remplir(ws[f"{col}{r}"], align="left")
        dv.add(f"C{r}")
        if i < len(PLAN_TYPE):
            for col, v in zip("BCDEF", PLAN_TYPE[i]):
                ws[f"{col}{r}"].value = v
            ws.row_dimensions[r].height = 40
    if exemple:
        ws["D3"].value = "Chez Karim (exemple inventé)"
    mise_en_page(ws, lignes_titre="6:6")
    proteger(ws)
    return ws


def feuille_cocher(wb, exemple=False):
    src = "'Exemple plan'" if exemple else "'Mon plan'"
    ws = wb.create_sheet("Exemple rempli" if exemple else "À cocher (semaine)")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "A1", ("EXEMPLE · " if exemple else "") + "Nettoyage : à cocher chaque jour", 16, True)
    ecrire(ws, "A2", "Mets une marque (✓ ou tes initiales) quand la tâche est faite. Imprime ou copie cet onglet chaque semaine.",
           10, couleur=GRIS)
    ecrire(ws, "A3", "Semaine du lundi :", 11, True)
    case_a_remplir(ws["C3"], "dd/mm/yyyy")
    dv_d = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True,
                          error="Écris la date du lundi, par exemple 01/03/2027.", showErrorMessage=True)
    ws.add_data_validation(dv_d); dv_d.add("C3")
    ecrire(ws, "E3", '=IF(C3="","",IF(WEEKDAY(C3,2)<>1,"⚠ Ce n\'est pas un lundi",""))', 10, True, "C0392B")
    ecrire(ws, "H3", "Taux de réalisation :", 11, True, align="right")
    ecrire(ws, "K3", "=IF(OR($C$3=\"\",SUM(L8:L37)=0),\"\",SUM(O8:O37)/SUM(L8:L37))", 14, True, fmt="0%", align="center")
    ws.merge_cells("H3:J3")
    entete_tableau(ws, 5, [("A", "Quoi", 34), ("B", "Quand", 13), ("C", "Qui", 12)] +
                   [(c, j, 7) for c, j in zip(COLS_J, JOURS)] +
                   [("K", "Fait", 7), ("L", "Prévu", 7), ("M", "Taux", 8), ("N", "Contrôle", 14), ("O", "", 2)])
    ws.column_dimensions["O"].hidden = True
    for c, k in zip(COLS_J, range(7)):
        ecrire(ws, f"{c}6", f'=IF($C$3="","",$C$3+{k})', 9, align="center", bord=True, fmt="dd/mm")
    ecrire(ws, "A6", "Date", 9, True, align="right")
    ecrire(ws, "A7", "Snack ouvert ce jour-là ?", 10, True, align="right", fond_c=JAUNE)
    dv_o = DataValidation(type="list", formula1='"Oui,Non"', allow_blank=False)
    ws.add_data_validation(dv_o)
    for c in COLS_J:
        case_a_remplir(ws[f"{c}7"]); ws[f"{c}7"].value = "Oui"; dv_o.add(f"{c}7")
    ecrire(ws, "K7", '=COUNTIF(D7:J7,"Oui")', 10, True, align="center")
    ecrire(ws, "L7", "jours", 9, couleur=GRIS)
    dv_v = DataValidation(type="list", formula1='"✓"', allow_blank=True, showErrorMessage=False)
    ws.add_data_validation(dv_v)
    for i in range(NB_TACHES):
        r, p = 8 + i, P1 + i
        ecrire(ws, f"A{r}", f'=IF({src}!B{p}="","",{src}!B{p})', 10, bord=True, wrap=True)
        ecrire(ws, f"B{r}", f'=IF({src}!C{p}="","",{src}!C{p})', 8, bord=True, wrap=True, couleur=GRIS)
        ecrire(ws, f"C{r}", f'=IF({src}!F{p}="","",{src}!F{p})', 8, bord=True, wrap=True, couleur=GRIS)
        for c in COLS_J:
            case_a_remplir(ws[f"{c}{r}"]); dv_v.add(f"{c}{r}")
        ecrire(ws, f"K{r}", f'=IF(A{r}="","",COUNTA(D{r}:J{r}))', 10, align="center", bord=True)
        ecrire(ws, f"L{r}", f'=IF(A{r}="","",IF(OR(B{r}="Après chaque utilisation",B{r}="Chaque jour"),$K$7,'
                            f'IF(B{r}="Chaque semaine",1,0)))', 10, align="center", bord=True)
        ecrire(ws, f"M{r}", f'=IF(OR(A{r}="",$C$3="",L{r}=0),"",MIN(1,K{r}/L{r}))', 10, align="center", bord=True, fmt="0%")
        ecrire(ws, f"N{r}", f'=IF(OR(A{r}="",$C$3=""),"",IF(L{r}=0,IF(K{r}>0,"OK","Si prévu ce mois"),'
                            f'IF(K{r}>=L{r},"OK","⚠ Manque "&(L{r}-K{r})&" fois")))', 9, align="center", bord=True)
        ecrire(ws, f"O{r}", f'=IF(A{r}="",0,MIN(N(K{r}),N(L{r})))')
        ws.row_dimensions[r].height = 26
    r = 8 + NB_TACHES
    ecrire(ws, f"A{r}", "Visa du responsable (initiales)", 10, True, align="right", fond_c=JAUNE)
    for c in COLS_J:
        case_a_remplir(ws[f"{c}{r}"])
    regle_alerte(ws, "N8:N37", "N8")
    ws.conditional_formatting.add("D8:J37", FormulaRule(formula=['D$7="Non"'], fill=fond("EDEBE6")))
    ws.freeze_panes = "D8"
    mise_en_page(ws, lignes_titre="5:7")
    ws.page_setup.fitToHeight = 1
    if exemple:
        ws["C3"].value = date(2027, 3, 1)
        ws["J7"].value = "Non"
        coche = {0: "DEFGHI", 1: "DEFGHI", 2: "DEFGHI", 3: "DEFGHI", 4: "DEFGH", 5: "DEFGHI", 6: "DEFGHI",
                 7: "DEFGHI", 8: "DEFGHI", 9: "DEFGHI", 10: "DEFGI", 11: "DEFGHI", 12: "DEFGHI", 13: "F", 14: "",
                 15: "I", 16: "", 17: ""}
        for i, cols in coche.items():
            for c in cols:
                ws[f"{c}{8 + i}"].value = "✓"
        for c, v in zip("DEFGHI", ["KB", "KB", "SM", "KB", "SM", "KB"]):
            ws[f"{c}{8 + NB_TACHES}"].value = v
        ecrire(ws, "A2", "Exemple inventé (snack « Chez Karim »). Fermé le dimanche. Regarde la colonne « Contrôle » : "
               "la friteuse oubliée samedi, les poignées vendredi, la hotte pas faite cette semaine.", 10,
               couleur=GRIS, italique=True)
    proteger(ws)


def main():
    wb = Workbook()
    mode(wb)
    feuille_plan(wb)
    feuille_cocher(wb)
    feuille_plan(wb, exemple=True)
    feuille_cocher(wb, exemple=True)
    finir(wb, SORTIE, ["Mode d'emploi", "Mon plan", "À cocher (semaine)", "Exemple rempli", "Exemple plan"],
          {"Mode d'emploi": JAUNE, "Mon plan": JAUNE, "Exemple rempli": VERT, "Exemple plan": VERT})


if __name__ == "__main__":
    main()
