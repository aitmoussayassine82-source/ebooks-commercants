"""Fichier 1 du pack Snack : relevés de températures.

Sources (voir 01-sources/sources-officielles.md) :
- H11 : températures maximales (tableau DGAL, arrêté du 21/12/2009)
- H19 : thermomètre obligatoire dans la chambre froide (F32189)
- H25 : garder les fiches de températures 3 ans minimum (GBPH restauration rapide)
- H27 : régler sur la température la plus basse, que faire si hors limite,
        refroidissement < 10 °C à cœur en moins de 2 h (GBPH restauration rapide)
"""
import sys
from datetime import date, time
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from commun import *  # noqa

SORTIE = Path(__file__).resolve().parents[1] / "sortie" / "snack" / "01-releves-temperatures.xlsx"

# Catégories officielles (H11) : (libellé, limite max en °C, type)
LIMITES = [
    ("Viandes hachées (steaks de burger)", 2, "Frigo"),
    ("Produits de la pêche (poisson, crevettes)", 2, "Frigo"),
    ("Préparations faites à l'avance (sauces, crudités préparées)", 3, "Frigo"),
    ("Préparations de viandes (marinée, assaisonnée)", 4, "Frigo"),
    ("Volailles (poulet, tenders)", 4, "Frigo"),
    ("Morceaux de viande découpés", 4, "Frigo"),
    ("Autres produits très périssables avec DLC (fromage, crème…)", 4, "Frigo"),
    ("Autres produits périssables", 8, "Frigo"),
    ("Surgelés : glaces et viandes hachées", -18, "Congélateur"),
    ("Autres surgelés", -12, "Congélateur"),
]
NB_ENCEINTES = 8
MOIS = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août",
        "Septembre", "Octobre", "Novembre", "Décembre"]
COLS_T = [chr(ord("D") + i) for i in range(NB_ENCEINTES)]  # D..K
COL_ACTION, COL_CTRL = "L", "M"
L_NOM, L_LIM, L1 = 5, 6, 7          # lignes : noms, limites, 1er relevé
NB_LIGNES = 62                     # 31 jours × 2 relevés


