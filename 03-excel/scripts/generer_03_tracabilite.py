"""Fichier 3 du pack Snack : traçabilité et contrôle à réception.

Sources (voir 01-sources/sources-officielles.md) :
- H11 : températures maximales (tableau DGAL, arrêté du 21/12/2009)
- H27 : réception — tolérance ±2 °C au contact de l'emballage, puis ±1 °C à cœur ;
        livraison refusable si l'écart à cœur n'est pas conforme ; produits périmés interdits
- H28 : traçabilité — identifier les fournisseurs (nom, adresse, nature des produits,
        date de livraison), lots recommandés, garder étiquettes et bons, alerte DDPP
- H25 : durées de conservation (bons avec température 3 ans, traçabilité 6 mois après DLC/DDM)
"""
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from commun import *  # noqa
from generer_01_temperatures import LIMITES

SORTIE = Path(__file__).resolve().parents[1] / "sortie" / "snack" / "03-tracabilite-reception.xlsx"
CATEGORIES = [(l, v) for l, v, _ in LIMITES] + [("Produit sec ou ambiant (pas de froid)", None)]
NB_FOURN = 20
NB_REC = 300
R1 = 8


def mode(wb):
    mode_emploi(wb, "Traçabilité et contrôle à réception", 3, [
        ("À quoi sert ce fichier ?", [
            "À noter chaque livraison : qui t'a livré, quoi, quel lot, quelle date limite, à quelle température, "
            "et si tu as accepté. En cas de rappel de produit ou de contrôle, tu retrouves l'information en 2 minutes.",
        ]),
        ("Comment le remplir", [
            "1. Onglet « Mes fournisseurs » : nom, adresse, téléphone et produits livrés. Une fois pour toutes.",
            "2. Onglet « Réceptions », à chaque livraison : une ligne par produit. Choisis le fournisseur et la catégorie "
            "dans la liste : la limite de température se met toute seule.",
            "3. Mesure la température au contact de l'emballage. Si elle est trop haute, le fichier te demande de mesurer à cœur.",
            "4. Quand un produit est fini, mets une marque dans « Fini ? » : l'alerte de date s'arrête.",
            ("Le fichier t'alerte quand une DLC est dépassée ou proche (nombre de jours réglable en haut de l'onglet).",
             {"italique": True, "couleur": GRIS}),
            ("Les cases à remplir sont en jaune clair. Regarde l'onglet « Exemple rempli ».", {"italique": True, "couleur": GRIS}),
        ]),
        ("La règle officielle, en clair", [
            "• Tu dois pouvoir dire aux autorités, à leur demande, qui t'a livré quoi : nom et adresse du fournisseur, "
            "nature des produits, date de livraison. Le support est libre (cahier, classeur, ce fichier).",
            "• Recommandé : noter les numéros de lot et les quantités. Méthode simple admise : garder les étiquettes et "
            "les bons de livraison, rangés et faciles à retrouver.",
            "• À la réception, contrôle la température des produits frais et surgelés. Tolérance de 2 °C au contact de "
            "l'emballage, puis de 1 °C à cœur. Si la température à cœur n'est pas bonne, tu peux refuser la livraison.",
            "• Un produit à DLC dépassée ne s'utilise pas.",
            "• Un produit peut être dangereux (rappel, problème constaté) ? Retire-le tout de suite, préviens la DDPP, "
            "et informe les clients s'il a pu leur être servi.",
            "• Viandes : garde une étiquette de chaque lot. Elle sert aussi à afficher l'origine des viandes servies.",
        ]),
        ("Combien de temps garder les papiers ?", [
            ("• Bons de livraison avec relevé de température : 3 ans.", {"gras": True}),
            "• Autres bons de livraison : 6 mois.",
            "• Informations de traçabilité (lot, DLC, DDM) : 6 mois après la date limite pour les produits périssables, "
            "5 ans pour les autres denrées (détail dans le guide de bonnes pratiques).",
        ]),
    ], [
        ("Guide de bonnes pratiques d'hygiène, restauration rapide 2024 (PDF, p. 84, 108 et 233-245)", "https://agriculture.gouv.fr/telecharger/144282"),
        ("Tableau des températures de conservation (ministère de l'Agriculture, PDF)", "https://agriculture.gouv.fr/telecharger/119391"),
        ("Règles d'hygiène en restauration, fiche F32189 (entreprendre.service-public.gouv.fr)", "https://entreprendre.service-public.gouv.fr/vosdroits/F32189"),
    ])


