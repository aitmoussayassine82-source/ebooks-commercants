"""Fichier 7 du pack Snack : document unique (DUERP) prérempli pour un snack.

Sources (voir 01-sources/sources-officielles.md) :
- D1 : DUERP obligatoire dès le 1er salarié, risques par unité de travail + actions, pas de modèle imposé
- D2 : mise à jour au moins 1 fois par an à partir de 11 salariés ; pour tous à chaque aménagement
       important et à chaque nouvelle information sur un risque
- D3 : conservation 40 ans (versions précédentes comprises), avis affiché pour le consulter
- D7, D20, D21 : risques et solutions en restauration rapide (INRS)
- D8 : outil officiel OiRA « Restauration rapide »
- D12 : méthode libre (la grille gravité × fréquence est une proposition du guide, ebook 3 ch. 3)
- D13 : principes généraux de prévention (protection collective avant individuelle)
Les lignes préremplies reprennent le tableau du chapitre 8 de l'ebook 3. Les notes G et F
sont laissées vides dans « Mon DUERP » : c'est à l'employeur de les donner.
"""
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from commun import *  # noqa

SORTIE = Path(__file__).resolve().parents[1] / "sortie" / "snack" / "07-duerp-snack.xlsx"
NB = 40
L1 = 12
STATUTS = ["À faire", "En cours", "Fait"]
UNITES = ["Cuisine / cuisson", "Préparation", "Comptoir / caisse / service", "Plonge et nettoyage",
          "Réception et réserve", "Livraison", "Tout le snack"]
OIRA = "https://www.inrs.fr/media.html?refINRS=outil80"

# (unité, danger, risque, G, F, mesures existantes (exemple), action, responsable, échéance, statut)
LIGNES = [
    ("Cuisine / cuisson", "Huile chaude de la friteuse", "Brûlure en vidant ou en filtrant l'huile", 3, 3,
     "Gants anti-brûlures fournis", "Tablier ; friteuse à vidange automatique au prochain achat", "Karim", date(2027, 1, 31), "En cours"),
    ("Cuisine / cuisson", "Feu d'huile", "Incendie de la friteuse", 4, 1,
     "Extincteur adapté vérifié", "Couverture anti-feu près de la friteuse ; ne jamais la laisser seule allumée", "Karim", date(2027, 1, 15), "Fait"),
    ("Cuisine / cuisson", "Plancha, four, plaques chaudes", "Brûlure par contact pendant le rush", 2, 4,
     "Poignées isolantes", "Zone de cuisson dégagée, on ne passe pas derrière le cuisinier", "Karim", date(2027, 2, 15), "À faire"),
    ("Préparation", "Couteaux, trancheuse", "Coupure à la découpe", 2, 4,
     "Couteaux aiguisés chaque semaine", "Gant anti-coupure pour la trancheuse ; montrer le bon geste à chaque nouveau", "Karim", date(2027, 1, 31), "En cours"),
    ("Plonge et nettoyage", "Sol mouillé ou gras", "Chute en glissant", 3, 3,
     "Raclette à disposition", "Nettoyer après le rush ; chaussures antidérapantes ; sol antidérapant aux travaux", "Karim", date(2027, 2, 28), "À faire"),
    ("Plonge et nettoyage", "Produits de nettoyage", "Irritation de la peau ou des yeux", 2, 4,
     "Fiches de sécurité rangées", "Gants et dosage affiché ; ne jamais mélanger", "Sofia", date(2027, 1, 31), "Fait"),
    ("Réception et réserve", "Cartons, sacs, fûts lourds", "Mal de dos en portant", 3, 3,
     "", "Diable pour les livraisons ; le lourd rangé à hauteur de taille", "Karim", date(2027, 3, 31), "À faire"),
    ("Réception et réserve", "Gestes répétés en hauteur", "Douleurs aux épaules (rangement en haut)", 2, 3,
     "", "Escabeau stable ; rien de lourd au-dessus des épaules", "Karim", date(2027, 3, 31), "À faire"),
    ("Comptoir / caisse / service", "Station debout prolongée", "Fatigue, douleurs aux jambes et au dos", 2, 4,
     "", "Siège ou appui près du poste ; tapis anti-fatigue ; alterner les postes", "Karim", date(2027, 2, 28), "À faire"),
    ("Comptoir / caisse / service", "Fermeture tardive, caisse", "Agression à la fermeture", 4, 1,
     "", "Jamais seul à la fermeture ; consignes en cas d'agression", "Karim", date(2027, 1, 31), "En cours"),
    ("Livraison", "Circulation (si tu livres)", "Accident de la route", 4, 2,
     "", "Pas de téléphone en roulant ; casque et gants ; temps de livraison réalistes", "Karim", None, ""),
    ("Tout le snack", "Électricité (prises près de l'eau)", "Électrisation", 4, 1,
     "", "Faire vérifier par un électricien ; ne pas bricoler", "Karim", None, ""),
    ("Tout le snack", "Rush, horaires", "Stress, fatigue", 2, 4,
     "Planning affiché à l'avance", "Mise en place avant le service ; pauses respectées", "Karim", date(2027, 2, 28), "En cours"),
]


