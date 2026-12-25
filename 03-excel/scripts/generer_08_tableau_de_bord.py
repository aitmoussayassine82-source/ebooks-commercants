"""Fichier 8 du pack Snack : tableau de bord.

Sources (voir 01-sources/sources-officielles.md) :
- H4, H22, H32 : niveaux Alim'confiance et suites d'un contrôle
- H5, H6, H23 : formation hygiène (au moins une personne formée dans l'effectif, pas de date de validité,
                dispense par diplôme ou 3 ans d'expérience)
- H25 : attestations de formation, contrat et bons d'intervention nuisibles gardés 3 ans
- H31 : nuisibles (plan écrit, prestataire recommandé)
- D2, D9, D10 : document unique (mise à jour), trousse de secours, extincteurs
- S2 : DPAE avant la prise de poste, au plus tôt 8 jours avant
- S4 : registre unique du personnel
- S5 : informations au salarié (7e jour calendaire, puis 1 mois)
- S7, S8, S30 : visite d'information et de prévention (3 mois ; avant pour nuit et moins de 18 ans ; 2 mois apprenti)
- S9 : affichages obligatoires
- S11, S40 : mutuelle (adhésion ou dispense)
- S18, S25 : SMIC et convention 1501
- S19, S32 : DSN chaque mois, au plus tard le 15 du mois suivant
"""
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from commun import *  # noqa

SORTIE = Path(__file__).resolve().parents[1] / "sortie" / "snack" / "08-tableau-de-bord.xlsx"
AUJ = "'Résumé'!$C$4"
NIVEAUX = ["Très satisfaisant", "Satisfaisant", "À améliorer", "À corriger de manière urgente"]
CAS_VIP = ["Cas général", "Moins de 18 ans", "Travailleur de nuit", "Apprenti majeur"]
FICHIERS = ["01 Relevés de températures", "02 Plan de nettoyage", "03 Traçabilité et réception",
            "04 Tableau des allergènes", "05 Planning et heures", "06 Suivi des congés", "07 Document unique"]
ORION = ("DPAE, contrats, fiches de paie, DSN : avec Orion, tout est au même endroit, avec un calendrier et des alertes. "
         "29,99 € HT/mois, 7 jours d'essai gratuit.")


def dv_date(ws, plage):
    dv = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True,
                        error="Écris une date, par exemple 05/03/2027.", showErrorMessage=True)
    ws.add_data_validation(dv); dv.add(plage)


def dv_liste(ws, valeurs, plage, strict=True):
    dv = DataValidation(type="list", formula1='"' + ",".join(valeurs) + '"', allow_blank=True,
                        showErrorMessage=strict, error="Choisis dans la liste.")
    ws.add_data_validation(dv); dv.add(plage)


def titre(ws, t, sous_titre, exemple=False):
    ws.sheet_view.showGridLines = False
    ecrire(ws, "A1", ("EXEMPLE · " if exemple else "") + t, 16, True)
    ecrire(ws, "A2", sous_titre, 10, couleur=GRIS, italique=exemple)


