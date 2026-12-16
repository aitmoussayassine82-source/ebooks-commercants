# Génère estimations-ventes-avion-40km.xlsx
# Données locales : comptage API Recherche d'entreprises (data.gouv) fait par compter.py
# Usage : python3 generer_estimations.py <dossier_json> <sortie.xlsx>
import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, LineChart, Reference

SRC, OUT = sys.argv[1], sys.argv[2]
cnt = {n: json.load(open(f"{SRC}/{n}.json")) for n in ["56.10C", "96.02A", "56.10A"]}

F = "Arial"
BLUE = Font(name=F, color="0000FF")
BLK = Font(name=F)
BOLD = Font(name=F, bold=True)
GRN = Font(name=F, color="008000")
H1 = Font(name=F, bold=True, size=16)
H2 = Font(name=F, bold=True, size=12)
WH = Font(name=F, bold=True, color="FFFFFF")
YEL = PatternFill("solid", fgColor="FFFF00")
HEAD = PatternFill("solid", fgColor="17171A")
SUN = PatternFill("solid", fgColor="FFF4C9")
LEAF = PatternFill("solid", fgColor="DCF2E3")
SKY = PatternFill("solid", fgColor="E2ECFD")
thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
EUR = '#,##0" €";-#,##0" €";"-"'
EUR2 = '#,##0.00" €";-#,##0.00" €";"-"'
PCT = '0.0%;-0.0%;"-"'
NUM = '#,##0;-#,##0;"-"'
WRAP = Alignment(wrap_text=True, vertical="top")

wb = Workbook()


def head(ws, row, labels, widths=None):
    for i, l in enumerate(labels, 1):
        c = ws.cell(row=row, column=i, value=l)
        c.font = WH; c.fill = HEAD; c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BOX
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w


def put(ws, ref, v, font=BLK, fmt=None, fill=None, note=None):
    c = ws[ref]; c.value = v; c.font = font; c.border = BOX
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    if note: c.comment = Comment(note, "Premier Pas")
    return c