def feuille_categories(wb):
    ws = wb.create_sheet("Catégories")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "B2", "Catégories et températures maximales", 16, True)
    ecrire(ws, "B3", "Source : tableau du ministère de l'Agriculture (arrêté du 21/12/2009).", 10, couleur=GRIS)
    entete_tableau(ws, 5, [("A", "", 3), ("B", "Catégorie", 62), ("C", "Limite max (°C)", 16)])
    ws["A5"].fill = fond(BLANC)
    for i, (lib, lim) in enumerate(CATEGORIES):
        ecrire(ws, f"B{6 + i}", lib, bord=True, wrap=True)
        ecrire(ws, f"C{6 + i}", lim, gras=True, align="center", bord=True, fmt='+0" °C";-0" °C"')
    proteger(ws)
    mise_en_page(ws, paysage=False)
    n = 5 + len(CATEGORIES)
    return f"Catégories!$B$6:$B${n}", f"Catégories!$C$6:$C${n}"


def feuille_fournisseurs(wb, exemple=False):
    ws = wb.create_sheet("Exemple fournisseurs" if exemple else "Mes fournisseurs")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "B2", ("EXEMPLE · " if exemple else "") + "Mes fournisseurs", 16, True)
    ecrire(ws, "B3", "Obligatoire : nom, adresse et produits livrés. Le téléphone t'aide en cas de rappel.", 10, couleur=GRIS)
    entete_tableau(ws, 5, [("A", "", 3), ("B", "Nom du fournisseur", 30), ("C", "Adresse", 42),
                           ("D", "Téléphone", 16), ("E", "Produits livrés", 40)])
    ws["A5"].fill = fond(BLANC)
    for i in range(NB_FOURN):
        for col in "BCDE":
            case_a_remplir(ws[f"{col}{6 + i}"], align="left")
    if exemple:
        donnees = [
            ("Grossiste Viandes Exemple", "12 rue Exemple, 00000 Ville", "01 00 00 00 00", "Steaks hachés, poulet, viande kebab"),
            ("Primeur Exemple", "3 avenue Exemple, 00000 Ville", "01 00 00 00 01", "Salade, tomates, oignons"),
            ("Cash & Carry Exemple", "ZA Exemple, 00000 Ville", "01 00 00 00 02", "Pain, sauces, frites surgelées, boissons"),
        ]
        for i, d in enumerate(donnees):
            for col, v in zip("BCDE", d):
                ws[f"{col}{6 + i}"].value = v
    proteger(ws)
    mise_en_page(ws, paysage=True, lignes_titre="5:5")
    return f"'{ws.title}'!$B$6:$B${5 + NB_FOURN}"


