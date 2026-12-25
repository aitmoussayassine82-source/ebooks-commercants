"""Fichier 4 du pack Snack : tableau des allergènes.

Sources (voir 01-sources/sources-officielles.md) :
- H14 : les 14 allergènes à signaler (règlement UE 1169/2011, annexe II ; F32192)
- H15 : information écrite, librement accessible, près des plats ou des lieux de consommation
- H30 : allergène utilisé tel quel ou comme ingrédient d'un ingrédient ; sur place par plat ou en
        indiquant où l'info est disponible ; vente à distance avant la fin de l'achat ;
        fiches techniques fournisseurs ; garder une étiquette de chaque lot
- H35 : vente à emporter — information sur le produit ou juste à côté (R412-13)
"""
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from commun import *  # noqa

SORTIE = Path(__file__).resolve().parents[1] / "sortie" / "snack" / "04-tableau-allergenes.xlsx"
ALLERGENES = ["Gluten (céréales)", "Crustacés", "Œufs", "Poissons", "Arachides", "Soja", "Lait",
              "Fruits à coque", "Céleri", "Moutarde", "Sésame", "Sulfites", "Lupin", "Mollusques"]
COLS_A = [chr(ord("C") + i) for i in range(14)]  # C..P
NB_PLATS = 30
P1 = 8


def mode(wb):
    mode_emploi(wb, "Tableau des allergènes", 4, [
        ("À quoi sert ce fichier ?", [
            "À noter, plat par plat, les allergènes qu'il contient, puis à imprimer une fiche claire pour le comptoir. "
            "Quand un client demande « il y a quoi dans la sauce ? », tu as la réponse écrite.",
        ]),
        ("Comment le remplir", [
            "1. Onglet « Mes plats » : écris le nom de ton commerce et la date de mise à jour.",
            "2. Une ligne par plat, sauce, dessert ou boisson. Mets un X sous chaque allergène présent.",
            "3. Vérifie la composition sur les étiquettes et les fiches techniques de tes fournisseurs : un allergène "
            "caché dans un ingrédient compte aussi (ex. moutarde dans une sauce, gluten dans une panure).",
            "4. Onglet « Fiche comptoir » : elle se remplit toute seule. Imprime-la et affiche-la là où les clients la voient.",
            ("Change une recette ou un fournisseur ? Mets le tableau à jour, change la date, réimprime.", {"gras": True}),
            ("Les cases à remplir sont en jaune clair. Regarde l'onglet « Exemple rempli ».", {"italique": True, "couleur": GRIS}),
        ]),
        ("La règle officielle, en clair", [
            "• 14 allergènes doivent être signalés : céréales contenant du gluten, crustacés, œufs, poissons, arachides, soja, "
            "lait, fruits à coque, céleri, moutarde, sésame, sulfites (plus de 10 mg/kg ou 10 mg/l), lupin, mollusques.",
            "• Sur place : l'information est écrite, lisible et visible, là où les clients sont admis. Soit plat par plat, "
            "soit en indiquant clairement où le client peut la consulter librement.",
            "• Vente à distance (commande en ligne, par téléphone) : l'information est donnée avant la fin de l'achat.",
            "• Évite les mélanges : ustensiles dédiés, produits allergènes préparés en dernier, nettoyage entre deux préparations. "
            "Forme ton équipe (cuisine et comptoir).",
            "• Garde une étiquette de chaque lot utilisé.",
            "• Vente à emporter, sans emballage ou emballé au comptoir : l'information est sur le produit ou juste à côté.",
            ("Notre conseil : affiche la fiche pour tous tes clients, sur place comme à emporter. C'est simple et ça rassure.",
             {"italique": True, "couleur": GRIS}),
        ]),
    ], [
        ("Allergènes en restauration, fiche F32192 (entreprendre.service-public.gouv.fr)", "https://entreprendre.service-public.gouv.fr/vosdroits/F32192"),
        ("Guide de bonnes pratiques d'hygiène, restauration rapide 2024 (PDF, p. 100-101)", "https://agriculture.gouv.fr/telecharger/144282"),
    ])