def mode(wb):
    mode_emploi(wb, "Tableau de bord du snack", 8, [
        ("À quoi sert ce fichier ?", [
            "C'est ton rendez-vous de 15 minutes, chaque mois. Il rassemble ce qui a une date : contrôles d'hygiène, "
            "formation, nuisibles, extincteurs, document unique, embauche, paie et DSN. Une case rouge = une chose à faire.",
        ]),
        ("Comment l'utiliser", [
            "1. Onglet « Mon entreprise » : une fois pour toutes (nom, code NAF, convention collective…).",
            "2. Remplis les onglets qui te concernent : Contrôles, Formation hygiène, Vérifications, Embauche, Registre, "
            "Affichages, Paie.",
            "3. Chaque mois, ouvre l'onglet « Résumé ». Il te montre ce qui est en retard. En bas, fais le point sur tes "
            "7 autres fichiers : note le nombre d'alertes que tu y vois et la date.",
            ("Les cases à remplir sont en jaune clair. Regarde l'onglet « Exemple embauche ».", {"italique": True, "couleur": GRIS}),
        ]),
        ("Les délais officiels utilisés", [
            "• DPAE : avant l'arrivée du salarié, et au plus tôt 8 jours avant.",
            "• Informations écrites au salarié : au plus tard le 7e jour calendaire (identité, poste, salaire, durée du travail…), "
            "puis au plus tard 1 mois après (formation, congés, convention collective, prévoyance…). Le fichier prend la date "
            "la plus prudente : remets-les le plus tôt possible.",
            "• Visite d'information et de prévention : dans les 3 mois après l'arrivée. Avant l'arrivée pour un salarié de "
            "moins de 18 ans ou un travailleur de nuit. Dans les 2 mois pour un apprenti majeur.",
            "• Mutuelle : obligatoire pour tous les salariés. Adhésion, ou dispense demandée par le salarié (garde le justificatif).",
            "• DSN : chaque mois dès la première paie, au plus tard le 15 du mois suivant (moins de 50 salariés).",
            "• Registre unique du personnel : dès le premier salarié, dans l'ordre des embauches.",
            "• Formation hygiène : au moins une personne formée dans ton équipe. Elle n'a pas de date de fin de validité.",
            "• Document unique : mis à jour à chaque changement important. Au moins une fois par an à partir de 11 salariés.",
            ("Pour les extincteurs, la trousse et les nuisibles, c'est toi qui écris la prochaine date (selon ton contrat "
             "ou ton prestataire) : le fichier te prévient quand elle approche.", {"italique": True, "couleur": GRIS}),
        ]),
    ], [
        ("Embaucher un salarié, fiche F23107 (entreprendre.service-public.gouv.fr)", "https://entreprendre.service-public.gouv.fr/vosdroits/F23107"),
        ("Registre unique du personnel, fiche F1784", "https://entreprendre.service-public.gouv.fr/vosdroits/F1784"),
        ("Visite d'information et de prévention (Code du travail numérique)", "https://code.travail.gouv.fr/fiche-service-public/medecine-au-travail-quest-ce-que-la-visite-dinformation-et-de-prevention-vip"),
        ("Mutuelle d'entreprise, fiche F33754", "https://entreprendre.service-public.gouv.fr/vosdroits/F33754"),
        ("DSN, fiche F34059", "https://entreprendre.service-public.gouv.fr/vosdroits/F34059"),
        ("Affichages obligatoires (Code du travail numérique)", "https://code.travail.gouv.fr/fiche-service-public/quelles-sont-les-obligations-daffichage-dans-une-entreprise"),
        ("Règles d'hygiène en restauration et formation, fiche F32189", "https://entreprendre.service-public.gouv.fr/vosdroits/F32189"),
        ("Résultats des contrôles d'hygiène (Alim'confiance)", "https://www.alim-confiance.gouv.fr/"),
    ], orion=(ORION, "08-tableau-de-bord"))


def feuille_entreprise(wb):
    ws = wb.create_sheet("Mon entreprise")
    titre(ws, "Mon entreprise", "À remplir une fois. Les montants changent : note quand tu les as vérifiés.")
    ws.column_dimensions["A"].width = 3; ws.column_dimensions["B"].width = 40; ws.column_dimensions["C"].width = 44
    ws.column_dimensions["D"].width = 30
    lignes = [("Nom du commerce", None), ("Adresse", None), ("SIRET", None), ("Code NAF (sur ton avis de situation INSEE)", None),
              ("Convention collective", "Restauration rapide (IDCC 1501)"), ("Nombre de salariés", None),
              ("SMIC horaire brut (au 01/12/2026)", 12.51), ("Montants vérifiés le", None), ("Prochaine vérification le", None)]
    for i, (lab, v) in enumerate(lignes):
        r = 4 + i
        ecrire(ws, f"B{r}", lab, 11, True, bord=True)
        case_a_remplir(ws[f"C{r}"], '0.00" €"' if "SMIC" in lab else ("dd/mm/yyyy" if "le" == lab[-2:] else None), "left")
        ws[f"C{r}"].value = v
    dv_date(ws, "C11:C12")
    ecrire(ws, "D12", f'=IF(C12="","⚠ Écris une date de vérification",IF(C12<{AUJ},"⚠ À revérifier",""))', 10, True, "C0392B")
    ecrire(ws, "B14", "Le SMIC et les salaires minimums de la convention changent souvent (au moins chaque année). "
           "Vérifie-les sur le Code du travail numérique avant chaque nouvelle embauche.", 9, couleur=GRIS, italique=True, wrap=True)
    ws.merge_cells("B14:D14"); ws.row_dimensions[14].height = 30
    lien(ws, "B15", "Salaire minimum en restauration rapide (Code du travail numérique)",
         "https://code.travail.gouv.fr/contribution/1501-quel-est-le-salaire-minimum")
    mise_en_page(ws, paysage=False)
    proteger(ws)