# ------------------------------------------------------------------ 1. Lisez-moi
ws = wb.active; ws.title = "Lisez-moi"
ws.column_dimensions["A"].width = 110
lines = [
    ("Estimations de ventes — Premier Pas (Avion + 40 km)", H1),
    ("Fichier créé le 16/12/2026. Ce sont des ESTIMATIONS, pas des promesses : seuls les chiffres de l'onglet « Marché local » sont des données réelles.", BLK),
    ("", BLK),
    ("Comment lire ce fichier", H2),
    ("1. « Marché local » : le vrai nombre de snacks, coiffeurs et restaurants ouverts à 40 km d'Avion (annuaire officiel des entreprises) + les créations d'entreprises (Insee).", BLK),
    ("2. « Hypothèses » : TOUT ce qui est supposé (prix, taux de conversion, visites de Maurad, abonnés de Yanis…). Change les cases bleues sur fond jaune : tout le fichier se recalcule.", BLK),
    ("3. « Estimations par pack » : ventes et chiffre d'affaires sur 12 mois, en 3 scénarios (prudent / réaliste / ambitieux).", BLK),
    ("4. « Objectifs 2027 » : les objectifs mois par mois (ventes, CA, visites terrain, posts) pour le scénario choisi.", BLK),
    ("5. « Suivi réel » : à remplir chaque mois avec les vraies ventes, pour comparer à l'objectif.", BLK),
    ("", BLK),
    ("Code couleur", H2),
    ("Texte bleu = chiffre que tu peux changer · Fond jaune = hypothèse importante · Texte noir = calcul automatique (ne pas toucher) · Texte vert = repris d'un autre onglet.", BLK),
    ("", BLK),
    ("Ce qu'il faut savoir avant d'utiliser ces chiffres", H2),
    ("• Aucune vente n'a encore eu lieu : les taux de conversion sont des hypothèses prudentes à remplacer par tes vrais chiffres après 1 à 2 mois (onglet « Suivi réel »).", BLK),
    ("• Le pack Snack doit être validé par Brahim avant toute vente. Les packs Coiffeur et Restaurant ne sont pas encore écrits : leur mois de lancement est une hypothèse.", BLK),
    ("• Les cotisations sociales et impôts dépendent de votre statut (pas encore choisi) : la case est vide [À VÉRIFIER] avec Orion ou un comptable.", BLK),
    ("• Le comptage local inclut des chaînes (ex. boulangeries ou fast-foods classés « restauration rapide ») qui n'achèteront pas un ebook : l'onglet Hypothèses retire une part « cible réelle ».", BLK),
    ("", BLK),
    ("Sources", H2),
    ("• Commerces : API Recherche d'entreprises (DINUM, annuaire-entreprises.data.gouv.fr, données Insee Sirene), Licence Ouverte 2.0, interrogée le 16/12/2026. Établissements ouverts, code NAF exact, distance à vol d'oiseau du centre d'Avion (50,4103 N ; 2,8336 E).", BLK),
    ("• Créations d'entreprises 2025 : Insee Flash Hauts-de-France n° 178, mai 2026 (insee.fr/fr/statistiques/8989994).", BLK),
    ("• Frais de paiement : stripe.com/fr/pricing, cartes standard de l'Espace économique européen : 1,5 % + 0,25 € (consulté le 16/12/2026).", BLK),
    ("• Prix des packs : décisions du projet (CLAUDE.md et site démo, 16/12/2026).", BLK),
]
for i, (t, f) in enumerate(lines, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = f; c.alignment = Alignment(wrap_text=True)

# ------------------------------------------------------------------ 2. Marché local
m = wb.create_sheet("Marché local")
put(m, "A1", "Marché local réel autour d'Avion (62210)", H1).border = Border()
put(m, "A2", "Établissements OUVERTS, comptés le 16/12/2026 dans l'annuaire officiel des entreprises (data.gouv).", BLK).border = Border()
head(m, 4, ["Métier", "Code NAF", "Dans 20 km", "Dans 40 km", "Dont employeurs (40 km)", "Part employeurs", "Pack concerné"], [30, 12, 14, 14, 22, 15, 22])
rows = [("Snack / restauration rapide", "56.10C", "Pack Snack"), ("Coiffure", "96.02A", "Pack Coiffeur"), ("Restaurant traditionnel", "56.10A", "Pack Restaurant")]
for i, (lab, naf, pk) in enumerate(rows, 5):
    d = cnt[naf]; et = d["etabs"].values()
    emp = sum(1 for v in et if v[3] == "O")
    put(m, f"A{i}", lab); put(m, f"B{i}", naf)
    put(m, f"C{i}", d["d20"], BLUE, NUM, note="Donnée réelle : API Recherche d'entreprises, 16/12/2026, établissements ouverts à 20 km max du centre d'Avion.")
    put(m, f"D{i}", d["n"], BLUE, NUM, note="Donnée réelle : API Recherche d'entreprises, 16/12/2026, établissements ouverts à 40 km max du centre d'Avion (inclut une partie de la métropole lilloise, Arras, Douai, Béthune).")
    put(m, f"E{i}", emp, BLUE, NUM, note="Établissements marqués « employeur » dans Sirene (au moins un salarié). Ce sont eux qui ont le plus besoin du DUERP et des règles d'embauche.")
    put(m, f"F{i}", f"=IF(D{i}=0,0,E{i}/D{i})", BLK, PCT)
    put(m, f"G{i}", pk)
put(m, "A9", "Total", BOLD)
for col in "CDE":
    put(m, f"{col}9", f"=SUM({col}5:{col}7)", BOLD, NUM)

put(m, "A12", "Créations d'entreprises en 2025 (Insee)", H2).border = Border()
head(m, 13, ["Département", "Sociétés", "Entreprises individuelles", "Micro-entrepreneurs", "Total"])
put(m, "A14", "Pas-de-Calais (62)"); put(m, "B14", 3087, BLUE, NUM); put(m, "C14", 1640, BLUE, NUM); put(m, "D14", 10034, BLUE, NUM); put(m, "E14", "=SUM(B14:D14)", BLK, NUM)
put(m, "A15", "Nord (59)"); put(m, "B15", 7780, BLUE, NUM); put(m, "C15", 3478, BLUE, NUM); put(m, "D15", 23952, BLUE, NUM); put(m, "E15", "=SUM(B15:D15)", BLK, NUM)
put(m, "A16", "Hauts-de-France (toute la région)"); put(m, "E16", 71783, BLUE, NUM, note="Total régional seul (Insee Flash n° 178).")
m["A17"] = "Source : Insee Flash Hauts-de-France n° 178 (mai 2026), figure 2. La zone de 40 km couvre seulement une partie du Nord et du Pas-de-Calais : voir la part retenue dans « Hypothèses »."
m["A17"].font = Font(name=F, italic=True, size=9)

# Top communes (40 km) pour la prospection
put(m, "A20", "Où prospecter en premier : communes avec le plus de commerces (dans 20 km)", H2).border = Border()
head(m, 21, ["Commune", "Snacks", "Coiffeurs", "Restaurants", "Total"])
from collections import Counter
cc = {n: Counter(v[1] for v in cnt[n]["etabs"].values() if v[0] <= 20) for n in cnt}
tot = Counter()
for n in cc: tot.update(cc[n])
for i, (com, _) in enumerate(tot.most_common(15), 22):
    put(m, f"A{i}", (com or "?").title())
    put(m, f"B{i}", cc["56.10C"][com], BLUE, NUM); put(m, f"C{i}", cc["96.02A"][com], BLUE, NUM); put(m, f"D{i}", cc["56.10A"][com], BLUE, NUM)
    put(m, f"E{i}", f"=SUM(B{i}:D{i})", BLK, NUM)
m.freeze_panes = "A5"

# ------------------------------------------------------------------ 3. Hypothèses
h = wb.create_sheet("Hypothèses")
for col, w in zip("ABCDEFG", [46, 14, 14, 14, 14, 14, 60]):
    h.column_dimensions[col].width = w
put(h, "A1", "Hypothèses (à ajuster)", H1).border = Border()
put(h, "A2", "Choisis le scénario utilisé dans « Objectifs 2027 » :", BOLD).border = Border()
put(h, "B2", "Réaliste", BLUE, fill=YEL)
dv = DataValidation(type="list", formula1='"Prudent,Réaliste,Ambitieux"', allow_blank=False); h.add_data_validation(dv); dv.add("B2")
put(h, "C2", '=MATCH(B2,{"Prudent","Réaliste","Ambitieux"},0)', BLK, "0")
h["D2"] = "← n° du scénario (calcul)"; h["D2"].font = Font(name=F, italic=True, size=9)

# Prix
head(h, 4, ["Prix de vente (TTC)", "Pack", "Ebook seul", "Part de packs", "Mois de lancement (2027)", "", "Commentaire"])
prix = [("Pack Snack", 39, 14, 0.6, 2, "Prix validés (CLAUDE.md). Lancement après validation de Brahim : février 2027 = hypothèse."),
        ("Pack Coiffeur", 29, 12, 0.6, 5, "Pack à 29 € (cahier des charges). Ebook seul à 12 € = hypothèse. Pack pas encore écrit : mai 2027 = hypothèse."),
        ("Pack Restaurant", 39, 14, 0.6, 9, "Pack à 39 € (cahier des charges). Pas encore commencé : septembre 2027 = hypothèse."),
        ("Premier Pas (2 guides)", 29, 19, 0.35, 1, "Guides à 19 €, pack à 29 € (site démo). Déjà écrits : janvier 2027.")]
for i, (n, p, e, s, mo, com) in enumerate(prix, 5):
    put(h, f"A{i}", n, BOLD)
    put(h, f"B{i}", p, BLUE, EUR, YEL); put(h, f"C{i}", e, BLUE, EUR, YEL)
    put(h, f"D{i}", s, BLUE, PCT, YEL, note="Hypothèse : part des clients qui prennent le pack plutôt qu'un seul ebook.")
    put(h, f"E{i}", mo, BLUE, "0", YEL, note="1 = janvier 2027, 12 = décembre 2027.")
    h[f"G{i}"] = com; h[f"G{i}"].alignment = WRAP; h[f"G{i}"].font = Font(name=F, size=9)
    put(h, f"F{i}", f"=B{i}*D{i}+C{i}*(1-D{i})", BLK, EUR2, note="Panier moyen = prix pack × part de packs + prix ebook × (1 − part de packs).")
h["F4"].value = "Panier moyen"

# Canaux : scénarios
put(h, "A11", "Hypothèses de vente (par scénario)", H2).border = Border()
head(h, 12, ["Hypothèse", "Prudent", "Réaliste", "Ambitieux", "", "", "D'où vient ce chiffre"])
hyp = [
    ("Part des commerces vraiment « cibles » (hors chaînes, déjà équipés…)", 0.5, 0.6, 0.7, PCT, "Hypothèse. Les grandes chaînes (Burger King, boulangeries…) sont comptées dans le NAF mais n'achèteront pas."),
    ("TERRAIN (Maurad) — commerces visités par semaine", 15, 25, 40, NUM, "Hypothèse : 3 à 8 visites par demi-journée de prospection. À remplacer par le vrai rythme de Maurad."),
    ("TERRAIN — semaines de prospection par mois", 3, 4, 4, NUM, "Hypothèse."),
    ("TERRAIN — % de commerces visités qui achètent", 0.03, 0.06, 0.10, PCT, "Hypothèse (aucune donnée réelle). À mesurer dès le premier mois."),
    ("RÉSEAUX (Yanis) — visites du site par mois, mois 1", 150, 400, 1000, NUM, "Hypothèse : visites venant d'Instagram, TikTok, Facebook, groupes locaux."),
    ("RÉSEAUX — croissance des visites par mois", 0.05, 0.10, 0.15, PCT, "Hypothèse : progression si Yanis publie chaque semaine."),
    ("SITE — % de visiteurs qui achètent", 0.005, 0.01, 0.02, PCT, "Hypothèse prudente pour un petit site inconnu. À remplacer par le vrai taux après 1 à 2 mois."),
    ("SITE — % des ventes en ligne qui sont des packs métier (le reste : Premier Pas)", 0.4, 0.5, 0.6, PCT, "Hypothèse."),
    ("BOUCHE-À-OREILLE — ventes en plus (% des ventes terrain)", 0.05, 0.10, 0.20, PCT, "Hypothèse : un commerçant content en parle à ses voisins."),
]
for i, (lab, a, b, c, fmt, src) in enumerate(hyp, 13):
    put(h, f"A{i}", lab).alignment = WRAP
    for col, v in zip("BCD", (a, b, c)):
        put(h, f"{col}{i}", v, BLUE, fmt, YEL)
    put(h, f"E{i}", f"=INDEX(B{i}:D{i},$C$2)", BLK, fmt, note="Valeur du scénario choisi en B2.")
    h[f"G{i}"] = src; h[f"G{i}"].alignment = WRAP; h[f"G{i}"].font = Font(name=F, size=9)
h["E12"].value = "Scénario choisi"

put(h, "A24", "Frais et charges", H2).border = Border()
head(h, 25, ["Charge", "Valeur", "", "", "", "", "Source"])
ch = [("Frais Stripe : pourcentage par paiement", 0.015, PCT, "stripe.com/fr/pricing (cartes standard EEE), consulté le 16/12/2026."),
      ("Frais Stripe : montant fixe par paiement", 0.25, EUR2, "stripe.com/fr/pricing (cartes standard EEE), consulté le 16/12/2026."),
      ("Abonnement site / plateforme par mois", 0, EUR, "Systeme.io plan gratuit (décision du 11/12/2026). Mets 16 $ environ si vous prenez Base44 Starter (prix vu le 16/12/2026, payé à l'année)."),
      ("Publicité payante par mois", 0, EUR, "Hypothèse : 0 € au début (réseaux en gratuit). À ajuster."),
      ("Impression (cartes de visite, flyers) par mois", 20, EUR, "Hypothèse : à remplacer par le vrai devis de l'imprimeur."),
      ("Déplacements de Maurad par mois", 60, EUR, "Hypothèse : carburant pour la prospection dans les 40 km."),
      ("Cotisations sociales et impôts (% du CA)", None, PCT, "[À VÉRIFIER] avec Orion ou un comptable : dépend du statut choisi. Laisse vide tant que ce n'est pas confirmé.")]
for i, (lab, v, fmt, src) in enumerate(ch, 26):
    put(h, f"A{i}", lab).alignment = WRAP
    put(h, f"B{i}", v, BLUE, fmt, YEL)
    h[f"G{i}"] = src; h[f"G{i}"].alignment = WRAP; h[f"G{i}"].font = Font(name=F, size=9)
put(h, "A34", "Nombre de personnes qui se partagent le bénéfice", BOLD); put(h, "B34", 3, BLUE, "0", YEL, note="Yassine, Maurad, Yanis : partage égal = hypothèse, à décider entre vous.")
put(h, "A35", "Part des créations d'entreprises (59 + 62) situées dans les 40 km", BOLD); put(h, "B35", 0.4, BLUE, PCT, YEL, note="Hypothèse : la zone couvre le bassin minier, Arras, Douai, Béthune et une partie de Lille. À affiner.")
h.freeze_panes = "A5"

# ------------------------------------------------------------------ 4. Objectifs 2027 (mensuel)
o = wb.create_sheet("Objectifs 2027")
o.column_dimensions["A"].width = 44
months = ["Janv.", "Févr.", "Mars", "Avr.", "Mai", "Juin", "Juil.", "Août", "Sept.", "Oct.", "Nov.", "Déc."]
put(o, "A1", "Objectifs mois par mois — 2027", H1).border = Border()
put(o, "A2", '="Scénario utilisé : "&Hypothèses!B2', GRN).border = Border()
head(o, 4, ["Ligne"] + months + ["Total 2027"])
for j in range(2, 15):
    o.column_dimensions[get_column_letter(j)].width = 11
o.column_dimensions["N"].width = 13
HX = "Hypothèses!"
R = {}
def row(r, label, fn, fmt=NUM, font=BLK, fill=None, total=True, note=None):
    R[label] = r
    c = put(o, f"A{r}", label, BOLD if fill else BLK, fill=fill); c.alignment = WRAP
    if note: c.comment = Comment(note, "Premier Pas")
    for k in range(12):
        col = get_column_letter(k + 2)
        put(o, f"{col}{r}", fn(k + 1, col), font, fmt, fill)
    if total:
        put(o, f"N{r}", f"=SUM(B{r}:M{r})", BOLD, fmt, fill)

r = 5
put(o, f"A{r}", "ACTIVITÉ (ce que l'équipe doit faire)", H2).border = Border(); r += 1
row(r, "Visites terrain de Maurad", lambda m, c: f"={HX}$E$14*{HX}$E$15", note="Visites par semaine × semaines par mois (scénario choisi)."); r += 1
row(r, "Visites du site venant des réseaux (Yanis)", lambda m, c: f"=ROUND({HX}$E$17*(1+{HX}$E$18)^({m}-1),0)", note="Visites du mois 1 × (1 + croissance) puissance (mois − 1)."); r += 1
row(r, "Publications réseaux (objectif Yanis)", lambda m, c: "=12", NUM, BLUE, note="Hypothèse : 3 publications par semaine. Modifiable."); r += 1
r += 1
put(o, f"A{r}", "VENTES (nombre de commandes)", H2).border = Border(); r += 1
# packs métier actifs : pack lancé si mois >= mois de lancement
def actifs(m):
    return f"(({m}>={HX}$E$5)+({m}>={HX}$E$6)+({m}>={HX}$E$7))"
for idx, (name, pr) in enumerate([("Snack", 5), ("Coiffeur", 6), ("Restaurant", 7)]):
    vis = R["Visites terrain de Maurad"]
    row(r, f"Ventes terrain — pack {name}",
        lambda m, c, pr=pr, vis=vis: f"=IF({m}>={HX}$E${pr},ROUND({c}{vis}/MAX(1,{actifs(m)})*{HX}$E$16*(1+{HX}$E$21),0),0)",
        note="Visites de Maurad partagées entre les packs déjà lancés × % qui achètent × (1 + bouche-à-oreille). 0 avant le mois de lancement.")
    r += 1
web = R["Visites du site venant des réseaux (Yanis)"]
row(r, "Ventes en ligne — packs métier", lambda m, c: f"=IF({actifs(m)}=0,0,ROUND({c}{web}*{HX}$E$19*{HX}$E$20,0))", note="Visites × % qui achètent × part des packs métier (seulement si au moins un pack métier est lancé)."); r += 1
row(r, "Ventes en ligne — Premier Pas", lambda m, c: f"=IF({m}>={HX}$E$8,ROUND({c}{web}*{HX}$E$19*IF({actifs(m)}=0,1,1-{HX}$E$20),0),0)", note="Le reste des ventes en ligne."); r += 1
first_sales = R["Ventes terrain — pack Snack"]
row(r, "TOTAL commandes", lambda m, c: f"=SUM({c}{first_sales}:{c}{r-1})", NUM, BOLD, SUN); r += 1
r += 1
put(o, f"A{r}", "ARGENT (en euros)", H2).border = Border(); r += 1
ts = R["Ventes terrain — pack Snack"]; tc = ts + 1; tr = ts + 2; wm = ts + 3; wp = ts + 4; tot = ts + 5
row(r, "Chiffre d'affaires (CA)", lambda m, c: f"={c}{ts}*{HX}$F$5+{c}{tc}*{HX}$F$6+{c}{tr}*{HX}$F$7+{c}{wm}*AVERAGE({HX}$F$5:$F$7)+{c}{wp}*{HX}$F$8", EUR, BOLD, SUN, note="Commandes × panier moyen de chaque pack (onglet Hypothèses)."); r += 1
ca = r - 1
row(r, "Frais de paiement (Stripe)", lambda m, c: f"=-({c}{ca}*{HX}$B$26+{c}{tot}*{HX}$B$27)", EUR); r += 1
row(r, "Charges fixes (site, pub, impression, déplacements)", lambda m, c: f"=-({HX}$B$28+{HX}$B$29+{HX}$B$30+{HX}$B$31)", EUR); r += 1
row(r, "Cotisations et impôts [À VÉRIFIER]", lambda m, c: f"=-{c}{ca}*N({HX}$B$32)", EUR, note="Vide tant que le taux n'est pas confirmé par Orion ou un comptable."); r += 1
row(r, "BÉNÉFICE du mois", lambda m, c: f"=SUM({c}{ca}:{c}{r-1})", EUR, BOLD, LEAF); r += 1
ben = r - 1
row(r, "Bénéfice cumulé", lambda m, c: f"=SUM($B${ben}:{c}{ben})", EUR, total=False); o[f"N{r}"].value = None; r += 1
row(r, "Par personne (partage égal)", lambda m, c: f"={c}{ben}/{HX}$B$34", EUR); r += 1
R_ca, R_ben, R_tot = ca, ben, tot
o.freeze_panes = "B5"

# objectifs clés
r += 1
put(o, f"A{r}", "Objectifs clés de l'année", H2).border = Border(); r += 1
obj = [("Commandes sur l'année", f"=N{R_tot}", NUM), ("Chiffre d'affaires sur l'année", f"=N{R_ca}", EUR),
       ("Bénéfice sur l'année (avant cotisations si case vide)", f"=N{R_ben}", EUR),
       ("Commerces de la zone (40 km) équipés à la fin de l'année", f"=SUM(N{ts}:N{tr})", NUM),
       ("Soit en % des commerces cibles", f"=IF(SUM('Marché local'!D5:D7)=0,0,SUM(N{ts}:N{tr})/(SUM('Marché local'!D5:D7)*{HX}E13))", PCT),
       ("Mois où le bénéfice cumulé devient positif", f'=IFERROR(INDEX($B$4:$M$4,MATCH(TRUE,INDEX($B${ben+1}:$M${ben+1}>0,0),0)),"pas en 2027")', "@")]
for lab, f_, fmt in obj:
    put(o, f"A{r}", lab, BOLD); put(o, f"B{r}", f_, BOLD, fmt, LEAF); o.merge_cells(f"B{r}:C{r}"); r += 1

ch1 = BarChart(); ch1.type = "col"; ch1.title = "Chiffre d'affaires et bénéfice par mois (€)"
ch1.add_data(Reference(o, min_col=1, max_col=13, min_row=R_ca, max_row=R_ca), from_rows=True, titles_from_data=True)
ch1.add_data(Reference(o, min_col=1, max_col=13, min_row=R_ben, max_row=R_ben), from_rows=True, titles_from_data=True)
ch1.set_categories(Reference(o, min_col=2, max_col=13, min_row=4))
ch1.height, ch1.width = 8, 22; ch1.roundedCorners = False; ch1.legend.overlay = False; ch1.x_axis.delete = False; ch1.y_axis.delete = False
ch1.y_axis.numFmt = '#,##0" €"'
o.add_chart(ch1, f"A{r+1}")

# ------------------------------------------------------------------ 5. Estimations par pack (12 mois, 3 scénarios)
e = wb.create_sheet("Estimations par pack", 3)
for col, w in zip("ABCDEFGH", [34, 15, 15, 15, 4, 15, 15, 15]):
    e.column_dimensions[col].width = w
put(e, "A1", "Estimations sur 12 mois par pack — 3 scénarios", H1).border = Border()
e["A2"] = "Ventes de l'année = commerces cibles de la zone visités dans l'année × taux d'achat, à partir du mois de lancement. Calcul simplifié, indépendant du scénario choisi en B2."
e["A2"].font = Font(name=F, italic=True, size=9)
head(e, 4, ["Pack", "Prudent", "Réaliste", "Ambitieux", "", "CA prudent", "CA réaliste", "CA ambitieux"])
packs = [("Pack Snack", 5, 5), ("Pack Coiffeur", 6, 6), ("Pack Restaurant", 7, 7)]
r = 5
put(e, "A5", "Commandes terrain (40 km)", H2).border = Border(); r = 6
for name, mrow, hrow in packs:
    put(e, f"A{r}", name, BOLD)
    for k, col in enumerate("BCD"):
        hc = "BCD"[k]
        # mois actifs = 13 - lancement ; visites par pack = visites/mois / nb packs (approx 3 packs en régime) ; plafond = cibles
        f_ = (f"=ROUND(MIN('Marché local'!D{mrow}*{HX}{hc}13,"
              f"{HX}{hc}14*{HX}{hc}15*MAX(0,13-{HX}E{hrow})/3*{HX}{hc}16*(1+{HX}{hc}21)),0)")
        put(e, f"{col}{r}", f_, BLK, NUM, note="Visites de l'année consacrées à ce pack (1/3 des visites) × % d'achat × (1 + bouche-à-oreille), sans dépasser le nombre de commerces cibles.")
        put(e, f"{'FGH'[k]}{r}", f"={col}{r}*{HX}F{hrow}", BLK, EUR)
    r += 1
put(e, f"A{r}", "Commandes en ligne (France entière)", H2).border = Border(); r += 1
put(e, f"A{r}", "Packs métier + Premier Pas", BOLD)
for k, col in enumerate("BCD"):
    hc = "BCD"[k]
    f_ = f"=ROUND({HX}{hc}17*((1+{HX}{hc}18)^12-1)/IF({HX}{hc}18=0,1,{HX}{hc}18)*{HX}{hc}19,0)"
    put(e, f"{col}{r}", f_, BLK, NUM, note="Somme des visites des 12 mois (suite géométrique) × % de visiteurs qui achètent.")
    put(e, f"{'FGH'[k]}{r}", f"={col}{r}*({HX}{hc}20*AVERAGE({HX}F5:F7)+(1-{HX}{hc}20)*{HX}F8)", BLK, EUR)
online = r; r += 1
put(e, f"A{r}", "TOTAL", BOLD, fill=SUN)
for col in "BCDFGH":
    put(e, f"{col}{r}", f"=SUM({col}6:{col}{r-1})", BOLD, EUR if col in "FGH" else NUM, SUN)
totr = r; r += 2
put(e, f"A{r}", "Après frais (Stripe + charges fixes 12 mois)", BOLD, fill=LEAF)
for k, col in enumerate("FGH"):
    cc_ = "BCD"[k]
    put(e, f"{col}{r}", f"={col}{totr}-({col}{totr}*{HX}B26+{cc_}{totr}*{HX}B27)-12*({HX}B28+{HX}B29+{HX}B30+{HX}B31)", BOLD, EUR, LEAF)
r += 1
put(e, f"A{r}", "Par personne (sur l'année)", BOLD)
for col in "FGH":
    put(e, f"{col}{r}", f"={col}{r-1}/{HX}B34", BOLD, EUR)
r += 1
put(e, f"A{r}", "Par personne et par mois", BOLD)
for col in "FGH":
    put(e, f"{col}{r}", f"={col}{r-1}/12", BOLD, EUR)
r += 2
e[f"A{r}"] = "Premier Pas — marché local de référence : créations d'entreprises 2025 dans la zone (estimation)"; e[f"A{r}"].font = H2; r += 1
put(e, f"A{r}", "Créations 2025 dans les 40 km (estimation)", BOLD)
put(e, f"B{r}", f"=ROUND(('Marché local'!E14+'Marché local'!E15)*{HX}B35,0)", GRN, NUM, note="(Créations Nord + Pas-de-Calais, Insee) × part estimée dans la zone (Hypothèses B35).")
r += 1
put(e, f"A{r}", "Si 1 créateur sur 200 achète le guide", BOLD)
put(e, f"B{r}", f"=ROUND(B{r-1}/200,0)", BLK, NUM, note="Exemple pour se donner un ordre de grandeur : 1 sur 200 = hypothèse.")
put(e, f"C{r}", f"=B{r}*{HX}F8", BLK, EUR)

ch2 = BarChart(); ch2.type = "col"; ch2.title = "CA sur 12 mois par scénario (€)"
ch2.add_data(Reference(e, min_col=6, max_col=8, min_row=4, max_row=online), titles_from_data=True)
ch2.set_categories(Reference(e, min_col=1, min_row=6, max_row=online))
ch2.height, ch2.width = 8, 18; ch2.roundedCorners = False; ch2.legend.overlay = False; ch2.x_axis.delete = False; ch2.y_axis.delete = False
ch2.y_axis.numFmt = '#,##0" €"'
e.add_chart(ch2, f"A{r+3}")

# ------------------------------------------------------------------ 6. Suivi réel
s = wb.create_sheet("Suivi réel")
put(s, "A1", "Suivi réel — à remplir chaque fin de mois", H1).border = Border()
s["A2"] = "Remplis les colonnes bleues. Les écarts se calculent seuls. Ligne de janvier = exemple à effacer."
s["A2"].font = Font(name=F, italic=True, size=9)
head(s, 4, ["Mois", "Visites terrain (réel)", "Commandes (réel)", "CA (réel)", "Objectif commandes", "Objectif CA", "Écart commandes", "Écart CA", "% de l'objectif CA", "Notes"],
     [10, 14, 14, 13, 14, 13, 13, 13, 14, 40])
for k, mo in enumerate(months):
    rr = 5 + k; col = get_column_letter(k + 2)
    put(s, f"A{rr}", mo)
    for c in "BCD":
        put(s, f"{c}{rr}", None, BLUE, NUM if c != "D" else EUR)
    put(s, f"E{rr}", f"='Objectifs 2027'!{col}{R_tot}", GRN, NUM)
    put(s, f"F{rr}", f"='Objectifs 2027'!{col}{R_ca}", GRN, EUR)
    put(s, f"G{rr}", f'=IF(C{rr}="","",C{rr}-E{rr})', BLK, NUM)
    put(s, f"H{rr}", f'=IF(D{rr}="","",D{rr}-F{rr})', BLK, EUR)
    put(s, f"I{rr}", f'=IF(OR(D{rr}="",F{rr}=0),"",D{rr}/F{rr})', BLK, PCT)
    put(s, f"J{rr}", None, BLUE)
s["B5"].value = 80; s["C5"].value = 4; s["D5"].value = 136; s["J5"].value = "EXEMPLE à effacer : 80 visites, 4 packs vendus."
put(s, "A18", "Taux réel d'achat terrain", BOLD)
put(s, "D18", '=IF(SUM(B5:B16)=0,"",SUM(C5:C16)/SUM(B5:B16))', BOLD, PCT, note="Commandes ÷ visites (approximation : les commandes en ligne sont incluses). Remplace l'hypothèse « % de commerces visités qui achètent » par ce chiffre.")

wb.move_sheet("Estimations par pack", offset=0)
wb._sheets = [wb["Lisez-moi"], wb["Marché local"], wb["Hypothèses"], wb["Estimations par pack"], wb["Objectifs 2027"], wb["Suivi réel"]]
wb.active = 0
wb.save(OUT)
print("ok", OUT)