def mode(wb):
    mode_emploi(wb, "Document unique (DUERP) du snack", 7, [
        ("À quoi sert ce fichier ?", [
            "À faire ton document unique d'évaluation des risques : les risques de ton snack, zone par zone, "
            "et ce que tu fais pour les réduire. Les risques les plus courants d'un snack sont déjà écrits.",
        ]),
        ("Comment le remplir", [
            "1. Onglet « Mon DUERP » : remplis l'en-tête (nom, adresse, date, version, nombre de salariés, qui l'a fait).",
            "2. Fais le tour de ton snack pendant le service et demande à ton salarié. Garde, modifie ou efface chaque ligne. "
            "Ajoute les risques propres à ton snack (escalier de cave, scooter de livraison…).",
            "3. Pour chaque risque, choisis la gravité et la fréquence (1 à 4) : le score et la couleur se calculent tout seuls.",
            "4. Écris ce qui existe déjà, l'action à faire, qui s'en occupe, pour quand, et le statut.",
            "5. Onglet « Priorités » : tes risques triés du plus important au moins important.",
            "6. Onglet « Mises à jour » : note chaque nouvelle version. Imprime, date et range chaque version.",
            ("Les notes de l'onglet « Exemple rempli » sont des exemples inventés (snack « Chez Karim ») : "
             "donne les tiennes.", {"italique": True, "couleur": GRIS}),
        ]),
        ("La grille proposée (onglet « Grille »)", [
            "Gravité : 1 petite gêne · 2 blessure légère · 3 arrêt de travail · 4 blessure grave ou séquelles.",
            "Fréquence : 1 moins d'une fois par mois · 2 chaque mois · 3 chaque semaine · 4 chaque jour.",
            "Score = gravité × fréquence. 9 à 16 rouge (tout de suite) · 4 à 8 orange (dans les prochains mois) · "
            "1 à 3 vert (à surveiller).",
            ("La loi n'impose aucune méthode : cette grille est une proposition de ce guide. Un risque grave mais rare "
             "(feu, agression) garde des mesures même avec un score moyen.", {"italique": True, "couleur": GRIS}),
        ]),
        ("La règle officielle, en clair", [
            "• Le document unique est obligatoire dès ton premier salarié. Pas de modèle imposé : un tableau suffit.",
            "• Il liste les risques par unité de travail (une zone ou une situation) et les actions de prévention.",
            "• Mise à jour : au moins une fois par an à partir de 11 salariés. Pour tous, même avec 1 salarié : à chaque "
            "changement important (nouvelle machine, travaux, nouvelle organisation) et à chaque nouvelle information sur un risque.",
            "• Garde chaque version pendant 40 ans. Affiche où et comment le consulter.",
            "• Ordre des actions : supprimer le danger, le réduire à la source, protéger tout le monde, "
            "puis protéger la personne (EPI), et former.",
        ]),
        ("L'outil officiel gratuit", [
            "L'INRS et l'Assurance Maladie proposent OiRA « Restauration rapide », un outil en ligne gratuit pour faire "
            "ton document unique et ton plan d'actions. Tu peux l'utiliser à la place de ce fichier, ou pour le compléter.",
        ]),
    ], [
        ("Outil OiRA restauration rapide (INRS)", OIRA),
        ("Document unique d'évaluation des risques, fiche F35360 (entreprendre.service-public.gouv.fr)", "https://entreprendre.service-public.gouv.fr/vosdroits/F35360"),
        ("Document unique : ce qu'il faut retenir (INRS)", "https://www.inrs.fr/demarche/document-unique/ce-qu-il-faut-retenir.html"),
        ("Restauration rapide : risques et solutions (INRS)", "https://www.inrs.fr/metiers/commerce-service/restauration-rapide/restauration-rapide-agir.html"),
        ("Mise à jour du document unique, article R4121-2", "https://code.travail.gouv.fr/code-du-travail/r4121-2"),
    ])