def feuille_mode_emploi(wb):
    ws = wb.active
    ws.title = "Mode d'emploi"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 110
    r = 2
    ecrire(ws, f"B{r}", "Relevés de températures", 22, True); r += 1
    ecrire(ws, f"B{r}", "Pack Snack · Premier Pas · fichier 1 · à jour au " + DATE_MAJ, 10, couleur=GRIS); r += 2

    def titre(t):
        nonlocal r
        ecrire(ws, f"B{r}", t, 14, True, fond_c=JAUNE_CLAIR); ws.row_dimensions[r].height = 24; r += 1

    def ligne(t, **k):
        nonlocal r
        ecrire(ws, f"B{r}", t, 11, wrap=True, **k); r += 1

    titre("À quoi sert ce fichier ?")
    ligne("À noter les températures de tes frigos et congélateurs, chaque jour. "
          "La case devient ROUGE toute seule si la température dépasse la limite. "
          "C'est la preuve, en cas de contrôle, que tu surveilles ton froid.")
    r += 1
    titre("Comment le remplir, en 3 étapes")
    ligne("1. Onglet « Mes frigos » : écris le nom de chaque frigo ou congélateur, puis choisis dans la liste "
          "le produit le plus sensible qu'il contient. La limite se met toute seule.")
    ligne("2. Chaque jour, dans l'onglet du mois : note la température à l'ouverture et à la fermeture, avec tes initiales.")
    ligne("3. Si une case devient rouge : note dans « Ce que j'ai fait » ton action (produits déplacés ou jetés, "
          "réparateur appelé, température après correction).")
    ligne("Les cases à remplir sont en jaune clair. Le reste se calcule tout seul. "
          "Regarde l'onglet « Exemple rempli » pour voir comment faire.", italique=True, couleur=GRIS)
    r += 1
    titre("La règle officielle, en clair")
    ligne("• Chaque produit a une température maximale (voir l'onglet « Limites officielles »).")
    ligne("• Plusieurs produits dans le même frigo ? Règle-le sur la température la plus basse.")
    ligne("• Un thermomètre est obligatoire dans la chambre froide.")
    ligne("• Température trop haute ? Vérifie d'abord : dégivrage en cours ? rush (porte souvent ouverte) ? "
          "thermomètre juste ? Si le problème est réel : appelle le réparateur, déplace ou jette les produits "
          "selon l'écart, et note l'anomalie, ce que tu as fait et ce que sont devenus les produits.")
    ligne("• Produit cuit à l'avance : il doit descendre sous 10 °C à cœur en moins de 2 heures "
          "(onglet « Refroidissement »).")
    ligne("• Garde tes fiches de températures au moins 3 ans.", gras=True)
    ligne("• Bonne pratique : relever à heure fixe, sans tout remplir d'un coup en fin de semaine.")
    r += 1
    titre("Sources officielles")
    sources = [
        ("Tableau des températures de conservation (ministère de l'Agriculture, PDF)", "https://agriculture.gouv.fr/telecharger/119391"),
        ("Arrêté du 21 décembre 2009 (Légifrance)", "https://www.legifrance.gouv.fr/loda/id/LEGITEXT000021676844/"),
        ("Tout sur la chaîne du froid (ministère de l'Agriculture)", "https://agriculture.gouv.fr/securite-sanitaire-des-aliments-tout-sur-la-chaine-du-froid"),
        ("Règles d'hygiène en restauration, fiche F32189 (entreprendre.service-public.gouv.fr)", "https://entreprendre.service-public.gouv.fr/vosdroits/F32189"),
        ("Guide de bonnes pratiques d'hygiène, restauration rapide 2024 (PDF)", "https://agriculture.gouv.fr/telecharger/144282"),
    ]
    for t, u in sources:
        lien(ws, f"B{r}", "• " + t, u); r += 1
    r += 1
    titre("Important")
    ligne(AVERTISSEMENT, couleur=GRIS)
    ligne("Version 0.9 (brouillon à valider) · à jour au " + DATE_MAJ, couleur=GRIS, italique=True)
    mise_en_page(ws, paysage=False)
    proteger(ws)


def feuille_limites(wb):
    ws = wb.create_sheet("Limites officielles")
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = 62
    ws.column_dimensions["C"].width = 18
    ws.column_dimensions["D"].width = 16
    ecrire(ws, "B2", "Températures maximales officielles", 16, True)
    ecrire(ws, "B3", "Source : tableau du ministère de l'Agriculture (arrêté du 21/12/2009). "
           "Plat gardé au chaud : +63 °C minimum.", 10, couleur=GRIS, wrap=True)
    ws.row_dimensions[3].height = 30
    for col, t in zip("BCD", ["Produit", "Limite max (°C)", "Où"]):
        ecrire(ws, f"{col}5", t, 11, True, BLANC, ENCRE, "center")
    for i, (lib, lim, typ) in enumerate(LIMITES):
        r = 6 + i
        ecrire(ws, f"B{r}", lib, bord=True, wrap=True)
        ecrire(ws, f"C{r}", lim, gras=True, align="center", bord=True, fmt='+0" °C";-0" °C"')
        ecrire(ws, f"D{r}", typ, align="center", bord=True)
    mise_en_page(ws, paysage=False)
    proteger(ws)
    return f"'Limites officielles'!$B$6:$B${5 + len(LIMITES)}", f"'Limites officielles'!$C$6:$C${5 + len(LIMITES)}"


