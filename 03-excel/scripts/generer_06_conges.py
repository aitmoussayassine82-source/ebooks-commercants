"""Fichier 6 du pack Snack : suivi des congés payés.

Sources (voir 01-sources/sources-officielles.md) :
- S12 : 2,5 jours ouvrables par mois de travail effectif (30 max), période de référence 1er juin - 31 mai
        (sauf accord), période de prise incluant 1er mai - 31 octobre, 24 jours ouvrables d'affilée max,
        période de prise communiquée 2 mois avant
- S34 : ordre des départs communiqué 1 mois avant ; temps partiel : mêmes droits
- S38 : jours de fractionnement (IDCC 1501), sous conditions
- S41 : jours fériés (fiche F2405). 2026 lu sur la fiche ; 2027 et 2028 calculés avec les mêmes règles
        (dates de Pâques), et 2026 calculé de la même façon redonne bien les dates de la fiche.
"""
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from commun import *  # noqa

SORTIE = Path(__file__).resolve().parents[1] / "sortie" / "snack" / "06-suivi-conges.xlsx"
NB_SAL = 5
NB_CONGES = 60

FERIES = []
for an, paques_lundi, ascension, pentecote in [(2026, (4, 6), (5, 14), (5, 25)), (2027, (3, 29), (5, 6), (5, 17)),
                                                (2028, (4, 17), (5, 25), (6, 5))]:
    FERIES += [(date(an, 1, 1), "Jour de l'An"), (date(an, *paques_lundi), "Lundi de Pâques"),
               (date(an, 5, 1), "Fête du travail"), (date(an, 5, 8), "Victoire 1945"),
               (date(an, *ascension), "Ascension"), (date(an, *pentecote), "Lundi de Pentecôte"),
               (date(an, 7, 14), "Fête nationale"), (date(an, 8, 15), "Assomption"),
               (date(an, 11, 1), "Toussaint"), (date(an, 11, 11), "Armistice 1918"), (date(an, 12, 25), "Noël")]
FERIES.sort()
PLAGE_FERIES = "'Jours fériés'!$B$6:$B$45"

ORION = ("Les congés pris se reportent sur la fiche de paie. Avec Orion, tu fais les fiches de paie et tu déclares "
         "(DSN, URSSAF), avec un calendrier et des alertes. 29,99 € HT/mois, 7 jours d'essai gratuit.")


def mode(wb):
    mode_emploi(wb, "Suivi des congés payés", 6, [
        ("À quoi sert ce fichier ?", [
            "À savoir, pour chaque salarié, combien de jours de congés il a gagnés, combien il en a pris et combien "
            "il lui en reste. Le fichier compte les jours ouvrables tout seul et te donne les dates à respecter "
            "pour prévenir tes salariés.",
        ]),
        ("Comment le remplir", [
            "1. Onglet « Compteurs » : vérifie le début de la période de référence (1er juin, sauf accord), "
            "puis écris le nom et la date d'entrée de chaque salarié, et les jours restants de l'an passé s'il y en a.",
            "2. Onglet « Congés pris » : une ligne par congé (salarié, du, au). Le fichier compte les jours ouvrables "
            "et te dit avant quelle date tu dois avoir prévenu le salarié.",
            "3. Onglet « Jours fériés » : la liste 2026-2028 est prête. Ajoute les jours propres à ta région "
            "(Alsace-Moselle) ou à ton entreprise s'il y en a.",
            ("Les cases à remplir sont en jaune clair. Regarde les onglets « Exemple ».", {"italique": True, "couleur": GRIS}),
        ]),
        ("La règle officielle, en clair", [
            "• Chaque salarié gagne 2,5 jours ouvrables par mois de travail effectif, soit 30 jours (5 semaines) par an. "
            "Temps partiel : mêmes droits.",
            "• Jours ouvrables = tous les jours sauf le dimanche et les jours fériés chômés. Une semaine de congé = 6 jours ouvrables.",
            "• On gagne les congés du 1er juin au 31 mai (sauf accord d'entreprise ou de branche).",
            "• La période où l'on prend les congés comprend toujours le 1er mai au 31 octobre. "
            "Elle est communiquée aux salariés au moins 2 mois avant son début.",
            "• L'ordre des départs est communiqué à chaque salarié au moins 1 mois avant son départ.",
            "• Pas plus de 24 jours ouvrables de suite (4 semaines).",
            "• Restauration rapide (IDCC 1501) : jours de fractionnement. Si tu refuses que le salarié prenne tout son congé "
            "principal entre le 1er mai et le 31 octobre, et qu'il en prend une partie entre le 1er novembre et le 30 avril : "
            "1 jour en plus (3 à 5 jours pris), 2 jours en plus (6 jours ou plus). Au moins 12 jours de suite entre mai et "
            "octobre. La 5e semaine ne compte pas. Le fichier te montre les jours pris en hiver : à toi de vérifier les conditions.",
            ("Le calcul des jours gagnés compte les mois depuis l'entrée. Arrêt maladie, congé sans solde, entrée en cours "
             "de mois : corrige avec la colonne « Correction » et vérifie avec ton comptable.", {"italique": True, "couleur": GRIS}),
        ]),
    ], [
        ("Congés payés du salarié, fiche F2258 (entreprendre.service-public.gouv.fr)", "https://entreprendre.service-public.gouv.fr/vosdroits/F2258"),
        ("Restauration rapide (IDCC 1501) : jours de fractionnement (Code du travail numérique)", "https://code.travail.gouv.fr/contribution/1501-conges-payes-les-jours-supplementaires-pour-fractionnement"),
        ("Jours fériés et ponts dans le secteur privé, fiche F2405 (service-public.gouv.fr)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2405"),
    ], orion=(ORION, "06-conges"))