def feuille_grille(wb):
    ws = wb.create_sheet("Grille")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "B2", "Grille de cotation proposée", 16, True)
    ecrire(ws, "B3", "Proposition du guide Premier Pas. La loi te laisse libre de ta méthode.", 10, couleur=GRIS)
    entete_tableau(ws, 5, [("A", "", 3), ("B", "Note", 8), ("C", "Gravité : si ça arrive…", 40),
                           ("D", "Fréquence : on y est exposé…", 40)])
    ws["A5"].fill = fond(BLANC)
    for i, (g, f) in enumerate([("Petite gêne, pas de soins", "Rarement (moins d'une fois par mois)"),
                                ("Blessure légère, soins sur place", "Chaque mois"),
                                ("Blessure avec arrêt de travail", "Chaque semaine"),
                                ("Blessure grave ou séquelles", "Chaque jour")]):
        ecrire(ws, f"B{6 + i}", i + 1, 12, True, align="center", bord=True)
        ecrire(ws, f"C{6 + i}", g, bord=True); ecrire(ws, f"D{6 + i}", f, bord=True)
    ecrire(ws, "B11", "Score = gravité × fréquence", 12, True)
    ecrire(ws, "C12", "Fréquence →", 10, True, align="right")
    for f in range(1, 5):
        ecrire(ws, f"{'DEFG'[f - 1]}12", f, 11, True, align="center")
    ecrire(ws, "B13", "Gravité ↓", 10, True)
    for g in range(1, 5):
        ecrire(ws, f"C{12 + g}", g, 11, True, align="right")
        for f in range(1, 5):
            sc = g * f
            couleur = CORAIL if sc >= 9 else (JAUNE if sc >= 4 else VERT_CLAIR)
            ecrire(ws, f"{'DEFG'[f - 1]}{12 + g}", sc, 12, True, BLANC if sc >= 9 else ENCRE, couleur, "center", bord=True)
    for c in "EFG":
        ws.column_dimensions[c].width = 10
    ws.column_dimensions["D"].width = 40
    ecrire(ws, "B18", "Rouge (9 à 16) : tout de suite · Orange (4 à 8) : dans les prochains mois · Vert (1 à 3) : à surveiller",
           10, True)
    mise_en_page(ws, paysage=False)
    proteger(ws)


