"""Outils communs pour générer les fichiers Excel des packs Premier Pas.

Style : couleurs du site Premier Pas, police Arial (présente partout).
Cases à remplir : fond jaune clair + non verrouillées. Le reste est protégé
SANS mot de passe (l'utilisateur peut enlever la protection pour adapter).
"""
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.protection import SheetProtection

ENCRE = "17171A"
JAUNE = "FFD447"
JAUNE_CLAIR = "FFF4C9"
VERT = "2F8F5B"
VERT_CLAIR = "DCF2E3"
CORAIL = "FF7A59"
CORAIL_CLAIR = "FFE5DB"
GRIS = "5D5F66"
LIGNE = "D9D6CF"
BLANC = "FFFFFF"

POLICE = "Arial"
DATE_MAJ = "17/12/2026"
AVERTISSEMENT = (
    "Ce fichier est un outil d'aide. Il ne remplace pas l'avis d'un professionnel "
    "(juriste, comptable, formateur en hygiène). La réglementation évolue : vérifie "
    "toujours les sources officielles citées. Tu restes responsable de son application "
    "dans ton commerce."
)

fin = Side(style="thin", color=LIGNE)
BORD = Border(left=fin, right=fin, top=fin, bottom=fin)


def police(taille=11, gras=False, couleur=ENCRE, italique=False, souligne=None):
    return Font(name=POLICE, size=taille, bold=gras, color=couleur, italic=italique, underline=souligne)


def fond(couleur):
    return PatternFill("solid", start_color=couleur, end_color=couleur)


def date_texte(x, annee=True):
    """Date en texte dans une formule : TEXT(x,"dd/mm/yyyy") plante dans un Excel en français (jj/mm/aaaa)."""
    return f'TEXT(DAY({x}),"00")&"/"&TEXT(MONTH({x}),"00")' + (f'&"/"&YEAR({x})' if annee else "")


def ecrire(ws, ref, valeur, taille=11, gras=False, couleur=ENCRE, fond_c=None, align="left",
           vertical="center", wrap=False, italique=False, bord=False, fmt=None):
    c = ws[ref]
    c.value = valeur
    c.font = police(taille, gras, couleur, italique)
    c.alignment = Alignment(horizontal=align, vertical=vertical, wrap_text=wrap)
    if fond_c:
        c.fill = fond(fond_c)
    if bord:
        c.border = BORD
    if fmt:
        c.number_format = fmt
    return c


def case_a_remplir(c, fmt=None, align="center"):
    """Case que l'utilisateur remplit : jaune clair, déverrouillée."""
    c.fill = fond(JAUNE_CLAIR)
    c.border = BORD
    c.font = police(11, couleur="1F3FBF")  # texte bleu = saisie
    c.alignment = Alignment(horizontal=align, vertical="center", wrap_text=True)
    c.protection = c.protection.copy(locked=False)
    if fmt:
        c.number_format = fmt


def lien(ws, ref, texte, url, taille=11):
    c = ws[ref]
    c.value = texte
    c.hyperlink = url
    c.font = police(taille, couleur="1F5FBF", souligne="single")
    c.alignment = Alignment(vertical="center", wrap_text=True)
    return c


def proteger(ws):
    """Protection sans mot de passe : on peut toujours la retirer (Révision > Ôter la protection)."""
    ws.protection = SheetProtection(sheet=True, formatCells=False, formatColumns=False,
                                    formatRows=False, selectLockedCells=False,
                                    selectUnlockedCells=False)


def mise_en_page(ws, paysage=True, lignes_titre=None):
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = "landscape" if paysage else "portrait"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = ws.page_margins.bottom = 0.5
    if lignes_titre:
        ws.print_title_rows = lignes_titre
    ws.oddFooter.center.text = "Premier Pas · à jour au " + DATE_MAJ + " · page &P / &N"
    ws.oddFooter.center.size = 8