def feuille_controles(wb):
    ws = wb.create_sheet("Contrôles")
    titre(ws, "Historique des contrôles d'hygiène", "Une ligne par remarque du contrôleur. Coche « Corrigé » quand c'est fait.")
    entete_tableau(ws, 4, [("A", "Date du contrôle", 12), ("B", "Service (DDPP…)", 14), ("C", "Niveau obtenu (liste)", 20),
                           ("D", "Remarque du contrôleur", 36), ("E", "Ce que j'ai fait", 36), ("F", "Fait le", 11),
                           ("G", "Corrigé ?", 9), ("H", "Contrôle", 16)], 36)
    for r in range(5, 45):
        for col in "ABCDEFG":
            case_a_remplir(ws[f"{col}{r}"], "dd/mm/yyyy" if col in "AF" else None, "left" if col in "DE" else "center")
        ecrire(ws, f"H{r}", f'=IF(D{r}="","",IF(G{r}="✓","OK","⚠ À corriger"))', 9, align="center", bord=True)
        ws.row_dimensions[r].height = 28
    dv_date(ws, "A5:A44"); dv_date(ws, "F5:F44")
    dv_liste(ws, NIVEAUX, "C5:C44"); dv_liste(ws, ["✓"], "G5:G44", False)
    regle_alerte(ws, "H5:H44", "H5")
    ecrire(ws, "A46", "Les résultats sont publics sur Alim'confiance. « À améliorer » : mise en demeure, puis nouveau contrôle.",
           9, couleur=GRIS, italique=True)
    ws.freeze_panes = "A5"
    mise_en_page(ws, lignes_titre="4:4")
    proteger(ws)


def feuille_formation(wb):
    ws = wb.create_sheet("Formation hygiène")
    titre(ws, "Formation hygiène", "Au moins une personne formée (ou dispensée) doit travailler dans ton snack.")
    ecrire(ws, "A3", "Personnes formées encore présentes :", 11, True)
    ecrire(ws, "E3", '=COUNTIFS(G6:G20,"Oui",B6:B20,"<>")', 12, True, align="center")
    ecrire(ws, "F3", '=IF(E3=0,"⚠ Plus personne de formé dans le snack","OK")', 11, True)
    entete_tableau(ws, 5, [("A", "Nom", 22), ("B", "Formation ou dispense (liste)", 26), ("C", "Date", 11),
                           ("D", "Organisme ou diplôme", 26), ("E", "Attestation rangée ?", 11),
                           ("F", "Remarque", 22), ("G", "Travaille encore ici ?", 11)], 36)
    for r in range(6, 21):
        for col in "ABCDEFG":
            case_a_remplir(ws[f"{col}{r}"], "dd/mm/yyyy" if col == "C" else None, "left" if col in "ADF" else "center")
    dv_liste(ws, ["Formation 14 h", "Dispense : diplôme", "Dispense : 3 ans d'expérience"], "B6:B20")
    dv_liste(ws, ["Oui", "Non"], "E6:E20"); dv_liste(ws, ["Oui", "Non"], "G6:G20"); dv_date(ws, "C6:C20")
    regle_alerte(ws, "F3", "F3")
    ecrire(ws, "A22", "Pas de date de fin de validité. Garde les attestations au moins 3 ans. L'organisme doit être autorisé "
           "(liste sur le site de la DRAAF de ta région).", 9, couleur=GRIS, italique=True)
    mise_en_page(ws, paysage=True)
    proteger(ws)