EXEMPLE = [
    ("Burger classique", "Gluten (céréales),Œufs,Lait,Moutarde,Sésame"),
    ("Cheeseburger double", "Gluten (céréales),Œufs,Lait,Moutarde,Sésame"),
    ("Tenders de poulet (panure)", "Gluten (céréales),Œufs"),
    ("Kebab galette", "Gluten (céréales),Lait"),
    ("Assiette kebab (sans pain)", "Lait"),
    ("Frites", ""),
    ("Sauce blanche", "Œufs,Lait"),
    ("Sauce samouraï", "Œufs,Moutarde"),
    ("Sauce ketchup", ""),
    ("Wrap au thon", "Gluten (céréales),Poissons,Œufs,Moutarde"),
    ("Brownie", "Gluten (céréales),Œufs,Lait,Fruits à coque,Soja"),
    ("Milkshake vanille", "Lait"),
]


def feuille_plats(wb, exemple=False):
    ws = wb.create_sheet("Exemple rempli" if exemple else "Mes plats")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "A1", ("EXEMPLE · " if exemple else "") + "Mes plats et leurs allergènes", 16, True)
    ecrire(ws, "A2", "Mets un X sous chaque allergène présent, même caché dans un ingrédient (sauce, panure, pain).",
           10, couleur=GRIS)
    ecrire(ws, "A3", "Nom du commerce :", 10, True)
    case_a_remplir(ws["B3"], align="left")
    ecrire(ws, "A4", "Mis à jour le :", 10, True)
    case_a_remplir(ws["B4"], "dd/mm/yyyy", "left")
    ws.column_dimensions["A"].width = 30
    ws.column_dimensions["B"].width = 18
    ecrire(ws, "A7", "Plat, sauce, dessert, boisson", 10, True, BLANC, ENCRE, "center", wrap=True)
    ecrire(ws, "B7", "Nombre d'allergènes", 10, True, BLANC, ENCRE, "center", wrap=True)
    for col, a in zip(COLS_A, ALLERGENES):
        ws.column_dimensions[col].width = 6
        c = ecrire(ws, f"{col}7", a, 9, True, BLANC, ENCRE, "center")
        c.alignment = Alignment(text_rotation=90, horizontal="center", vertical="bottom", wrap_text=True)
    ws.column_dimensions["Q"].width = 30
    ecrire(ws, "Q7", "Remarque (ex. sans gluten possible ?)", 10, True, BLANC, ENCRE, "center", wrap=True)
    ws.row_dimensions[7].height = 100
    dv = DataValidation(type="list", formula1='"X"', allow_blank=True, error="Mets un X ou laisse vide.",
                        showErrorMessage=True)
    ws.add_data_validation(dv)
    for i in range(NB_PLATS):
        r = P1 + i
        case_a_remplir(ws[f"A{r}"], align="left")
        ecrire(ws, f"B{r}", f'=IF(A{r}="","",COUNTIF(C{r}:P{r},"X"))', 10, align="center", bord=True)
        for col in COLS_A:
            case_a_remplir(ws[f"{col}{r}"])
        dv.add(f"C{r}:P{r}")
        case_a_remplir(ws[f"Q{r}"], align="left")
    ws.conditional_formatting.add(f"C{P1}:P{P1 + NB_PLATS - 1}",
                                  FormulaRule(formula=[f'C{P1}="X"'], fill=fond(CORAIL), font=police(11, True, BLANC)))
    ws.freeze_panes = f"C{P1}"
    mise_en_page(ws, lignes_titre="7:7")
    if exemple:
        ws["B3"].value = "Chez Karim (exemple inventé)"
        ws["B4"].value = date(2027, 3, 1)
        ecrire(ws, "D3", "Exemple inventé : la composition réelle dépend de TES recettes et de TES fournisseurs.",
               10, couleur="C0392B", italique=True)
        for i, (plat, al) in enumerate(EXEMPLE):
            r = P1 + i
            ws[f"A{r}"].value = plat
            for a in [x for x in al.split(",") if x]:
                ws[f"{COLS_A[ALLERGENES.index(a)]}{r}"].value = "X"
        ws[f"Q{P1 + 4}"].value = "Sans pain : pas de gluten (vérifier la sauce)"
    proteger(ws)