def feuille_duerp(wb, exemple=False):
    ws = wb.create_sheet("Exemple rempli" if exemple else "Mon DUERP")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "A1", ("EXEMPLE · " if exemple else "") + "Document unique d'évaluation des risques professionnels", 16, True)
    champs = [("A3", "Nom du commerce :", "C3"), ("A4", "Adresse :", "C4"), ("A5", "Nombre de salariés :", "C5"),
              ("A6", "Fait par (et avec qui) :", "C6"), ("G3", "Date de cette version :", "I3"),
              ("G4", "Numéro de version :", "I4"), ("G5", "Date d'aujourd'hui :", "I5")]
    for lab, txt, cell in champs:
        ecrire(ws, lab, txt, 10, True)
        if cell != "I5":
            case_a_remplir(ws[cell], "dd/mm/yyyy" if cell == "I3" else None, "left")
    for m in ("C3:E3", "C4:E4", "C5:E5", "C6:E6"):
        ws.merge_cells(m)
    ecrire(ws, "I5", date(2027, 2, 10) if exemple else "=TODAY()", 10, True, fmt="dd/mm/yyyy", align="left")
    ecrire(ws, "G6", "Risques rouges / orange / verts :", 10, True)
    fin = L1 + NB - 1
    ecrire(ws, "I6", f'=COUNTIF(G{L1}:G{fin},"Rouge")&" / "&COUNTIF(G{L1}:G{fin},"Orange")&" / "&COUNTIF(G{L1}:G{fin},"Vert")',
           10, True)
    ws.merge_cells("J3:K3")
    ecrire(ws, "J3", "Actions en retard :", 10, True, align="right")
    ecrire(ws, "L3", f'=COUNTIF(M{L1}:M{fin},"⚠*")', 12, True, "C0392B")
    ecrire(ws, "A8", "Choisis G (gravité) et F (fréquence) de 1 à 4 : le score et la couleur se calculent. "
           "Les lignes sont un exemple pour un snack : garde, modifie ou efface.", 10, couleur=GRIS, italique=True)
    cols = [("A", "Unité de travail", 18), ("B", "Danger", 20), ("C", "Risque (ce qui peut arriver)", 26),
            ("D", "G", 5), ("E", "F", 5), ("F", "Score", 7), ("G", "Niveau", 9), ("H", "Mesures existantes", 24),
            ("I", "Actions à faire", 32), ("J", "Responsable", 12), ("K", "Échéance", 11), ("L", "Statut", 10),
            ("M", "Contrôle", 14), ("N", "", 2)]
    entete_tableau(ws, L1 - 1, cols, 34)
    ws.column_dimensions["N"].hidden = True
    dv_u = DataValidation(type="list", formula1='"' + ",".join(UNITES) + '"', allow_blank=True, showErrorMessage=False)
    dv_n = DataValidation(type="list", formula1='"1,2,3,4"', allow_blank=True, error="Choisis une note de 1 à 4.",
                          showErrorMessage=True)
    dv_s = DataValidation(type="list", formula1='"' + ",".join(STATUTS) + '"', allow_blank=True)
    dv_d = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True,
                          error="Écris une date, par exemple 31/01/2027.", showErrorMessage=True)
    for dv in (dv_u, dv_n, dv_s, dv_d):
        ws.add_data_validation(dv)
    for i in range(NB):
        r = L1 + i
        for col in "ABCDEHIJKL":
            case_a_remplir(ws[f"{col}{r}"], "dd/mm/yy" if col == "K" else None, "center" if col in "DEKL" else "left")
        dv_u.add(f"A{r}"); dv_n.add(f"D{r}:E{r}"); dv_s.add(f"L{r}"); dv_d.add(f"K{r}")
        ecrire(ws, f"F{r}", f'=IF(OR(D{r}="",E{r}=""),"",D{r}*E{r})', 11, True, align="center", bord=True)
        ecrire(ws, f"G{r}", f'=IF(F{r}="","",IF(F{r}>=9,"Rouge",IF(F{r}>=4,"Orange","Vert")))', 10, True,
               align="center", bord=True)
        ecrire(ws, f"M{r}", f'=IF(OR(I{r}="",L{r}="Fait"),IF(L{r}="Fait","Fait",""),IF(K{r}="",'
                            f'IF(F{r}="","","⚠ Mets une échéance"),IF(K{r}<$I$5,"⚠ En retard","")))',
               9, align="center", bord=True)
        ecrire(ws, f"N{r}", f'=IF(F{r}="","",F{r}+({L1 + NB}-ROW())/1000)')
        ws.row_dimensions[r].height = 32
        if i < len(LIGNES):
            u, d, rq, g, f, mes, act, resp, ech, st = LIGNES[i]
            vals = {"A": u, "B": d, "C": rq, "I": act}
            if exemple:
                vals.update({"D": g, "E": f, "H": mes, "J": resp, "K": ech, "L": st})
            for col, v in vals.items():
                ws[f"{col}{r}"].value = v if v not in ("", None) else None
    if exemple:
        # l'exemple de Karim (ch. 8) : électricité supprimée, escalier de cave ajouté
        r = L1 + 11
        for col, v in zip("ABCDEHIJKL", ["Réception et réserve", "Escalier de la cave", "Chute en portant les caisses",
                                          3, 3, "Éclairage refait", "Main courante ; caisses descendues à deux ou au monte-charge",
                                          "Karim", date(2027, 2, 15), "À faire"]):
            ws[f"{col}{r}"].value = v
        r = L1 + 10
        for col in "ABCDEHIJKL":
            ws[f"{col}{r}"].value = None
        ws[f"A{r}"].value = "Livraison"
        ws[f"C{r}"].value = "Pas de livraison à domicile pour l'instant : à évaluer si ça change"
        r = L1 + len(LIGNES)
        for col, v in zip("ABCDEHIJKL", ["Tout le snack", "Électricité", "Électrisation", 4, 1,
                                          "Installation refaite en 2026 par un électricien", "Ne pas bricoler", "Karim", None, "Fait"]):
            ws[f"{col}{r}"].value = v
        ws["C3"].value, ws["C4"].value, ws["C5"].value = "Chez Karim (exemple inventé)", "1 rue de l'Exemple, 00000 Ville", 2
        ws["C6"].value, ws["I3"].value, ws["I4"].value = "Karim, avec Sofia (salariée)", date(2027, 1, 10), "v2"
    ws.conditional_formatting.add(f"F{L1}:G{fin}", FormulaRule(formula=[f'$G{L1}="Rouge"'], fill=fond(CORAIL), font=police(11, True, BLANC)))
    ws.conditional_formatting.add(f"F{L1}:G{fin}", FormulaRule(formula=[f'$G{L1}="Orange"'], fill=fond(JAUNE)))
    ws.conditional_formatting.add(f"F{L1}:G{fin}", FormulaRule(formula=[f'$G{L1}="Vert"'], fill=fond(VERT_CLAIR)))
    ws.conditional_formatting.add(f"M{L1}:M{fin}", FormulaRule(formula=[f'LEFT(M{L1},1)="⚠"'], fill=fond(CORAIL_CLAIR), font=police(9, True, "C0392B")))
    ws.conditional_formatting.add(f"M{L1}:M{fin}", FormulaRule(formula=[f'M{L1}="Fait"'], fill=fond(VERT_CLAIR)))
    ws.freeze_panes = f"D{L1}"
    mise_en_page(ws, paysage=True, lignes_titre=f"{L1 - 1}:{L1 - 1}")
    proteger(ws)
    return ws


