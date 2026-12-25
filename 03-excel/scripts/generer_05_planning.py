"""Fichier 5 du pack Snack : planning et heures.

Sources (voir 01-sources/sources-officielles.md) :
- S13 / S28 : 10 h par jour max, 48 h sur une semaine, repos quotidien 11 h, pause 20 min dès 6 h
- S14 : mineurs (16-18 ans) — repos quotidien 12 h, travail interdit entre 22 h et 6 h (sauf dérogations)
- S26 : heures sup IDCC 1501 — 36e à 43e heure +25 %, dès la 44e +50 %
- S43 / S44 : convention 1501 — repos de 12 h si fin après 22 h (minuit en région parisienne), 2 jours de repos par semaine,
  heures complémentaires : 33 % ou 20 % selon l'article de l'avenant n° 24, on alerte au-delà de 20 %
- S29 : décompte des heures — enregistrer chaque jour, récapituler chaque semaine
"""
import sys
from datetime import date, time
from pathlib import Path

from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from commun import *  # noqa

SORTIE = Path(__file__).resolve().parents[1] / "sortie" / "snack" / "05-planning-heures.xlsx"
NB_SAL = 5
NB_SEM = 5
BLOC = 11
B1 = 7
JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
CONTRATS = ["Temps plein", "Temps partiel"]

ORION = ("Tes heures sont prêtes ? Avec Orion, tu fais les fiches de paie et tu déclares (DSN, URSSAF), avec un "
         "calendrier et des alertes. Les heures supplémentaires et les contrats sont au même endroit. "
         "29,99 € HT/mois, 7 jours d'essai gratuit.")


def mode(wb):
    mode_emploi(wb, "Planning et heures", 5, [
        ("À quoi sert ce fichier ?", [
            "À noter les heures d'arrivée et de départ de chaque salarié. Le fichier calcule les heures du jour et de la "
            "semaine, les heures sup à +25 % et +50 %, et te signale une journée de plus de 10 h, une pause manquante "
            "ou un repos trop court.",
            "Il te sert aussi à préparer le planning type d'un temps partiel (à écrire dans son contrat) "
            "et à donner le total du mois à ton comptable.",
        ]),
        ("Comment le remplir", [
            "1. Onglet « Mes salariés » : nom, type de contrat, heures par semaine au contrat, moins de 18 ans ou non.",
            "2. Onglets « Semaine 1 » à « Semaine 5 » : écris la date du lundi, puis les heures de chaque jour. "
            "Coupure dans la journée (ex. midi et soir) ? Utilise « Arrivée 2 » et « Départ 2 ».",
            "3. Pause prise pendant un service (sans quitter le travail) ? Note sa durée en minutes : elle est retirée des heures.",
            "4. Onglet « Mois » : choisis le mois, le total se calcule pour chaque salarié.",
            ("Écris les heures avec deux points : 11:30, 15:00. Les cases à remplir sont en jaune clair. "
             "Regarde l'onglet « Exemple rempli ».", {"italique": True, "couleur": GRIS}),
        ]),
        ("La règle officielle, en clair", [
            "• Maximum 10 heures de travail par jour (12 h seulement par dérogation ou accord).",
            "• Maximum 48 heures sur une semaine, et 44 heures en moyenne sur 12 semaines.",
            "• Pause de 20 minutes dès 6 heures de travail.",
            "• Repos de 11 heures de suite entre deux journées. 12 heures pour un salarié de 16 à 18 ans, ou si le salarié "
            "finit après 22 h (après minuit à Paris et en région parisienne).",
            "• Repos chaque semaine : 2 jours (convention restauration rapide). Le fichier ne le vérifie pas : regarde-le toi-même.",
            "• Planning affiché au moins 10 jours avant le début de la semaine.",
            "• Moins de 18 ans : travail interdit entre 22 h et 6 h, sauf dérogations.",
            "• Restauration rapide (convention IDCC 1501) : heures sup de la 36e à la 43e heure à +25 %, "
            "dès la 44e à +50 % (ou en repos : 1 h 15 et 1 h 30).",
            "• Temps partiel : heures complémentaires seulement si le contrat le prévoit. Par prudence, pas plus de 20 % "
            "des heures du contrat, et jamais jusqu'à 35 h.",
            "• Si tes salariés n'ont pas tous le même horaire affiché, tu dois noter chaque jour leurs heures "
            "et faire le total chaque semaine. Ce fichier sert à ça.",
            ("Une semaine à cheval sur deux mois, des heures de nuit, un accord d'entreprise : vérifie avec ton comptable "
             "ou ton logiciel de paie.", {"italique": True, "couleur": GRIS}),
        ]),
    ], [
        ("Temps de travail (Code du travail numérique)", "https://code.travail.gouv.fr/themes/temps-de-travail"),
        ("Repos quotidien du salarié (Code du travail numérique)", "https://code.travail.gouv.fr/fiche-service-public/repos-quotidien-du-salarie"),
        ("Convention restauration rapide (IDCC 1501), Légifrance", "https://www.legifrance.gouv.fr/conv_coll/id/KALICONT000005635596"),
        ("Restauration rapide (IDCC 1501) : heures supplémentaires", "https://code.travail.gouv.fr/contribution/1501-heures-supplementaires"),
        ("Temps partiel dans le secteur privé (Code du travail numérique)", "https://code.travail.gouv.fr/fiche-service-public/temps-partiel-dun-salarie-dans-le-secteur-prive"),
        ("Décompte des heures, article D3171-8", "https://code.travail.gouv.fr/code-du-travail/d3171-8"),
    ], orion=(ORION, "05-planning"))