def feuille_feries(wb):
    ws = wb.create_sheet("Jours fériés")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "B2", "Jours fériés (fêtes légales)", 16, True)
    ecrire(ws, "B3", "2026 : fiche F2405 (vérifiée le 01/01/2026). 2027-2028 : calculés avec les mêmes règles. "
           "Alsace-Moselle : ajoute le Vendredi saint (selon la commune) et le 26 décembre.", 9, couleur=GRIS, wrap=True)
    ws.merge_cells("B3:D3"); ws.row_dimensions[3].height = 36
    entete_tableau(ws, 5, [("A", "", 3), ("B", "Date", 16), ("C", "Fête", 28), ("D", "Jour", 14)])
    ws["A5"].fill = fond(BLANC)
    for i in range(40):
        r = 6 + i
        case_a_remplir(ws[f"B{r}"], "dd/mm/yyyy"); case_a_remplir(ws[f"C{r}"], align="left")
        ecrire(ws, f"D{r}", f'=IF(B{r}="","",CHOOSE(WEEKDAY(B{r},2),"lundi","mardi","mercredi","jeudi","vendredi","samedi","dimanche"))', 10, align="center", bord=True)
        if i < len(FERIES):
            ws[f"B{r}"].value, ws[f"C{r}"].value = FERIES[i]
    mise_en_page(ws, paysage=False)
    proteger(ws)