ORION_URL = "https://orionfrance.eu/offre?utm_source=pack&utm_medium=xlsx&utm_campaign=snack&utm_content="


def mode_emploi(wb, titre_fichier, numero, blocs, sources, orion=None, largeur=110):
    """Onglet « Mode d'emploi » commun à tous les fichiers.

    blocs : liste de (titre, [lignes]) ; une ligne peut être un tuple (texte, options).
    sources : liste de (texte, url).
    orion : (texte, code_fichier) ou None.
    """
    ws = wb.active
    ws.title = "Mode d'emploi"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 3
    ws.column_dimensions["B"].width = largeur
    r = 2
    ecrire(ws, f"B{r}", titre_fichier, 22, True); r += 1
    ecrire(ws, f"B{r}", f"Pack Snack · Premier Pas · fichier {numero} · à jour au " + DATE_MAJ, 10, couleur=GRIS); r += 2

    def titre(t, couleur=JAUNE_CLAIR):
        nonlocal r
        ecrire(ws, f"B{r}", t, 14, True, fond_c=couleur); ws.row_dimensions[r].height = 24; r += 1

    for t, lignes in blocs:
        titre(t)
        for l in lignes:
            if isinstance(l, tuple):
                ecrire(ws, f"B{r}", l[0], 11, wrap=True, **l[1])
            else:
                ecrire(ws, f"B{r}", l, 11, wrap=True)
            # hauteur approximative selon la longueur du texte
            txt = l[0] if isinstance(l, tuple) else l
            ws.row_dimensions[r].height = max(16, 15 * (len(txt) // int(largeur * 1.05) + 1))
            r += 1
        r += 1
    if orion:
        texte, code = orion
        titre("💼 Gagne du temps avec Orion", CORAIL_CLAIR)
        ecrire(ws, f"B{r}", texte, 11, wrap=True)
        ws.row_dimensions[r].height = max(16, 15 * (len(texte) // int(largeur * 1.05) + 1)); r += 1
        lien(ws, f"B{r}", "👉 Découvrir Orion (7 jours d'essai gratuit)", ORION_URL + code); r += 2
    titre("Sources officielles")
    for t, u in sources:
        lien(ws, f"B{r}", "• " + t, u); r += 1
    r += 1
    titre("Important")
    ecrire(ws, f"B{r}", AVERTISSEMENT, 11, wrap=True, couleur=GRIS); ws.row_dimensions[r].height = 46; r += 1
    ecrire(ws, f"B{r}", "Version 0.9 (brouillon à valider) · à jour au " + DATE_MAJ, 11, couleur=GRIS, italique=True)
    mise_en_page(ws, paysage=False)
    proteger(ws)
    return ws


def entete_tableau(ws, ligne, colonnes, hauteur=32, taille=10):
    """colonnes : liste de (lettre, titre, largeur)."""
    for col, t, w in colonnes:
        ws.column_dimensions[col].width = w
        ecrire(ws, f"{col}{ligne}", t, taille, True, BLANC, ENCRE, "center", wrap=True)
    ws.row_dimensions[ligne].height = hauteur


def regle_alerte(ws, zone, premiere):
    """Colore en corail les cellules qui commencent par ⚠, en vert celles égales à OK."""
    from openpyxl.formatting.rule import FormulaRule
    ws.conditional_formatting.add(zone, FormulaRule(formula=[f'LEFT({premiere},1)="⚠"'],
                                                    fill=fond(CORAIL_CLAIR), font=police(10, True, "C0392B")))
    ws.conditional_formatting.add(zone, FormulaRule(formula=[f'{premiere}="OK"'], fill=fond(VERT_CLAIR)))


def finir(wb, sortie, ordre, couleurs):
    wb._sheets = [wb[n] for n in ordre]
    for n, c in couleurs.items():
        wb[n].sheet_properties.tabColor = c
    wb.active = 0
    sortie.parent.mkdir(parents=True, exist_ok=True)
    wb.save(sortie)
    print(sortie)