def feuille_salaries(wb, exemple=False):
    ws = wb.create_sheet("Exemple salariés" if exemple else "Mes salariés")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "B2", ("EXEMPLE · " if exemple else "") + "Mes salariés", 16, True)
    ecrire(ws, "B3", "Temps plein = 35 h par semaine. En dessous, c'est un temps partiel.", 10, couleur=GRIS)
    entete_tableau(ws, 6, [("A", "", 3), ("B", "Nom et prénom", 30), ("C", "Contrat (liste)", 18),
                           ("D", "Heures par semaine au contrat", 16), ("E", "Moins de 18 ans ?", 14)])
    ws["A6"].fill = fond(BLANC)
    dv_c = DataValidation(type="list", formula1='"' + ",".join(CONTRATS) + '"', allow_blank=True)
    dv_m = DataValidation(type="list", formula1='"Oui,Non"', allow_blank=True)
    dv_h = DataValidation(type="decimal", operator="between", formula1="1", formula2="48", allow_blank=True,
                          error="Écris un nombre d'heures, par exemple 35 ou 24.", showErrorMessage=True)
    for dv in (dv_c, dv_m, dv_h):
        ws.add_data_validation(dv)
    for i in range(NB_SAL):
        r = 7 + i
        for col in "BCDE":
            case_a_remplir(ws[f"{col}{r}"], "0.##" if col == "D" else None, "left" if col == "B" else "center")
        dv_c.add(f"C{r}"); dv_m.add(f"E{r}"); dv_h.add(f"D{r}")
        ws.row_dimensions[r].height = 22
    if exemple:
        for i, d in enumerate([("Sofia M. (exemple)", "Temps plein", 35, "Non"),
                               ("Lucas D. (exemple)", "Temps partiel", 24, "Oui")]):
            for col, v in zip("BCDE", d):
                ws[f"{col}{7 + i}"].value = v
    mise_en_page(ws, paysage=False)
    proteger(ws)