def feuille_frigos(wb, plage_lib, plage_lim, exemple=None):
    ws = wb.create_sheet("Mes frigos")
    ws.sheet_view.showGridLines = False
    for col, w in zip("ABCDE", [3, 6, 36, 60, 16]):
        ws.column_dimensions[col].width = w
    ecrire(ws, "B2", "Mes frigos et congélateurs", 16, True)
    ecrire(ws, "B3", "Année des relevés :", 11, True)
    ws.merge_cells("B3:C3")
    c = ws["D3"]; c.value = 2027; case_a_remplir(c, "0", "left")
    dv_an = DataValidation(type="whole", operator="between", formula1="2024", formula2="2100",
                           error="Écris une année, par exemple 2027.", showErrorMessage=True)
    ws.add_data_validation(dv_an); dv_an.add("D3")
    ecrire(ws, "B4", "Choisis le produit LE PLUS SENSIBLE de chaque frigo : c'est lui qui donne la limite.",
           10, couleur=GRIS, italique=True)
    for col, t in zip("BCDE", ["N°", "Nom (ex. frigo sous le comptoir)", "Produit le plus sensible (liste)", "Limite max"]):
        ecrire(ws, f"{col}6", t, 11, True, BLANC, ENCRE, "center")
    dv = DataValidation(type="list", formula1=plage_lib, allow_blank=True,
                        error="Choisis un produit dans la liste.", showErrorMessage=True)
    ws.add_data_validation(dv)
    for i in range(NB_ENCEINTES):
        r = 7 + i
        ecrire(ws, f"B{r}", i + 1, gras=True, align="center", bord=True)
        case_a_remplir(ws[f"C{r}"], align="left")
        case_a_remplir(ws[f"D{r}"], align="left")
        dv.add(f"D{r}")
        ecrire(ws, f"E{r}", f'=IF(D{r}="","",INDEX({plage_lim},MATCH(D{r},{plage_lib},0)))',
               gras=True, align="center", bord=True, fmt='+0" °C";-0" °C"')
        ws.row_dimensions[r].height = 22
    mise_en_page(ws, paysage=False)
    proteger(ws)
    return ws


def entetes_mois(ws, titre_formule, source_noms, source_lims):
    ws.sheet_view.showGridLines = False
    larg = {"A": 13, "B": 11, "C": 9, COL_ACTION: 38, COL_CTRL: 20}
    for col, w in larg.items():
        ws.column_dimensions[col].width = w
    for col in COLS_T:
        ws.column_dimensions[col].width = 12
    ecrire(ws, "A1", titre_formule, 16, True)
    ecrire(ws, "A2", "Note la température (en °C) à l'ouverture et à la fermeture. Case rouge = limite dépassée : "
           "note ce que tu as fait.", 10, couleur=GRIS)
    ecrire(ws, "A3", "Relevés notés :", 10, True)
    ecrire(ws, "C3", f"=COUNT(D{L1}:K{L1 + NB_LIGNES - 1})", 10, True)
    ecrire(ws, "D3", "Alertes :", 10, True, align="right")
    ecrire(ws, "E3", f'=COUNTIF(M{L1}:M{L1 + NB_LIGNES - 1},"⚠*")', 10, True, couleur="C0392B")
    for col, t in zip(["A", "B", "C"], ["Date", "Moment", "Initiales"]):
        ws.merge_cells(f"{col}{L_NOM}:{col}{L_LIM}")
        ecrire(ws, f"{col}{L_NOM}", t, 10, True, BLANC, ENCRE, "center", wrap=True)
    for i, col in enumerate(COLS_T):
        ecrire(ws, f"{col}{L_NOM}", source_noms(i), 9, True, BLANC, ENCRE, "center", wrap=True)
        ecrire(ws, f"{col}{L_LIM}", source_lims(i), 9, True, ENCRE, JAUNE, "center", fmt='"max "+0" °C";"max "-0" °C";""')
    for col, t in [(COL_ACTION, "Ce que j'ai fait (si case rouge)"), (COL_CTRL, "Contrôle")]:
        ws.merge_cells(f"{col}{L_NOM}:{col}{L_LIM}")
        ecrire(ws, f"{col}{L_NOM}", t, 10, True, BLANC, ENCRE, "center", wrap=True)
    ws.row_dimensions[L_NOM].height = 42
    ws.freeze_panes = f"D{L1}"