def feuille_fiche(wb, exemple=False):
    src = "'Exemple rempli'" if exemple else "'Mes plats'"
    ws = wb.create_sheet("Exemple fiche" if exemple else "Fiche comptoir")
    ws.sheet_view.showGridLines = False
    ws.merge_cells("A1:P1")
    ecrire(ws, "A1", f'=IF({src}!B3="","ALLERGÈNES DE NOS PLATS","ALLERGÈNES · "&UPPER({src}!B3))', 20, True, align="center")
    ws.row_dimensions[1].height = 34
    ws.merge_cells("A2:P2")
    ecrire(ws, "A2", "● = ce plat contient cet allergène. Questions sur la composition : renseignements au comptoir.",
           11, align="center")
    ws.merge_cells("A3:P3")
    ecrire(ws, "A3", f'=IF({src}!B4="","Mis à jour le : ……/……/……","Mis à jour le "&{date_texte(src + "!B4")})',
           10, couleur=GRIS, align="center")
    ws.column_dimensions["A"].width = 32
    ecrire(ws, "A5", "Plat", 11, True, BLANC, ENCRE, "center")
    for i, a in enumerate(ALLERGENES):
        col = chr(ord("B") + i)
        ws.column_dimensions[col].width = 6.5
        c = ecrire(ws, f"{col}5", a, 10, True, BLANC, ENCRE, "center")
        c.alignment = Alignment(text_rotation=90, horizontal="center", vertical="bottom", wrap_text=True)
    ws.column_dimensions["P"].width = 26
    ecrire(ws, "P5", "Remarque", 11, True, BLANC, ENCRE, "center")
    ws.row_dimensions[5].height = 96
    for k in range(NB_PLATS):
        r, p = 6 + k, P1 + k
        ecrire(ws, f"A{r}", f'=IF({src}!A{p}="","",{src}!A{p})', 11, True, bord=True, wrap=True)
        for i in range(14):
            col = chr(ord("B") + i)
            ecrire(ws, f"{col}{r}", f'=IF({src}!{COLS_A[i]}{p}="X","●","")', 13, True, "C0392B", align="center", bord=True)
        ecrire(ws, f"P{r}", f'=IF({src}!Q{p}="","",{src}!Q{p})', 9, bord=True, wrap=True)
        ws.row_dimensions[r].height = 22
    ws.conditional_formatting.add(f"A6:P{5 + NB_PLATS}", FormulaRule(formula=['MOD(ROW(),2)=0'], fill=fond("F7F5F0")))
    ws.print_area = f"A1:P{5 + NB_PLATS}"
    mise_en_page(ws, paysage=True)
    ws.page_setup.fitToHeight = 1
    proteger(ws)


def main():
    wb = Workbook()
    mode(wb)
    feuille_plats(wb)
    feuille_fiche(wb)
    feuille_plats(wb, exemple=True)
    feuille_fiche(wb, exemple=True)
    finir(wb, SORTIE, ["Mode d'emploi", "Mes plats", "Fiche comptoir", "Exemple rempli", "Exemple fiche"],
          {"Mode d'emploi": JAUNE, "Mes plats": JAUNE, "Fiche comptoir": JAUNE, "Exemple rempli": VERT, "Exemple fiche": VERT})


if __name__ == "__main__":
    main()