def feuille_semaine(wb, n, exemple=False):
    nom = "Exemple rempli" if exemple else f"Semaine {n}"
    sal = "'Exemple salariés'" if exemple else "'Mes salariés'"
    prec = None if (exemple or n == 1) else f"'Semaine {n - 1}'"
    ws = wb.create_sheet(nom)
    ws.sheet_view.showGridLines = False
    ecrire(ws, "A1", ("EXEMPLE · " if exemple else "") + f"Planning et heures · semaine {'' if exemple else n}".strip(), 16, True)
    ecrire(ws, "A2", "Écris les heures avec deux points (ex. 11:30). Coupure midi/soir : utilise Arrivée 2 / Départ 2.",
           10, couleur=GRIS)
    ecrire(ws, "A3", "Semaine du lundi :", 11, True)
    ws.merge_cells("C3:D3")
    case_a_remplir(ws["C3"], "dd/mm/yyyy")
    dv_d = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True,
                          error="Écris la date du lundi, par exemple 01/03/2027.", showErrorMessage=True)
    ws.add_data_validation(dv_d); dv_d.add("C3")
    ecrire(ws, "F3", '=IF(C3="","",IF(WEEKDAY(C3,2)<>1,"⚠ Ce n\'est pas un lundi",""))', 10, True, "C0392B")
    entete_tableau(ws, 5, [("A", "Jour", 15), ("B", "Arrivée", 9), ("C", "Départ", 9), ("D", "Arrivée 2", 9),
                           ("E", "Départ 2", 9), ("F", "Pause (min)", 8), ("G", "Heures du jour", 9),
                           ("H", "Repos depuis la veille (h)", 10), ("I", "Contrôle", 52),
                           ("J", "", 2), ("K", "", 2), ("L", "", 2), ("M", "", 2)])
    for c in "JKLM":
        ws.column_dimensions[c].hidden = True
    dv_t = DataValidation(type="time", operator="between", formula1="0", formula2="0.999988", allow_blank=True,
                          error="Écris une heure, par exemple 11:30.", showErrorMessage=True)
    dv_p = DataValidation(type="whole", operator="between", formula1="0", formula2="240", allow_blank=True,
                          error="Écris une durée en minutes, par exemple 20.", showErrorMessage=True)
    ws.add_data_validation(dv_t); ws.add_data_validation(dv_p)
    for k in range(NB_SAL):
        s = B1 + k * BLOC
        ws.merge_cells(f"A{s}:C{s}")
        ecrire(ws, f"A{s}", f"=IF({sal}!B{7 + k}=\"\",\"Salarié {k + 1} (à remplir dans « Mes salariés »)\",{sal}!B{7 + k})",
               11, True, BLANC, VERT)
        ecrire(ws, f"D{s}", f'=IF({sal}!C{7 + k}="","",{sal}!C{7 + k})', 9, True, BLANC, VERT, "center")
        ecrire(ws, f"E{s}", "Contrat :", 9, True, BLANC, VERT, "right")
        ecrire(ws, f"F{s}", f'=IF({sal}!D{7 + k}="","",{sal}!D{7 + k})', 9, True, BLANC, VERT, "center", fmt='0.##" h"')
        ecrire(ws, f"G{s}", "- 18 ans :", 9, True, BLANC, VERT, "right")
        ecrire(ws, f"H{s}", f'=IF({sal}!E{7 + k}="","Non",{sal}!E{7 + k})', 9, True, BLANC, VERT, "center")
        ecrire(ws, f"I{s}", "", fond_c=VERT)
        for j in range(7):
            r = s + 1 + j
            ecrire(ws, f"A{r}", f'=IF($C$3="","{JOURS[j]}",$C$3+{j})', 10, bord=True, fmt="[$-40C]dddd dd/mm")
            for col in "BCDE":
                case_a_remplir(ws[f"{col}{r}"], "hh:mm")
            case_a_remplir(ws[f"F{r}"], "0")
            dv_t.add(f"B{r}:E{r}"); dv_p.add(f"F{r}")
            ecrire(ws, f"G{r}", f'=IF(OR(B{r}="",C{r}=""),"",ROUND((MOD(C{r}-B{r},1)+IF(OR(D{r}="",E{r}=""),0,'
                                f'MOD(E{r}-D{r},1))-N(F{r})/1440)*24,2))', 10, True, align="center", bord=True, fmt="0.00")
            # J : début (date+heure), K : fin, L : mois, M : texte des alertes
            ecrire(ws, f"J{r}", f'=IF(OR(B{r}="",C{r}="",$C$3=""),"",$C$3+{j}+B{r})')
            ecrire(ws, f"K{r}", f'=IF(J{r}="","",IF(AND(D{r}<>"",E{r}<>""),$C$3+{j}+D{r}+MOD(E{r}-D{r},1),'
                                f'$C$3+{j}+B{r}+MOD(C{r}-B{r},1)))')
            ecrire(ws, f"L{r}", f'=IF($C$3="","",YEAR($C$3+{j})*100+MONTH($C$3+{j}))')
            if j > 0:
                kprev = f"K{r - 1}"
            elif prec:
                kprev = f'IF({prec}!$C$3=$C$3-7,{prec}!K{r + 6},"")'
            else:
                kprev = '""'
            ecrire(ws, f"H{r}", f'=IF(J{r}="","",IF({kprev}="","",ROUND((J{r}-{kprev})*24,2)))',
                   10, align="center", bord=True, fmt="0.0")
            # shortcut: 12 h dès une fin après 22 h partout (en région parisienne la règle ne joue qu'après minuit)
            fin_veille = f'MOD(ROUND(N({kprev})*1440,0),1440)' if kprev != '""' else "720"
            lim = f'IF(OR($H${s}="Oui",{fin_veille}>1320,{fin_veille}<420),12,11)'
            seg = f'MAX(MOD(C{r}-B{r},1),IF(OR(D{r}="",E{r}=""),0,MOD(E{r}-D{r},1)))*24'
            nuit = (f'AND($H${s}="Oui",OR(B{r}<TIME(6,0,0),C{r}>TIME(22,0,0),C{r}<B{r},'
                    f'AND(D{r}<>"",OR(D{r}<TIME(6,0,0),E{r}>TIME(22,0,0),AND(E{r}<>"",E{r}<D{r})))))')
            ecrire(ws, f"M{r}", f'=IF(G{r}="","",TRIM(IF(G{r}>10,"⚠ Plus de 10 h. ","")'
                                f'&IF(AND({seg}>=6,N(F{r})<20),"⚠ Pause de 20 min manquante. ","")'
                                f'&IF(AND(H{r}<>"",N(H{r})<{lim}),"⚠ Repos de moins de "&{lim}&" h. ","")'
                                f'&IF({nuit},"⚠ Moins de 18 ans : travail entre 22 h et 6 h interdit (sauf dérogation). ","")))')
            ecrire(ws, f"I{r}", f'=IF(G{r}="","",IF(M{r}="","OK",M{r}))', 9, align="left", bord=True, wrap=True)
        t = s + 8
        ecrire(ws, f"A{t}", "Total de la semaine", 10, True, fond_c=JAUNE_CLAIR, bord=True)
        ws.merge_cells(f"A{t}:F{t}")
        ecrire(ws, f"G{t}", f"=SUM(G{s + 1}:G{s + 7})", 11, True, fond_c=JAUNE, align="center", bord=True, fmt="0.00")
        ecrire(ws, f"H{t}", "", fond_c=JAUNE_CLAIR)
        ecrire(ws, f"I{t}", f'=IF(G{t}=0,"",IF(G{t}>48,"⚠ Plus de 48 h sur la semaine","OK"))', 10, True, bord=True)
        u = t + 1
        ecrire(ws, f"A{u}", "Heures sup +25 % :", 9, True, align="right")
        ecrire(ws, f"B{u}", f"=MAX(0,MIN(G{t},43)-35)", 10, True, align="center", bord=True, fmt="0.00")
        ecrire(ws, f"C{u}", "+50 % :", 9, True, align="right")
        ecrire(ws, f"D{u}", f"=MAX(0,G{t}-43)", 10, True, align="center", bord=True, fmt="0.00")
        ws.merge_cells(f"E{u}:F{u}")
        ecrire(ws, f"E{u}", "H. complémentaires :", 9, True, align="right")
        ecrire(ws, f"G{u}", f'=IF(D{s}="Temps partiel",MAX(0,MIN(G{t},35)-N(F{s})),0)', 10, True, align="center",
               bord=True, fmt="0.00")
        ecrire(ws, f"I{u}", f'=IF(AND(D{s}="Temps partiel",N(F{s})>0,G{u}>N(F{s})/5),'
                            f'"⚠ Plus de 20 % des heures du contrat : demande à ton comptable","")', 9, True, wrap=True)
        ws.row_dimensions[s].height = 20
    fin_l = B1 + NB_SAL * BLOC
    regle_alerte(ws, f"I{B1}:I{fin_l}", f"I{B1}")
    ws.freeze_panes = "B6"
    mise_en_page(ws, paysage=False, lignes_titre="5:5")
    if exemple:
        ws["C3"].value = date(2027, 3, 1)
        ecrire(ws, "A2", "Exemple inventé (snack « Chez Karim »). Regarde la colonne « Contrôle » : jeudi de Sofia, "
               "vendredi et samedi de Lucas (17 ans).", 10, couleur=GRIS, italique=True)
        T = lambda h, m=0: time(h, m)
        sofia = [(T(11), T(15), T(18), T(22), 0), (T(11), T(15), T(18), T(22), 0), None,
                 (T(10), T(15), T(17), T(22, 30), 0), (T(11), T(15), T(18), T(22), 0),
                 (T(11), T(15), T(18), T(22), 0), None]
        lucas = [None, None, (T(11), T(14, 30), None, None, 0), (T(18), T(22), None, None, 0),
                 (T(16), T(22, 30), None, None, 0), (T(9), T(15, 30), None, None, 0), (T(11), T(15), None, None, 0)]
        for k, jours in enumerate([sofia, lucas]):
            s = B1 + k * BLOC
            for j, v in enumerate(jours):
                if v:
                    for col, x in zip("BCDEF", v):
                        ws[f"{col}{s + 1 + j}"].value = x
    proteger(ws)