def feuille_verifs(wb):
    ws = wb.create_sheet("Vérifications")
    titre(ws, "Vérifications à date", "Écris la date de la dernière fois et la prochaine date prévue. Alerte 30 jours avant.")
    entete_tableau(ws, 4, [("A", "Quoi", 34), ("B", "Dernière fois", 12), ("C", "Prochaine date prévue", 12),
                           ("D", "Qui (prestataire, toi…)", 24), ("E", "Contrôle", 22), ("F", "Remarque", 34)], 36)
    quoi = ["Nuisibles : passage du prestataire", "Extincteurs : vérification", "Trousse de secours : contenu vérifié",
            "Document unique : dernière mise à jour", "EPI (gants, tabliers…) : état vérifié",
            "Hotte et extraction : entretien", "Plan de nettoyage : relu", "Autre :", "Autre :"]
    for i, q in enumerate(quoi):
        r = 5 + i
        if q.startswith("Autre"):
            case_a_remplir(ws[f"A{r}"], align="left"); ws[f"A{r}"].value = q
        else:
            ecrire(ws, f"A{r}", q, 10, True, bord=True)
        for col in "BCDF":
            case_a_remplir(ws[f"{col}{r}"], "dd/mm/yyyy" if col in "BC" else None, "left" if col in "DF" else "center")
        ecrire(ws, f"E{r}", f'=IF(C{r}="",IF(B{r}="","","⚠ Écris la prochaine date"),IF(C{r}<{AUJ},"⚠ Date dépassée",'
                            f'IF(C{r}-{AUJ}<=30,"⚠ Dans "&(C{r}-{AUJ})&" jours","OK")))', 9, align="center", bord=True)
        ws.row_dimensions[r].height = 24
    dv_date(ws, "B5:C13")
    regle_alerte(ws, "E5:E13", "E5")
    ecrire(ws, "A15", "Document unique : mets-le à jour à chaque changement important (et au moins une fois par an à partir "
           "de 11 salariés). Les actions en retard sont dans ton fichier 07.", 9, couleur=GRIS, italique=True)
    mise_en_page(ws, paysage=True)
    proteger(ws)


def feuille_embauche(wb, exemple=False):
    ws = wb.create_sheet("Exemple embauche" if exemple else "Embauche")
    auj = "$C$3" if exemple else AUJ
    titre(ws, "Embauche : les étapes de chaque salarié",
          "Exemple inventé (snack « Chez Karim »), calcul fixé au 20/03/2027." if exemple else
          "Une ligne par salarié. Les dates limites se calculent depuis la date d'arrivée.", exemple)
    if exemple:
        ecrire(ws, "A3", "Date d'aujourd'hui :", 10, True)
        ecrire(ws, "C3", date(2027, 3, 20), 10, True, fmt="dd/mm/yyyy")
    cols = [("A", "Salarié", 18), ("B", "Arrivée (1er jour)", 11), ("C", "Cas pour la visite (liste)", 15),
            ("D", "DPAE faite le", 11), ("E", "Infos (7e jour) remises le", 11), ("F", "Infos (1 mois) remises le", 11),
            ("G", "Visite : au plus tard le", 11), ("H", "Visite faite le", 11), ("I", "Mutuelle (liste)", 15),
            ("J", "1re DSN : au plus tard le", 11), ("K", "1re DSN envoyée le", 11), ("L", "Contrôle", 40), ("M", "", 2)]
    entete_tableau(ws, 5, cols, 46)
    ws.column_dimensions["M"].hidden = True
    for r in range(6, 21):
        for col in "ABCDEFHIK":
            case_a_remplir(ws[f"{col}{r}"], "dd/mm/yy" if col in "BDEFHK" else None, "left" if col == "A" else "center")
        ecrire(ws, f"G{r}", f'=IF(B{r}="","",IF(OR(C{r}="Moins de 18 ans",C{r}="Travailleur de nuit"),B{r},'
                            f'IF(C{r}="Apprenti majeur",EDATE(B{r},2),EDATE(B{r},3))))', 10, align="center", bord=True, fmt="dd/mm/yy")
        ecrire(ws, f"J{r}", f'=IF(B{r}="","",DATE(YEAR(B{r}),MONTH(B{r})+1,15))', 10, align="center", bord=True, fmt="dd/mm/yy")
        a = auj
        ecrire(ws, f"M{r}", f'=IF(B{r}="","",TRIM('
               f'IF(D{r}="",IF({a}>=B{r}-1,"⚠ DPAE à faire avant l\'arrivée. ",""),IF(D{r}>B{r},"⚠ DPAE faite après l\'arrivée. ",'
               f'IF(D{r}<B{r}-8,"⚠ DPAE faite plus de 8 jours avant. ","")))'
               f'&IF(AND(E{r}="",{a}>B{r}+5),"⚠ Infos du 7e jour à remettre. ","")'
               f'&IF(AND(F{r}="",{a}>EDATE(B{r},1)-5),"⚠ Infos du 1er mois à remettre. ","")'
               f'&IF(AND(H{r}="",{a}>G{r}-15),IF({a}>G{r},"⚠ Visite en retard (limite "&{date_texte(f"G{r}", False)}&"). ",'
               f'"⚠ Visite à faire avant le "&{date_texte(f"G{r}", False)}&". "),"")'
               f'&IF(AND(H{r}<>"",H{r}>G{r}),"⚠ Visite faite en retard. ","")'
               f'&IF(I{r}="","⚠ Mutuelle : adhésion ou dispense ? ","")'
               f'&IF(AND(K{r}="",{a}>J{r}-10),"⚠ 1re DSN avant le "&{date_texte(f"J{r}", False)}&". ","")'
               f'&IF(AND(K{r}<>"",K{r}>J{r}),"⚠ DSN envoyée en retard. ","")))')
        ecrire(ws, f"L{r}", f'=IF(B{r}="","",IF(M{r}="","OK",M{r}))', 9, bord=True, wrap=True)
        ws.row_dimensions[r].height = 40
    dv_liste(ws, CAS_VIP, "C6:C20")
    dv_liste(ws, ["Adhésion", "Dispense (justificatif rangé)"], "I6:I20")
    dv_date(ws, "B6:B20"); dv_date(ws, "D6:F20"); dv_date(ws, "H6:H20"); dv_date(ws, "K6:K20")
    regle_alerte(ws, "L6:L20", "L6")
    for col in "GJ":
        ws.conditional_formatting.add(f"{col}6:{col}20", FormulaRule(
            formula=[f'AND({col}6<>"",{"H" if col == "G" else "K"}6="",{auj}>{col}6)'], fill=fond(CORAIL), font=police(10, True, BLANC)))
    ws.freeze_panes = "B6"
    mise_en_page(ws, paysage=True, lignes_titre="5:5")
    if exemple:
        donnees = [("Sofia M. (exemple)", date(2027, 1, 4), "Cas général", date(2026, 12, 28), date(2027, 1, 4),
                    date(2027, 1, 29), date(2027, 2, 22), "Adhésion", date(2027, 2, 12)),
                   ("Lucas D. (exemple)", date(2027, 3, 8), "Moins de 18 ans", date(2027, 3, 5), date(2027, 3, 8),
                    None, None, None, None)]
        for i, d in enumerate(donnees):
            for col, v in zip("ABCDEFHIK", d):
                ws[f"{col}{6 + i}"].value = v
        ecrire(ws, "A22", "Lucas a 17 ans : sa visite devait avoir lieu avant son arrivée. Il manque aussi sa mutuelle.",
               10, couleur=GRIS, italique=True)
    proteger(ws)