def regles_couleur(ws, derniere):
    zone = f"D{L1}:K{derniere}"
    ws.conditional_formatting.add(zone, FormulaRule(
        formula=[f"AND(ISNUMBER(D{L1}),ISNUMBER(D${L_LIM}),D{L1}>D${L_LIM})"],
        fill=fond(CORAIL), font=police(11, True, BLANC), stopIfTrue=True))
    ws.conditional_formatting.add(zone, FormulaRule(
        formula=[f"AND(ISNUMBER(D{L1}),ISNUMBER(D${L_LIM}))"], fill=fond(VERT_CLAIR)))
    ws.conditional_formatting.add(f"M{L1}:M{derniere}", FormulaRule(
        formula=[f'LEFT(M{L1},1)="⚠"'], fill=fond(CORAIL_CLAIR), font=police(10, True, "C0392B")))


def formule_controle(r):
    alerte = f"SUMPRODUCT(ISNUMBER(D{r}:K{r})*ISNUMBER($D${L_LIM}:$K${L_LIM})*(D{r}:K{r}>$D${L_LIM}:$K${L_LIM}))"
    return (f'=IF(COUNT(D{r}:K{r})=0,"",IF({alerte}=0,"OK",'
            f'IF(L{r}="","⚠ Note ton action","⚠ Action notée")))')


def feuille_mois(wb, m):
    ws = wb.create_sheet(MOIS[m][:4] + "." if len(MOIS[m]) > 5 else MOIS[m])
    ws.title = MOIS[m]
    an = "'Mes frigos'!$D$3"
    entetes_mois(ws, f'="Relevés de températures · {MOIS[m].lower()} "&{an}',
                 lambda i: f"=IF('Mes frigos'!C{7 + i}=\"\",\"(libre)\",'Mes frigos'!C{7 + i})",
                 lambda i: f"=IF('Mes frigos'!E{7 + i}=\"\",\"\",'Mes frigos'!E{7 + i})")
    dv_t = DataValidation(type="decimal", operator="between", formula1="-40", formula2="100", allow_blank=True,
                          error="Écris une température en °C, par exemple 3 ou -18.", showErrorMessage=True)
    ws.add_data_validation(dv_t)
    derniere = L1 + NB_LIGNES - 1
    for k in range(NB_LIGNES):
        r = L1 + k
        jour = k // 2 + 1
        ecrire(ws, f"A{r}", f"=IF({jour}<=DAY(EOMONTH(DATE({an},{m + 1},1),0)),DATE({an},{m + 1},{jour}),\"\")",
               10, align="center", bord=True, fmt="[$-40C]ddd dd/mm")
        ecrire(ws, f"B{r}", f'=IF(A{r}="","","{"Ouverture" if k % 2 == 0 else "Fermeture"}")', 10, bord=True)
        case_a_remplir(ws[f"C{r}"])
        for col in COLS_T:
            case_a_remplir(ws[f"{col}{r}"], "0.0")
            dv_t.add(f"{col}{r}")
        case_a_remplir(ws[f"{COL_ACTION}{r}"], align="left")
        ecrire(ws, f"{COL_CTRL}{r}", formule_controle(r), 10, bord=True, align="center")
        if k % 2 == 1:
            for col in "ABCDEFGHIJKLM":
                ws[f"{col}{r}"].border = Border(left=fin, right=fin, top=fin, bottom=Side(style="medium", color=GRIS))
    regles_couleur(ws, derniere)
    mise_en_page(ws, lignes_titre=f"{L_NOM}:{L_LIM}")
    proteger(ws)