def feuille_mois(wb):
    ws = wb.create_sheet("Mois")
    ws.sheet_view.showGridLines = False
    ecrire(ws, "B2", "Récapitulatif du mois (à envoyer à ton comptable)", 16, True)
    ecrire(ws, "B3", "Mois (écris le 1er jour, ex. 01/03/2027) :", 11, True)
    case_a_remplir(ws["E3"], "mmmm yyyy")
    ecrire(ws, "B4", "Heures du mois = jours de ce mois dans les onglets Semaine 1 à 5. Les heures sup se comptent "
           "par semaine : elles sont détaillées semaine par semaine.", 9, couleur=GRIS, italique=True)
    entete_tableau(ws, 6, [("A", "", 3), ("B", "Salarié", 28), ("C", "Heures du mois", 12)] +
                   [(chr(ord("D") + i), f"Sem. {i + 1}\nHS +25 % / +50 % / compl.", 16) for i in range(NB_SEM)], 44)
    ws["A6"].fill = fond(BLANC)
    cle = 'YEAR($E$3)*100+MONTH($E$3)'
    for k in range(NB_SAL):
        r = 7 + k
        s = B1 + k * BLOC
        ecrire(ws, f"B{r}", f"=IF('Mes salariés'!B{7 + k}=\"\",\"\",'Mes salariés'!B{7 + k})", 10, True, bord=True)
        somme = "+".join(f"SUMIFS('Semaine {n}'!G{s + 1}:G{s + 7},'Semaine {n}'!L{s + 1}:L{s + 7},{cle})"
                         for n in range(1, NB_SEM + 1))
        ecrire(ws, f"C{r}", f'=IF(OR(B{r}="",$E$3=""),"",{somme})', 11, True, align="center", bord=True, fmt="0.00")
        for i in range(NB_SEM):
            n, u = i + 1, s + 9
            ecrire(ws, f"{chr(ord('D') + i)}{r}",
                   f"=IF(OR(B{r}=\"\",'Semaine {n}'!G{s + 8}=0),\"\",ROUND('Semaine {n}'!B{u},2)&\" / \"&"
                   f"ROUND('Semaine {n}'!D{u},2)&\" / \"&ROUND('Semaine {n}'!G{u},2))",
                   10, align="center", bord=True)
        ws.row_dimensions[r].height = 22
    ecrire(ws, "B13", "Une semaine à cheval sur deux mois : demande à ton comptable dans quel mois payer ses heures sup.",
           9, couleur=GRIS, italique=True)
    mise_en_page(ws, paysage=True)
    proteger(ws)


def main():
    wb = Workbook()
    mode(wb)
    feuille_salaries(wb)
    for n in range(1, NB_SEM + 1):
        feuille_semaine(wb, n)
    feuille_mois(wb)
    feuille_salaries(wb, exemple=True)
    feuille_semaine(wb, 0, exemple=True)
    semaines = [f"Semaine {n}" for n in range(1, NB_SEM + 1)]
    finir(wb, SORTIE, ["Mode d'emploi", "Mes salariés", "Exemple rempli", "Exemple salariés"] + semaines + ["Mois"],
          {"Mode d'emploi": JAUNE, "Mes salariés": JAUNE, "Exemple rempli": VERT, "Exemple salariés": VERT, "Mois": JAUNE})


if __name__ == "__main__":
    main()