def feuille_registre(wb):
    ws = wb.create_sheet("Registre du personnel")
    titre(ws, "Registre unique du personnel", "Obligatoire dès le 1er salarié (ou stagiaire). Une ligne par personne, "
          "dans l'ordre des embauches. Ne supprime jamais une ligne : note la date de sortie.")
    cols = [("A", "N°", 5), ("B", "Nom et prénom", 22), ("C", "Nationalité", 12), ("D", "Date de naissance", 11),
            ("E", "Sexe", 7), ("F", "Emploi", 16), ("G", "Qualification", 14), ("H", "Date d'entrée", 11),
            ("I", "Date de sortie", 11), ("J", "Contrat (CDI, CDD, temps partiel, apprenti, stagiaire…)", 22),
            ("K", "Salarié étranger : titre de travail (type et n°)", 22)]
    entete_tableau(ws, 4, cols, 46)
    for r in range(5, 35):
        ecrire(ws, f"A{r}", f'=IF(B{r}="","",ROW()-4)', 10, align="center", bord=True)
        for col in "BCDEFGHIJK":
            case_a_remplir(ws[f"{col}{r}"], "dd/mm/yyyy" if col in "DHI" else None, "left" if col in "BFGJK" else "center")
    dv_date(ws, "D5:D34"); dv_date(ws, "H5:I34")
    ecrire(ws, "A36", "Aucun format imposé : ce tableau imprimé ou un logiciel conviennent. Vérifie la liste complète des "
           "mentions sur la fiche F1784.", 9, couleur=GRIS, italique=True)
    ws.freeze_panes = "C5"
    mise_en_page(ws, paysage=True, lignes_titre="4:4")
    proteger(ws)