def feuille_refroidissement(wb, exemple=False):
    ws = wb.create_sheet("Exemple refroidissement" if exemple else "Refroidissement")
    ws.sheet_view.showGridLines = False
    cols = [("A", "Date", 12), ("B", "Produit cuit", 26), ("C", "Heure de début", 11), ("D", "T° au début (°C)", 11),
            ("E", "Heure de fin", 11), ("F", "T° à la fin (°C)", 11), ("G", "Durée", 10), ("H", "Résultat", 22),
            ("I", "Ce que j'ai fait (si problème)", 34), ("J", "Initiales", 9)]
    for col, _, w in cols:
        ws.column_dimensions[col].width = w
    ecrire(ws, "A1", ("EXEMPLE · " if exemple else "") + "Refroidissement des produits cuits à l'avance", 16, True)
    ecrire(ws, "A2", "Règle : le produit doit descendre SOUS 10 °C à cœur en MOINS DE 2 HEURES. "
           "Note la température au début et à la fin.", 10, couleur=GRIS)
    for col, t, _ in cols:
        ecrire(ws, f"{col}4", t, 10, True, BLANC, ENCRE, "center", wrap=True)
    ws.row_dimensions[4].height = 32
    dv_t = DataValidation(type="decimal", operator="between", formula1="-40", formula2="120", allow_blank=True,
                          error="Écris une température en °C.", showErrorMessage=True)
    dv_h = DataValidation(type="time", operator="between", formula1="0", formula2="0.999988", allow_blank=True,
                          error="Écris une heure, par exemple 14:30.", showErrorMessage=True)
    ws.add_data_validation(dv_t); ws.add_data_validation(dv_h)
    for r in range(5, 45):
        for col, fmt in [("A", "dd/mm/yyyy"), ("B", None), ("C", "hh:mm"), ("D", "0.0"), ("E", "hh:mm"),
                         ("F", "0.0"), ("I", None), ("J", None)]:
            case_a_remplir(ws[f"{col}{r}"], fmt, "left" if col in "BI" else "center")
        dv_t.add(f"D{r}"); dv_t.add(f"F{r}"); dv_h.add(f"C{r}"); dv_h.add(f"E{r}")
        ecrire(ws, f"G{r}", f'=IF(OR(C{r}="",E{r}=""),"",MOD(E{r}-C{r},1))', 10, align="center", bord=True, fmt="h:mm")
        ecrire(ws, f"H{r}", f'=IF(OR(G{r}="",F{r}=""),"",IF(AND(F{r}<10,G{r}<=TIME(2,0,0)),"OK",'
               f'IF(F{r}>=10,"⚠ Pas assez froid","⚠ Trop lent (plus de 2 h)")))', 10, align="center", bord=True)
    ws.conditional_formatting.add("H5:H44", FormulaRule(formula=['LEFT(H5,1)="⚠"'], fill=fond(CORAIL_CLAIR),
                                                        font=police(10, True, "C0392B")))
    ws.conditional_formatting.add("H5:H44", FormulaRule(formula=['H5="OK"'], fill=fond(VERT_CLAIR)))
    ws.freeze_panes = "A5"
    mise_en_page(ws, lignes_titre="4:4")
    if exemple:
        donnees = [
            (date(2027, 3, 2), "Riz cuit (bac de 5 kg)", time(14, 0), 70, time(15, 30), 8, "", "KB"),
            (date(2027, 3, 2), "Sauce tomate maison", time(15, 0), 80, time(17, 20), 9, "Sauce jetée. Je la répartis dans des bacs plus plats.", "KB"),
            (date(2027, 3, 4), "Poulet cuit pour wraps", time(11, 0), 75, time(12, 40), 12, "Remis en cellule froide, puis jeté : pas sous 10 °C à temps.", "SM"),
            (date(2027, 3, 5), "Riz cuit (bac de 5 kg)", time(14, 10), 72, time(15, 50), 7, "", "KB"),
        ]
        for i, ligne_d in enumerate(donnees):
            r = 5 + i
            for col, v in zip("ABCDEFIJ", ligne_d):
                ws[f"{col}{r}"].value = v if v != "" else None
    proteger(ws)