def feuille_priorites(wb, src="'Mon DUERP'", nom="Priorités"):
    ws = wb.create_sheet(nom)
    ws.sheet_view.showGridLines = False
    ecrire(ws, "A1", "Mes priorités (tri automatique)", 16, True)
    ecrire(ws, "A2", "Les risques sont triés du score le plus haut au plus bas. Rien à remplir ici : tout vient de « Mon DUERP ».",
           10, couleur=GRIS)
    cols = [("A", "N°", 5), ("B", "Score", 7), ("C", "Niveau", 9), ("D", "Unité de travail", 20), ("E", "Risque", 30),
            ("F", "Actions à faire", 40), ("G", "Responsable", 13), ("H", "Échéance", 11), ("I", "Statut", 10)]
    entete_tableau(ws, 4, cols)
    cle = f"{src}!$N${L1}:$N${L1 + NB - 1}"
    for k in range(NB):
        r = 5 + k
        ecrire(ws, f"A{r}", f'=IF(COUNT({cle})<{k + 1},"",{k + 1})', 10, align="center", bord=True)
        pos = f"MATCH(LARGE({cle},{k + 1}),{cle},0)"
        for col, scol, fmt in [("B", "F", None), ("C", "G", None), ("D", "A", None), ("E", "C", None),
                               ("F", "I", None), ("G", "J", None), ("H", "K", "dd/mm/yy"), ("I", "L", None)]:
            ecrire(ws, f"{col}{r}", f'=IF($A{r}="","",IF(INDEX({src}!${scol}${L1}:${scol}${L1 + NB - 1},{pos})="","",'
                                    f'INDEX({src}!${scol}${L1}:${scol}${L1 + NB - 1},{pos})))',
                   10, align="center" if col in "ABCHI" else "left", bord=True, wrap=True, fmt=fmt)
        ws.row_dimensions[r].height = 28
    fin = 4 + NB
    ws.conditional_formatting.add(f"B5:C{fin}", FormulaRule(formula=['$C5="Rouge"'], fill=fond(CORAIL), font=police(11, True, BLANC)))
    ws.conditional_formatting.add(f"B5:C{fin}", FormulaRule(formula=['$C5="Orange"'], fill=fond(JAUNE)))
    ws.conditional_formatting.add(f"B5:C{fin}", FormulaRule(formula=['$C5="Vert"'], fill=fond(VERT_CLAIR)))
    mise_en_page(ws, paysage=True, lignes_titre="4:4")
    proteger(ws)