def feuille_compteurs(wb, exemple=False):
    ws = wb.create_sheet("Exemple compteurs" if exemple else "Compteurs")
    pris = "'Exemple congés pris'" if exemple else "'Congés pris'"
    ws.sheet_view.showGridLines = False
    ecrire(ws, "A1", ("EXEMPLE · " if exemple else "") + "Compteurs de congés", 16, True)
    ecrire(ws, "A3", "Début de la période de référence :", 10, True)
    for c in ("D3:E3", "D4:E4", "D5:E5"):
        ws.merge_cells(c)
    case_a_remplir(ws["D3"], "dd/mm/yyyy"); ws["D3"].value = date(2026, 6, 1)
    ecrire(ws, "F3", f'=IF(D3="","","→ fin le "&{date_texte("EDATE(D3,12)-1")})', 10)
    ecrire(ws, "A4", "Calcul à la date du :", 10, True)
    ecrire(ws, "D4", date(2027, 3, 1) if exemple else "=TODAY()", 10, True, fmt="dd/mm/yyyy", align="center")
    ecrire(ws, "A5", "Début de la période de prise :", 10, True)
    case_a_remplir(ws["D5"], "dd/mm/yyyy"); ws["D5"].value = date(2027, 5, 1)
    ecrire(ws, "F5", f'=IF(D5="","","→ à communiquer à tes salariés au plus tard le "&{date_texte("EDATE(D5,-2)")})', 10, True)
    cols = [("A", "Salarié", 24), ("B", "Date d'entrée", 12), ("C", "Restant de l'an passé (jours)", 11),
            ("D", "Mois comptés", 9), ("E", "Jours gagnés", 9), ("F", "Correction (+/−)", 10),
            ("G", "Fractionnement accordé", 11), ("H", "Jours pris", 9), ("I", "Jours restants", 10),
            ("J", "Congés posés à venir", 10), ("K", "Solde prévu à la fin de la période", 11),
            ("L", "Pris du 1/11 au 30/04", 10), ("M", "Fractionnement possible ?", 28)]
    entete_tableau(ws, 7, cols, 56)
    deb, fin, auj = "$D$3", "EDATE($D$3,12)-1", "$D$4"
    plage = lambda col: f"{pris}!{col}$6:{col}${5 + NB_CONGES}"
    for k in range(NB_SAL):
        r = 8 + k
        case_a_remplir(ws[f"A{r}"], align="left"); case_a_remplir(ws[f"B{r}"], "dd/mm/yyyy")
        case_a_remplir(ws[f"C{r}"], "0.#"); case_a_remplir(ws[f"F{r}"], "0.#"); case_a_remplir(ws[f"G{r}"], "0")
        dpt = f"MAX(B{r},{deb})"
        arr = f"MIN({auj},{fin})"
        ecrire(ws, f"D{r}", f'=IF(OR(A{r}="",B{r}="",{deb}=""),"",IF({dpt}>{arr},0,DATEDIF({dpt},{arr}+1,"m")))',
               10, align="center", bord=True)
        ecrire(ws, f"E{r}", f'=IF(D{r}="","",MIN(30,D{r}*2.5))', 10, True, align="center", bord=True, fmt="0.#")
        ecrire(ws, f"H{r}", f'=IF(A{r}="","",SUMIFS({plage("E")},{plage("A")},A{r},{plage("B")},">="&{deb},'
                            f'{plage("B")},"<="&{auj}))', 10, align="center", bord=True, fmt="0.#")
        ecrire(ws, f"I{r}", f'=IF(A{r}="","",N(C{r})+N(E{r})+N(F{r})+N(G{r})-N(H{r}))', 12, True, align="center",
               bord=True, fmt="0.#", fond_c=JAUNE)
        ecrire(ws, f"J{r}", f'=IF(A{r}="","",SUMIFS({plage("E")},{plage("A")},A{r},{plage("B")},">"&{auj}))',
               10, align="center", bord=True, fmt="0.#")
        gagnes_fin = f'IF({dpt}>{fin},0,MIN(30,DATEDIF({dpt},{fin}+1,"m")*2.5))'
        ecrire(ws, f"K{r}", f'=IF(OR(A{r}="",B{r}=""),"",N(C{r})+{gagnes_fin}+N(F{r})+N(G{r})-N(H{r})-N(J{r}))',
               10, align="center", bord=True, fmt="0.#")
        ecrire(ws, f"L{r}", f'=IF(A{r}="","",SUMIFS({plage("F")},{plage("A")},A{r},{plage("B")},">="&{deb}))',
               10, align="center", bord=True, fmt="0.#")
        ecrire(ws, f"M{r}", f'=IF(OR(A{r}="",N(L{r})<3),"",IF(L{r}>=6,"Jusqu\'à 2 jours","Jusqu\'à 1 jour")&'
                            f'" : vérifie les conditions (voir mode d\'emploi)")', 9, bord=True, wrap=True)
        ws.row_dimensions[r].height = 26
    ecrire(ws, "A14", "Jours restants = restant de l'an passé + jours gagnés depuis le début de la période + correction "
           "+ fractionnement − jours pris (congés déjà commencés). Solde prévu = ce qui restera le dernier jour de la période, "
           "si tous les congés posés sont pris (et sans absence).",
           9, couleur=GRIS, italique=True)
    ws.conditional_formatting.add("I8:I12", __import__("openpyxl.formatting.rule", fromlist=["FormulaRule"]).FormulaRule(
        formula=['AND(ISNUMBER(I8),I8<0)'], fill=fond(CORAIL), font=police(12, True, BLANC)))
    if exemple:
        ecrire(ws, "A2", "Exemple inventé (snack « Chez Karim »), calcul fixé au 01/03/2027.", 10, couleur=GRIS, italique=True)
        for k, d in enumerate([("Sofia M. (exemple)", date(2026, 9, 1), 0), ("Lucas D. (exemple)", date(2026, 6, 15), 0)]):
            for col, v in zip("ABC", d):
                ws[f"{col}{8 + k}"].value = v
    mise_en_page(ws, paysage=True)
    proteger(ws)