AFFICHAGES = ["Adresse et téléphone de l'inspection du travail", "Coordonnées du médecin du travail (service de santé au travail)",
              "Numéros des secours (pompiers, SAMU)", "Service contre les discriminations : 09 69 39 00 00",
              "Consignes incendie et de premiers secours", "Horaires collectifs et repos",
              "Panneau « espace sans tabac » et interdiction de vapoter", "Comment consulter le document unique",
              "Convention collective applicable (par tout moyen)", "Égalité salariale femmes-hommes (par tout moyen)",
              "Harcèlement moral et sexuel (par tout moyen)", "Lutte contre les discriminations (par tout moyen)",
              "Congés payés : période et ordre des départs (par tout moyen)"]


def feuille_affichages(wb):
    ws = wb.create_sheet("Affichages")
    titre(ws, "Affichages obligatoires (jusqu'à 10 salariés)",
          "« Par tout moyen » = affichage, intranet, mail, note remise… Les autres se mettent au mur.")
    entete_tableau(ws, 4, [("A", "", 3), ("B", "Affichage", 58), ("C", "En place ?", 11), ("D", "Mis à jour le", 12),
                           ("E", "Contrôle", 14)])
    ws["A4"].fill = fond(BLANC)
    for i, a in enumerate(AFFICHAGES):
        r = 5 + i
        ecrire(ws, f"B{r}", a, 10, bord=True, wrap=True)
        case_a_remplir(ws[f"C{r}"]); case_a_remplir(ws[f"D{r}"], "dd/mm/yyyy")
        ecrire(ws, f"E{r}", f'=IF(C{r}="Oui","OK","⚠ À faire")', 9, align="center", bord=True)
    n = 4 + len(AFFICHAGES)
    dv_liste(ws, ["Oui", "Non"], f"C5:C{n}"); dv_date(ws, f"D5:D{n}")
    regle_alerte(ws, f"E5:E{n}", "E5")
    ecrire(ws, f"B{n + 2}", "Source : fiche « Quelles sont les obligations d'affichage » (Code du travail numérique). "
           "Vérifie la liste à chaque nouvelle embauche.", 9, couleur=GRIS, italique=True)
    mise_en_page(ws, paysage=False)
    proteger(ws)
    return n


def feuille_paie(wb):
    ws = wb.create_sheet("Paie")
    titre(ws, "Paie et DSN, mois par mois", "La DSN se fait chaque mois, au plus tard le 15 du mois suivant (moins de 50 salariés).")
    entete_tableau(ws, 4, [("A", "Mois de paie (1er jour)", 13), ("B", "Heures envoyées au comptable le", 13),
                           ("C", "Fiches de paie remises le", 13), ("D", "DSN : au plus tard le", 13),
                           ("E", "DSN envoyée le", 13), ("F", "Cotisations payées ?", 12), ("G", "Contrôle", 26)], 40)
    for r in range(5, 29):
        for col in "ABCEF":
            case_a_remplir(ws[f"{col}{r}"], "mmmm yyyy" if col == "A" else ("dd/mm/yyyy" if col in "BCE" else None))
        ecrire(ws, f"D{r}", f'=IF(A{r}="","",DATE(YEAR(A{r}),MONTH(A{r})+1,15))', 10, align="center", bord=True, fmt="dd/mm/yyyy")
        ecrire(ws, f"G{r}", f'=IF(A{r}="","",IF(E{r}="",IF({AUJ}>D{r},"⚠ DSN en retard",IF(D{r}-{AUJ}<=10,"⚠ DSN à faire","")),'
                            f'IF(E{r}>D{r},"⚠ DSN envoyée en retard","OK")))', 9, align="center", bord=True)
    dv_date(ws, "A5:C28"); dv_date(ws, "E5:E28"); dv_liste(ws, ["Oui", "Non"], "F5:F28")
    regle_alerte(ws, "G5:G28", "G5")
    ecrire(ws, "A30", "Mets une fiche de paie chaque mois, avec toutes les heures réellement faites. Les heures viennent du fichier 05.",
           9, couleur=GRIS, italique=True)
    mise_en_page(ws, paysage=True, lignes_titre="4:4")
    proteger(ws)


