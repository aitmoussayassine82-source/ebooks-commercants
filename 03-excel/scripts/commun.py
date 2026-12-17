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