def feuille_receptions(wb, plage_cat, plage_lim, plage_fourn, exemple=False):
    ws = wb.create_sheet("Exemple rempli" if exemple else "Réceptions")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "A1", ("EXEMPLE · " if exemple else "") + "Réceptions : traçabilité et températures", 16, True)
    ecrire(ws, "A2", "Une ligne par produit livré. Cases jaunes à remplir, le reste se calcule.", 10, couleur=GRIS)
    ecrire(ws, "A3", "Alerte DLC proche (jours avant) :", 10, True)
    case_a_remplir(ws["D3"], "0"); ws["D3"].value = 2
    ecrire(ws, "E3", "← à toi de choisir", 9, couleur=GRIS, italique=True)
    ecrire(ws, "A4", "Date d'aujourd'hui :", 10, True)
    ecrire(ws, "D4", date(2027, 3, 5) if exemple else "=TODAY()", 10, True, fmt="dd/mm/yyyy", align="center")
    fin_l = R1 + (20 if exemple else NB_REC) - 1
    ecrire(ws, "H3", "Réceptions notées :", 10, True, align="right")
    ecrire(ws, "J3", f"=COUNT(A{R1}:A{fin_l})", 10, True)
    ecrire(ws, "H4", "Alertes ouvertes :", 10, True, align="right")
    ecrire(ws, "J4", f'=COUNTIF(P{R1}:Q{fin_l},"⚠*")', 10, True, "C0392B")
    cols = [("A", "Date de livraison", 11), ("B", "Fournisseur (liste)", 20), ("C", "Produit", 22),
            ("D", "Catégorie (liste)", 26), ("E", "Limite", 8), ("F", "N° de lot", 12), ("G", "DLC ou DDM", 7),
            ("H", "Date limite", 11), ("I", "Quantité", 9), ("J", "T° emballage", 9), ("K", "T° à cœur (si demandé)", 10),
            ("L", "Accepté ?", 10), ("M", "Motif / action", 26), ("N", "Initiales", 8), ("O", "Fini ?", 6),
            ("P", "Contrôle T°", 16), ("Q", "Alerte date", 18)]
    entete_tableau(ws, R1 - 1, cols, 40)
    dv_f = DataValidation(type="list", formula1=plage_fourn, allow_blank=True, showErrorMessage=False)
    dv_c = DataValidation(type="list", formula1=plage_cat, allow_blank=True,
                          error="Choisis une catégorie dans la liste.", showErrorMessage=True)
    dv_t = DataValidation(type="list", formula1='"DLC,DDM"', allow_blank=True)
    dv_a = DataValidation(type="list", formula1='"Accepté,Refusé"', allow_blank=True)
    dv_o = DataValidation(type="list", formula1='"✓"', allow_blank=True, showErrorMessage=False)
    dv_temp = DataValidation(type="decimal", operator="between", formula1="-40", formula2="60", allow_blank=True,
                             error="Écris une température en °C.", showErrorMessage=True)
    dv_d = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True,
                          error="Écris une date, par exemple 05/03/2027.", showErrorMessage=True)
    for dv in (dv_f, dv_c, dv_t, dv_a, dv_o, dv_temp, dv_d):
        ws.add_data_validation(dv)
    dv_f.add(f"B{R1}:B{fin_l}"); dv_c.add(f"D{R1}:D{fin_l}"); dv_t.add(f"G{R1}:G{fin_l}")
    dv_a.add(f"L{R1}:L{fin_l}"); dv_o.add(f"O{R1}:O{fin_l}"); dv_temp.add(f"J{R1}:K{fin_l}")
    dv_d.add(f"A{R1}:A{fin_l}"); dv_d.add(f"H{R1}:H{fin_l}")
    for r in range(R1, fin_l + 1):
        for col, fmt, al in [("A", "dd/mm/yyyy", "center"), ("B", None, "left"), ("C", None, "left"), ("D", None, "left"),
                             ("F", "@", "center"), ("G", None, "center"), ("H", "dd/mm/yyyy", "center"), ("I", None, "center"),
                             ("J", "0.0", "center"), ("K", "0.0", "center"), ("L", None, "center"), ("M", None, "left"),
                             ("N", None, "center"), ("O", None, "center")]:
            case_a_remplir(ws[f"{col}{r}"], fmt, al)
        ecrire(ws, f"E{r}", f'=IF(D{r}="","",IF(ISNA(MATCH(D{r},{plage_cat},0)),"",'
                            f'IF(INDEX({plage_lim},MATCH(D{r},{plage_cat},0))="","",INDEX({plage_lim},MATCH(D{r},{plage_cat},0)))))',
               9, True, align="center", bord=True, fmt='+0" °C";-0" °C";0" °C"')
        ecrire(ws, f"P{r}", f'=IF(OR(J{r}="",E{r}=""),"",IF(J{r}<=E{r}+2,"OK",IF(K{r}="","⚠ Mesure à cœur",'
                            f'IF(K{r}<=E{r}+1,"OK à cœur",IF(L{r}="Refusé","Refusé (noté)","⚠ Refus possible")))))',
               9, align="center", bord=True)
        ecrire(ws, f"Q{r}", f'=IF(OR(H{r}="",G{r}<>"DLC",O{r}<>"",L{r}="Refusé"),"",IF(H{r}<$D$4,"⚠ DLC dépassée",'
                            f'IF(H{r}-$D$4<=$D$3,"⚠ DLC dans "&(H{r}-$D$4)&" j","")))',
               9, align="center", bord=True)
    regle_alerte(ws, f"P{R1}:Q{fin_l}", f"P{R1}")
    from openpyxl.formatting.rule import FormulaRule
    ws.conditional_formatting.add(f"P{R1}:P{fin_l}", FormulaRule(formula=[f'P{R1}="OK à cœur"'], fill=fond(VERT_CLAIR)))
    ws.freeze_panes = f"D{R1}"
    mise_en_page(ws, lignes_titre=f"{R1 - 1}:{R1 - 1}")
    if exemple:
        ecrire(ws, "A2", "Exemple inventé (snack « Chez Karim »), avec une date d'aujourd'hui fixée au 05/03/2027 "
               "pour te montrer les alertes.", 10, couleur=GRIS, italique=True)
        L = [c for c, _ in CATEGORIES]
        donnees = [
            (date(2027, 3, 1), "Grossiste Viandes Exemple", "Steaks hachés 15 % (carton 10 kg)", L[0], "L2703A", "DLC", date(2027, 3, 6), "10 kg", 1.5, None, "Accepté", "", "KB", ""),
            (date(2027, 3, 1), "Grossiste Viandes Exemple", "Filets de poulet", L[4], "P0227", "DLC", date(2027, 3, 4), "5 kg", 3.2, None, "Accepté", "", "KB", "✓"),
            (date(2027, 3, 1), "Primeur Exemple", "Salade iceberg", L[7], "", "DLC", None, "2 cagettes", 7, None, "Accepté", "", "KB", ""),
            (date(2027, 3, 3), "Cash & Carry Exemple", "Frites surgelées", L[9], "FR8841", "DDM", date(2027, 11, 30), "4 x 2,5 kg", -15, None, "Accepté", "", "SM", ""),
            (date(2027, 3, 3), "Grossiste Viandes Exemple", "Viande kebab (cône)", L[3], "K1203", "DLC", date(2027, 3, 9), "1 cône", 7.2, 6.8, "Refusé", "Livreur prévenu, refus noté sur le bon", "SM", ""),
            (date(2027, 3, 4), "Cash & Carry Exemple", "Cheddar en tranches", L[6], "CH118", "DLC", date(2027, 3, 4), "2 kg", 2.8, None, "Accepté", "", "KB", ""),
            (date(2027, 3, 4), "Cash & Carry Exemple", "Pains burger", L[10], "PB55", "DDM", date(2027, 3, 20), "60", None, None, "Accepté", "", "KB", ""),
            (date(2027, 3, 4), "Grossiste Viandes Exemple", "Steaks hachés 15 % (carton 10 kg)", L[0], "L2704B", "DLC", date(2027, 3, 10), "10 kg", 4.5, 2.9, "Accepté", "Mesuré à cœur : 2,9 °C, accepté", "KB", ""),
        ]
        for i, d in enumerate(donnees):
            for col, v in zip("ABCDFGHIJKLMNO", d):
                ws[f"{col}{R1 + i}"].value = v if v != "" else None
            ws.row_dimensions[R1 + i].height = 28
    proteger(ws)


def main():
    wb = Workbook()
    mode(wb)
    plage_cat, plage_lim = feuille_categories(wb)
    pf = feuille_fournisseurs(wb)
    feuille_receptions(wb, plage_cat, plage_lim, pf)
    pfe = feuille_fournisseurs(wb, exemple=True)
    feuille_receptions(wb, plage_cat, plage_lim, pfe, exemple=True)
    finir(wb, SORTIE, ["Mode d'emploi", "Mes fournisseurs", "Réceptions", "Exemple rempli", "Exemple fournisseurs", "Catégories"],
          {"Mode d'emploi": JAUNE, "Mes fournisseurs": JAUNE, "Exemple rempli": VERT, "Exemple fournisseurs": VERT,
           "Catégories": GRIS})


if __name__ == "__main__":
    main()