def feuille_maj(wb):
    ws = wb.create_sheet("Mises à jour")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "B2", "Historique des mises à jour", 16, True)
    ecrire(ws, "B3", "Garde chaque version (imprimée ou en PDF) pendant 40 ans. Mets à jour à chaque changement important : "
           "nouvelle machine, travaux, nouvelle organisation, accident ou presque-accident.", 10, couleur=GRIS, wrap=True)
    ws.merge_cells("B3:E3"); ws.row_dimensions[3].height = 30
    entete_tableau(ws, 5, [("A", "", 3), ("B", "Date", 12), ("C", "Version", 9), ("D", "Ce qui a changé et pourquoi", 60),
                           ("E", "Fait par", 18)])
    ws["A5"].fill = fond(BLANC)
    for i in range(30):
        for col in "BCDE":
            case_a_remplir(ws[f"{col}{6 + i}"], "dd/mm/yyyy" if col == "B" else None, "left" if col == "D" else "center")
    mise_en_page(ws, paysage=False)
    proteger(ws)


def main():
    wb = Workbook()
    mode(wb)
    feuille_grille(wb)
    feuille_duerp(wb)
    feuille_priorites(wb)
    feuille_maj(wb)
    feuille_duerp(wb, exemple=True)
    feuille_priorites(wb, "'Exemple rempli'", "Exemple priorités")
    finir(wb, SORTIE, ["Mode d'emploi", "Mon DUERP", "Priorités", "Mises à jour", "Exemple rempli", "Exemple priorités", "Grille"],
          {"Mode d'emploi": JAUNE, "Mon DUERP": JAUNE, "Priorités": JAUNE, "Mises à jour": JAUNE,
           "Exemple rempli": VERT, "Exemple priorités": VERT, "Grille": GRIS})


if __name__ == "__main__":
    main()