def feuille_exemple(wb):
    ws = wb.create_sheet("Exemple rempli")
    noms = ["Frigo comptoir (sauces)", "Frigo viandes (steaks)", "Congélateur"]
    lims = [3, 2, -18]
    entetes_mois(ws, "EXEMPLE · Relevés de températures · mars 2027",
                 lambda i: noms[i] if i < len(noms) else "(libre)",
                 lambda i: lims[i] if i < len(lims) else "")
    ecrire(ws, "A2", "Exemple inventé (snack « Chez Karim ») pour te montrer comment remplir. "
           "Regarde le 3 mars : une case rouge, et l'action notée.", 10, couleur=GRIS, italique=True)
    jours = [
        (date(2027, 3, 1), [(2.5, 1.5, -19), (2.8, 1.8, -19)], ["", ""], "KB"),
        (date(2027, 3, 2), [(2.4, 1.6, -20), (2.9, 1.9, -19)], ["", ""], "KB"),
        (date(2027, 3, 3), [(2.6, 1.7, -19), (5.1, 4.2, -19)],
         ["", "Rush du soir, porte ouverte. Vérifié avec 2e thermomètre : 5 °C. Steaks mis dans l'autre frigo, "
              "réparateur appelé. 22 h : 2 °C."], "SM"),
        (date(2027, 3, 4), [(2.3, 1.4, -19), (2.7, 1.9, -18)], ["", ""], "KB"),
        (date(2027, 3, 5), [(2.5, 1.5, -20), (2.9, 1.8, -19)], ["", ""], "SM"),
    ]
    r = L1
    for d, mesures, actions, ini in jours:
        for k, (m, act) in enumerate(zip(mesures, actions)):
            ecrire(ws, f"A{r}", d, 10, align="center", bord=True, fmt="[$-40C]ddd dd/mm")
            ecrire(ws, f"B{r}", "Ouverture" if k == 0 else "Fermeture", 10, bord=True)
            case_a_remplir(ws[f"C{r}"]); ws[f"C{r}"].value = ini
            for col, v in zip(COLS_T, m):
                case_a_remplir(ws[f"{col}{r}"], "0.0"); ws[f"{col}{r}"].value = v
            for col in COLS_T[len(m):]:
                case_a_remplir(ws[f"{col}{r}"], "0.0")
            case_a_remplir(ws[f"{COL_ACTION}{r}"], align="left"); ws[f"{COL_ACTION}{r}"].value = act or None
            ecrire(ws, f"{COL_CTRL}{r}", formule_controle(r), 10, bord=True, align="center")
            r += 1
    ws.row_dimensions[L1 + 5].height = 62
    regles_couleur(ws, r - 1)
    mise_en_page(ws, lignes_titre=f"{L_NOM}:{L_LIM}")
    proteger(ws)


def main():
    wb = Workbook()
    feuille_mode_emploi(wb)
    plage_lib, plage_lim = feuille_limites(wb)
    feuille_frigos(wb, plage_lib, plage_lim)
    for m in range(12):
        feuille_mois(wb, m)
    feuille_refroidissement(wb)
    feuille_exemple(wb)
    feuille_refroidissement(wb, exemple=True)
    # ordre : mode d'emploi, mes frigos, exemples, limites, mois, refroidissement
    ordre = ["Mode d'emploi", "Mes frigos", "Exemple rempli", "Exemple refroidissement", "Limites officielles"] + MOIS + ["Refroidissement"]
    wb._sheets = [wb[n] for n in ordre]
    for n, coul in [("Mode d'emploi", JAUNE), ("Mes frigos", JAUNE), ("Exemple rempli", VERT),
                    ("Exemple refroidissement", VERT), ("Limites officielles", GRIS)]:
        wb[n].sheet_properties.tabColor = coul
    wb.active = 0
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    wb.save(SORTIE)
    print(SORTIE)


if __name__ == "__main__":
    main()