def feuille_pris(wb, exemple=False):
    ws = wb.create_sheet("Exemple congés pris" if exemple else "Congés pris")
    cpt = "'Exemple compteurs'" if exemple else "Compteurs"
    ws.sheet_view.showGridLines = False
    ecrire(ws, "A1", ("EXEMPLE · " if exemple else "") + "Congés pris et à venir", 16, True)
    ecrire(ws, "A2", "Une ligne par congé. Les jours ouvrables se comptent tout seuls (dimanches et jours fériés exclus).",
           10, couleur=GRIS)
    cols = [("A", "Salarié (liste)", 24), ("B", "Du", 12), ("C", "Au (dernier jour de congé)", 12),
            ("D", "Prévenu le", 12), ("E", "Jours ouvrables", 10), ("F", "Dont du 1/11 au 30/04", 11),
            ("G", "À prévenir au plus tard le", 13), ("H", "Contrôle", 36)]
    entete_tableau(ws, 5, cols, 44)
    dv_s = DataValidation(type="list", formula1=f"{cpt}!$A$8:$A$12", allow_blank=True, showErrorMessage=False)
    dv_d = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True,
                          error="Écris une date, par exemple 05/07/2027.", showErrorMessage=True)
    ws.add_data_validation(dv_s); ws.add_data_validation(dv_d)
    F = PLAGE_FERIES

    def ouvrables(d1, d2):
        # jours du lundi au vendredi hors fériés + samedis − samedis fériés
        return (f"NETWORKDAYS({d1},{d2},{F})+INT((WEEKDAY({d1}-7)+{d2}-{d1})/7)"
                f"-SUMPRODUCT(({F}>={d1})*({F}<={d2})*(WEEKDAY({F},2)=6))")

    for i in range(NB_CONGES):
        r = 6 + i
        case_a_remplir(ws[f"A{r}"], align="left")
        for col in "BCD":
            case_a_remplir(ws[f"{col}{r}"], "dd/mm/yyyy")
        dv_s.add(f"A{r}"); dv_d.add(f"B{r}:D{r}")
        ok = f'OR(B{r}="",C{r}="")'
        ecrire(ws, f"E{r}", f'=IF({ok},"",IF(C{r}<B{r},0,{ouvrables(f"B{r}", f"C{r}")}))', 11, True, align="center", bord=True)
        # partie en hiver : de max(du, 1er nov) à min(au, 30 avril), sur les deux hivers possibles
        hiver = []
        for a in ("YEAR(B{r})-1", "YEAR(B{r})"):
            d1 = f"MAX(B{r},DATE({a},11,1))".format(r=r)
            d2 = f"MIN(C{r},DATE({a}+1,4,30))".format(r=r)
            hiver.append(f"IF({d1}>{d2},0,{ouvrables(d1, d2)})")
        ecrire(ws, f"F{r}", f'=IF({ok},"",IF(C{r}<B{r},0,{"+".join(hiver)}))', 10, align="center", bord=True)
        ecrire(ws, f"G{r}", f'=IF(B{r}="","",EDATE(B{r},-1))', 10, align="center", bord=True, fmt="dd/mm/yyyy")
        ecrire(ws, f"I{r}", f'=IF({ok},"",IF(C{r}<B{r},"⚠ Dates inversées",TRIM('
                            f'IF(E{r}>24,"⚠ Plus de 24 jours de suite. ","")'
                            f'&IF(AND(D{r}<>"",D{r}>G{r}),"⚠ Prévenu moins d\'1 mois avant. ","")'
                            f'&IF(AND(D{r}="",{cpt}!$D$4>G{r}),"⚠ Date pour prévenir dépassée. ",""))))')
        ecrire(ws, f"H{r}", f'=IF({ok},"",IF(I{r}="","OK",I{r}))', 9, bord=True, wrap=True)
    ws.column_dimensions["I"].hidden = True
    regle_alerte(ws, f"H6:H{5 + NB_CONGES}", "H6")
    ws.freeze_panes = "B6"
    mise_en_page(ws, paysage=True, lignes_titre="5:5")
    if exemple:
        ecrire(ws, "A2", "Exemple inventé. Noël : le 25/12 n'est pas compté. Lucas en février : prévenu trop tard, et jours pris en hiver.",
               10, couleur=GRIS, italique=True)
        for i, d in enumerate([("Sofia M. (exemple)", date(2026, 12, 21), date(2026, 12, 26), date(2026, 11, 10)),
                               ("Lucas D. (exemple)", date(2027, 2, 15), date(2027, 2, 20), date(2027, 1, 25)),
                               ("Sofia M. (exemple)", date(2027, 7, 5), date(2027, 7, 24), None),
                               ("Lucas D. (exemple)", date(2027, 8, 2), date(2027, 8, 21), None)]):
            for col, v in zip("ABCD", d):
                ws[f"{col}{6 + i}"].value = v
    proteger(ws)


def main():
    wb = Workbook()
    mode(wb)
    feuille_feries(wb)
    feuille_compteurs(wb)
    feuille_pris(wb)
    feuille_compteurs(wb, exemple=True)
    feuille_pris(wb, exemple=True)
    finir(wb, SORTIE, ["Mode d'emploi", "Compteurs", "Congés pris", "Exemple compteurs", "Exemple congés pris", "Jours fériés"],
          {"Mode d'emploi": JAUNE, "Compteurs": JAUNE, "Congés pris": JAUNE, "Exemple compteurs": VERT,
           "Exemple congés pris": VERT, "Jours fériés": GRIS})


if __name__ == "__main__":
    main()