def feuille_resume(wb, n_aff):
    ws = wb.create_sheet("Résumé")
    titre(ws, "Résumé : ton rendez-vous de 15 minutes chaque mois", "Une case rouge = une chose à faire. Rien à remplir en haut.")
    ecrire(ws, "A4", "Date d'aujourd'hui :", 11, True)
    ecrire(ws, "C4", "=TODAY()", 11, True, fmt="dd/mm/yyyy")
    entete_tableau(ws, 6, [("A", "Thème", 30), ("B", "Où regarder", 22), ("C", "État", 40)])
    lignes = [
        ("Contrôles d'hygiène", "Contrôles", '=IF(COUNTIF(Contrôles!H5:H44,"⚠*")=0,"OK",COUNTIF(Contrôles!H5:H44,"⚠*")&" remarque(s) à corriger")'),
        ("Formation hygiène", "Formation hygiène", "='Formation hygiène'!F3"),
        ("Vérifications à date", "Vérifications", '=IF(COUNTIF(Vérifications!E5:E13,"⚠*")=0,"OK",COUNTIF(Vérifications!E5:E13,"⚠*")&" date(s) à surveiller")'),
        ("Embauche", "Embauche", '=IF(COUNTIF(Embauche!L6:L20,"⚠*")=0,"OK",COUNTIF(Embauche!L6:L20,"⚠*")&" salarié(s) avec une étape à faire")'),
        ("Affichages", "Affichages", f'=IF(COUNTIF(Affichages!E5:E{n_aff},"⚠*")=0,"OK",COUNTIF(Affichages!E5:E{n_aff},"⚠*")&" affichage(s) à faire")'),
        ("Paie et DSN", "Paie", '=IF(COUNTIF(Paie!G5:G28,"⚠*")=0,"OK",COUNTIF(Paie!G5:G28,"⚠*")&" mois à régler")'),
        ("Montants (SMIC, convention)", "Mon entreprise", "=IF('Mon entreprise'!D12=\"\",\"OK\",'Mon entreprise'!D12)"),
    ]
    for i, (t, o, f) in enumerate(lignes):
        r = 7 + i
        ecrire(ws, f"A{r}", t, 11, True, bord=True)
        ecrire(ws, f"B{r}", o, 10, couleur=GRIS, bord=True)
        ecrire(ws, f"C{r}", f, 11, True, bord=True)
        ws.row_dimensions[r].height = 22
    regle_alerte(ws, "C7:C13", "C7")
    ecrire(ws, "A16", "Le point sur tes 7 autres fichiers", 14, True, fond_c=JAUNE_CLAIR)
    ws.merge_cells("A16:D16")
    ecrire(ws, "A17", "Ouvre chaque fichier, regarde le nombre d'alertes en haut de l'onglet, et note-le ici avec la date.",
           10, couleur=GRIS)
    entete_tableau(ws, 18, [("A", "Fichier", 30), ("B", "Alertes vues", 22), ("C", "Vérifié le", 40), ("D", "Contrôle", 24)])
    for i, f in enumerate(FICHIERS):
        r = 19 + i
        ecrire(ws, f"A{r}", f, 10, True, bord=True)
        case_a_remplir(ws[f"B{r}"], "0"); case_a_remplir(ws[f"C{r}"], "dd/mm/yyyy")
        ecrire(ws, f"D{r}", f'=IF(C{r}="","⚠ Pas encore vérifié",IF($C$4-C{r}>31,"⚠ Plus d\'un mois",'
                            f'IF(N(B{r})>0,"⚠ "&B{r}&" alerte(s) à traiter","OK")))', 9, align="center", bord=True)
    dv_date(ws, "C19:C25")
    regle_alerte(ws, "D19:D25", "D19")
    mise_en_page(ws, paysage=False)
    proteger(ws)


def main():
    wb = Workbook()
    mode(wb)
    feuille_entreprise(wb)
    feuille_controles(wb)
    feuille_formation(wb)
    feuille_verifs(wb)
    feuille_embauche(wb)
    feuille_registre(wb)
    n_aff = feuille_affichages(wb)
    feuille_paie(wb)
    feuille_resume(wb, n_aff)
    feuille_embauche(wb, exemple=True)
    finir(wb, SORTIE, ["Mode d'emploi", "Résumé", "Mon entreprise", "Contrôles", "Formation hygiène", "Vérifications",
                       "Embauche", "Registre du personnel", "Affichages", "Paie", "Exemple embauche"],
          {"Mode d'emploi": JAUNE, "Résumé": CORAIL, "Exemple embauche": VERT})


if __name__ == "__main__":
    main()
