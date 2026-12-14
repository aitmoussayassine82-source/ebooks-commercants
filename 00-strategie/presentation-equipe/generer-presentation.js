// Présentation du projet pour l'équipe (format « business plan »).
// Lancer depuis ce dossier :
//   NODE_PATH=<dossier node_modules> PPTX_SKILL_DIR=<dossier skill pptx> node generer-presentation.js
// Tous les chiffres viennent des fichiers du projet (00-strategie, 01-sources, TODO.md)
// ou de sources citées sur la diapo. Les simulations sont présentées comme des exemples de calcul.

const path = require("path");
const pptxgen = require("pptxgenjs");
const sharp = require("sharp");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const fa = require("react-icons/fa6");

const APPLY_THEME = process.env.PPTX_SKILL_DIR
  ? require(path.join(process.env.PPTX_SKILL_DIR, "scripts/apply_theme.js")).applyTheme
  : null;

const IMG = path.join(__dirname, "images");
const SVG = path.join(__dirname, "../../02-ebooks/snack/images");
const SORTIE = path.join(__dirname, "presentation-projet-nova.pptx");
const DATE = "14/12/2026";

const COL = {
  nuit: "1F3A5F", vert: "2E7D5B", bleu: "2B6CB0", orange: "C05621", rouge: "B3261E",
  texte: "1E2329", doux: "5B6672", gris: "F4F6F8", ligne: "C9D1DA",
  vertClair: "E9F6EF", bleuClair: "EBF4FC", orangeClair: "FDF0E7", rougeClair: "FBE3E1",
};
const THEME = {
  name: "Projet Nova",
  headFontFace: "Calibri",
  bodyFontFace: "Calibri",
  colors: {
    dk1: COL.texte, lt1: "FFFFFF", dk2: COL.nuit, lt2: "EEF2F6",
    accent1: COL.vert, accent2: COL.bleu, accent3: COL.orange, accent4: "4A4E8C",
    accent5: COL.bleuClair, accent6: COL.orangeClair, hlink: COL.bleu, folHlink: "4A4E8C",
  },
};

async function icone(nom, couleur) {
  const svg = ReactDOMServer.renderToStaticMarkup(
    React.createElement(fa[nom], { color: "#" + couleur, size: 256 })
  );
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}
async function png(fichier, densite) {
  const buf = densite
    ? await sharp(fichier, { density: densite }).png().toBuffer()
    : await sharp(fichier).png().toBuffer();
  const m = await sharp(buf).metadata();
  return { data: "image/png;base64," + buf.toString("base64"), ratio: m.width / m.height };
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625 pouces
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = "Projet Nova — packs pour petits commerçants";
  pres.author = "Nova";
  const C = pres.SchemeColor;

  // ---------- Dispositions ----------
  pres.defineSlideMaster({
    title: "TITRE",
    background: { color: C.text2 },
    objects: [
      { placeholder: { options: { name: "surtitre", type: "body", x: 0.6, y: 1.0, w: 8.8, h: 0.4, fontSize: 14, color: C.background2, bold: true, charSpacing: 2 }, text: "" } },
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.5, w: 8.8, h: 1.5, fontSize: 40, bold: true, color: C.background1, valign: "top", align: "left" }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.2, w: 8.8, h: 1.2, fontSize: 18, color: C.background2, valign: "top" }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "PARTIE",
    background: { color: C.accent1 },
    objects: [
      { placeholder: { options: { name: "numero", type: "body", x: 0.6, y: 1.3, w: 8.8, h: 0.8, fontSize: 54, bold: true, color: C.background1 }, text: "" } },
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 2.2, w: 8.8, h: 1.0, fontSize: 38, bold: true, color: C.background1, valign: "top", align: "left" }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.3, w: 8.8, h: 0.9, fontSize: 18, color: C.background1, valign: "top" }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENU",
    background: { color: C.background1 },
    margin: [0.5, 0.5, 0.6, 0.5],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.25, w: 9.0, h: 0.75, fontSize: 30, bold: true, color: C.text2, valign: "middle", align: "left" }, text: "" } },
      { text: { text: `Projet Nova · document interne · ${DATE}`, options: { x: 0.5, y: 5.22, w: 6, h: 0.3, fontSize: 10, color: COL.doux } } },
    ],
    slideNumber: { x: 9.0, y: 5.22, w: 0.5, h: 0.3, fontSize: 10, color: COL.doux, align: "right" },
  });

  // ---------- Icônes ----------
  const I = {};
  const liste = {
    livre: ["FaBookOpen", COL.nuit], tableur: ["FaTableCells", COL.vert], check: ["FaListCheck", COL.bleu],
    maj: ["FaRotate", COL.orange], peur: ["FaTriangleExclamation", COL.orange], temps: ["FaClock", COL.bleu],
    papier: ["FaFileLines", COL.doux], user: ["FaUserPlus", COL.vert], mobile: ["FaMobileScreen", COL.nuit],
    loupe: ["FaMagnifyingGlass", COL.bleu], bouclier: ["FaShieldHalved", COL.vert], euro: ["FaEuroSign", COL.vert],
    mail: ["FaEnvelope", COL.bleu], panier: ["FaCartShopping", COL.vert], cadeau: ["FaGift", COL.orange],
    page: ["FaFileLines", COL.nuit], briefcase: ["FaBriefcase", COL.nuit], users: ["FaUsers", COL.vert],
    camera: ["FaCamera", COL.orange], store: ["FaStore", COL.bleu], pen: ["FaPenToSquare", COL.nuit],
    lien: ["FaLink", COL.bleu], snack: ["FaBurger", COL.orange], scale: ["FaScaleBalanced", COL.nuit],
    blanc_livre: ["FaBookOpen", "FFFFFF"], blanc_tab: ["FaTableCells", "FFFFFF"], blanc_check: ["FaListCheck", "FFFFFF"], blanc_maj: ["FaRotate", "FFFFFF"],
  };
  for (const [k, [n, c]] of Object.entries(liste)) I[k] = await icone(n, c);

  const pageCouv = await png(path.join(IMG, "page-1.png"));
  const pageFroid = await png(path.join(IMG, "page-41.png"));
  const pageCheck = await png(path.join(IMG, "page-79.png"));

  // ---------- Petits outils de mise en page ----------
  const contenu = (titre, partie) => {
    const s = pres.addSlide({ masterName: "CONTENU", sectionTitle: partie });
    s.addText(titre, { placeholder: "title" });
    return s;
  };
  const carte = (s, x, y, w, h, fond, opts = {}) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
      x, y, w, h, rectRadius: 0.08, fill: { color: fond },
      line: { color: opts.ligne || fond, width: 1 }, objectName: opts.nom || "carte",
    });
  const texte = (s, t, o) => s.addText(t, Object.assign({ isTextBox: true, margin: 0, fontFace: "Calibri", color: COL.texte, valign: "top" }, o));
  const rond = (s, x, y, d, fond, ico) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fond }, line: { color: fond }, objectName: "pastille" });
    s.addImage({ data: ico, x: x + d * 0.25, y: y + d * 0.25, w: d * 0.5, h: d * 0.5, altText: "icône" });
  };
  const chiffre = (s, x, y, w, valeur, legende, couleur) => {
    texte(s, valeur, { x, y, w, h: 0.75, fontSize: 40, bold: true, color: couleur, align: "center", valign: "bottom" });
    texte(s, legende, { x, y: y + 0.8, w, h: 0.6, fontSize: 14, color: COL.doux, align: "center" });
  };
  const note = (s, t) => s.addNotes(t);
  const tableau = (s, lignes, o) => {
    const rows = lignes.map((l, i) =>
      l.map((c) => ({
        text: String(c),
        options: i === 0
          ? { bold: true, color: "FFFFFF", fill: { color: COL.nuit }, fontSize: o.fs || 13 }
          : { color: COL.texte, fill: { color: i % 2 ? "FFFFFF" : COL.gris }, fontSize: o.fs || 13 },
      }))
    );
    s.addTable(rows, Object.assign({ border: { type: "solid", pt: 0.5, color: COL.ligne }, fontFace: "Calibri", valign: "middle", margin: 0.06 }, o));
  };
  const axes = {
    catAxisLabelColor: COL.doux, valAxisLabelColor: COL.doux, catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt",
    dataLabelFontFace: "+mn-lt", titleFontFace: "+mn-lt", catAxisLabelFontSize: 12, valAxisLabelFontSize: 11,
    dataLabelFontSize: 12, dataLabelColor: COL.texte, valGridLine: { color: "E3E8EE", size: 0.5 }, catGridLine: { style: "none" },
    showLegend: false, showTitle: true, titleFontSize: 14, titleColor: COL.texte,
  };

  // =====================================================================
  // PARTIE 0 — Titre
  // =====================================================================
  pres.addSection({ title: "Introduction" });
  let s = pres.addSlide({ masterName: "TITRE", sectionTitle: "Introduction" });
  s.addText("PROJET NOVA · PRÉSENTATION À L'ÉQUIPE", { placeholder: "surtitre" });
  s.addText("Des packs pour aider les petits commerçants à être en règle", { placeholder: "title" });
  s.addText(`Le projet expliqué simplement, comme un business plan · ${DATE}`, { placeholder: "body" });
  note(s, "Bienvenue. Je vais vous présenter le projet du début à la fin : c'est quoi, pour qui, pourquoi ça peut marcher, combien ça peut rapporter, où on en est, et comment vous pouvez aider. Document interne : ne pas partager sans mon accord, rien n'est encore validé par Brahim (Orion).");

  s = contenu("Le projet en une phrase", "Introduction");
  carte(s, 0.5, 1.15, 9.0, 1.15, COL.bleuClair);
  texte(s, "« Tout ce que tu dois avoir en règle dans ton commerce (hygiène, salariés, sécurité), expliqué simplement, avec les fichiers déjà prêts. »",
    { x: 0.75, y: 1.25, w: 8.5, h: 0.95, fontSize: 20, italic: true, color: COL.nuit, valign: "middle" });
  chiffre(s, 0.5, 2.55, 2.9, "3", "ebooks courts par métier", COL.nuit);
  chiffre(s, 3.55, 2.55, 2.9, "39 €", "le pack complet (achat unique)", COL.vert);
  chiffre(s, 6.6, 2.55, 2.9, "Snack", "le premier métier", COL.orange);
  texte(s, "Ensuite : coiffeur, puis restaurant. 15 métiers sont listés dans le cahier des charges.",
    { x: 0.5, y: 4.45, w: 9.0, h: 0.4, fontSize: 14, color: COL.doux, align: "center" });
  note(s, "En une phrase : on vend des packs par métier. Chaque pack = 3 petits ebooks (hygiène, premier salarié, sécurité) + des fichiers Excel prêts à remplir. On commence par les snacks, puis coiffeurs, puis restaurants.");

  // =====================================================================
  // PARTIE 1 — Le produit
  // =====================================================================
  pres.addSection({ title: "1. Le produit" });
  s = pres.addSlide({ masterName: "PARTIE", sectionTitle: "1. Le produit" });
  s.addText("01", { placeholder: "numero" });
  s.addText("Le produit", { placeholder: "title" });
  s.addText("C'est quoi un ebook, et qu'est-ce qu'on vend exactement ?", { placeholder: "body" });

  s = contenu("C'est quoi un ebook ?", "1. Le produit");
  texte(s, [
    { text: "Un ebook, c'est un livre numérique.", options: { bold: true, breakLine: true } },
    { text: "Un fichier PDF qu'on achète en ligne, qu'on télécharge tout de suite, et qu'on lit sur son téléphone ou son ordinateur.", options: {} },
  ], { x: 0.5, y: 1.15, w: 9.0, h: 0.9, fontSize: 17 });
  const ebk = [
    [I.mobile, "Lu sur téléphone", "Nos clients lisent entre deux services. Phrases courtes, gros titres."],
    [I.euro, "Pas de stock", "On le fabrique une fois, on peut le vendre autant de fois qu'on veut."],
    [I.maj, "Facile à mettre à jour", "La loi change ? On corrige le fichier et on renvoie la nouvelle version."],
  ];
  ebk.forEach(([ic, t, d], i) => {
    const x = 0.5 + i * 3.05;
    carte(s, x, 2.25, 2.85, 2.7, COL.gris);
    rond(s, x + 0.25, 2.45, 0.7, "FFFFFF", ic);
    texte(s, t, { x: x + 0.25, y: 3.3, w: 2.4, h: 0.4, fontSize: 17, bold: true, color: COL.nuit });
    texte(s, d, { x: x + 0.25, y: 3.75, w: 2.4, h: 1.1, fontSize: 14 });
  });
  note(s, "Un ebook = un livre en PDF. Avantages pour nous : pas de stock, pas d'impression, et on peut le corriger facilement quand la loi change. Le gros du travail se fait une fois.");

  s = contenu("Ce qu'il y a dans un pack", "1. Le produit");
  const pack = [
    [I.blanc_livre, COL.nuit, "3 ebooks", "Hygiène · premier salarié · document unique et sécurité"],
    [I.blanc_tab, COL.vert, "8 fichiers Excel", "Relevés de températures, nettoyage, allergènes, planning, congés…"],
    [I.blanc_check, COL.bleu, "Check-lists", "À imprimer et à cocher, prêtes pour le contrôle"],
    [I.blanc_maj, COL.orange, "1 an de mises à jour", "La réglementation évolue, le client reçoit la nouvelle version"],
  ];
  pack.forEach(([ic, c, t, d], i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 1.2 + Math.floor(i / 2) * 1.9;
    carte(s, x, y, 4.4, 1.7, COL.gris);
    rond(s, x + 0.25, y + 0.45, 0.8, c, ic);
    texte(s, t, { x: x + 1.3, y: y + 0.3, w: 2.9, h: 0.45, fontSize: 19, bold: true, color: c });
    texte(s, d, { x: x + 1.3, y: y + 0.8, w: 2.9, h: 0.8, fontSize: 14 });
  });
  note(s, "Le pack Snack à 39 € contient tout ça. Les Excel ne sont pas des tableaux vides : ils calculent, ils mettent les cases en rouge quand il y a un problème, et il y a un exemple déjà rempli.");

  s = contenu("À quoi ça ressemble (ebook 1, déjà écrit)", "1. Le produit");
  const hP = 3.65;
  [[pageCouv, "La couverture (provisoire)"], [pageFroid, "Un chapitre avec un schéma"], [pageCheck, "Une check-list à cocher"]].forEach(([p, leg], i) => {
    const w = hP * p.ratio, x = 0.5 + i * 3.05 + (2.85 - w) / 2;
    s.addShape(pres.shapes.RECTANGLE, { x: x - 0.03, y: 1.12, w: w + 0.06, h: hP + 0.06, fill: { color: "FFFFFF" }, line: { color: COL.ligne, width: 1 }, shadow: { type: "outer", color: "000000", opacity: 0.15, blur: 4, offset: 2, angle: 90 }, objectName: "cadre page" });
    s.addImage({ data: p.data, x, y: 1.15, w, h: hP, altText: leg });
    texte(s, leg, { x: 0.5 + i * 3.05, y: 4.88, w: 2.85, h: 0.3, fontSize: 12, color: COL.doux, align: "center" });
  });
  note(s, "Voici de vraies pages de l'ebook 1 « Contrôle d'hygiène sans stress », 95 pages, 12 chapitres. La couverture définitive sera faite dans Canva.");

  // =====================================================================
  // PARTIE 2 — Le problème et le marché
  // =====================================================================
  pres.addSection({ title: "2. Problème et marché" });
  s = pres.addSlide({ masterName: "PARTIE", sectionTitle: "2. Problème et marché" });
  s.addText("02", { placeholder: "numero" });
  s.addText("Le problème et le marché", { placeholder: "title" });
  s.addText("Pourquoi un commerçant paierait pour ça ?", { placeholder: "body" });

  s = contenu("Le problème des petits commerçants", "2. Problème et marché");
  const pb = [
    [I.peur, "Peur des contrôles", "Hygiène, inspection du travail… et le résultat d'hygiène est publié en ligne (Alim'confiance)."],
    [I.temps, "Pas le temps", "Ils font tout eux-mêmes. Pas le temps de lire des textes de loi."],
    [I.papier, "Des modèles trop généraux", "Ce qui existe parle « d'entreprise », pas de friteuse ni de rush du midi."],
    [I.user, "Le premier salarié", "Contrat, déclaration, visite médicale… ils ne savent pas par où commencer."],
  ];
  pb.forEach(([ic, t, d], i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 1.2 + Math.floor(i / 2) * 1.9;
    carte(s, x, y, 4.4, 1.7, COL.gris);
    rond(s, x + 0.25, y + 0.25, 0.65, "FFFFFF", ic);
    texte(s, t, { x: x + 1.1, y: y + 0.3, w: 3.1, h: 0.45, fontSize: 18, bold: true, color: COL.nuit });
    texte(s, d, { x: x + 1.1, y: y + 0.78, w: 3.1, h: 0.85, fontSize: 14 });
  });
  note(s, "Le problème qu'on résout, tiré du cahier des charges. Point important : depuis 2017, les résultats des contrôles d'hygiène sont publics sur Alim'confiance. Un mauvais résultat, tout le monde peut le voir.");

  s = contenu("Notre client type : « Karim », gérant de snack", "2. Problème et marché");
  carte(s, 0.5, 1.15, 3.4, 3.85, COL.orangeClair);
  rond(s, 1.65, 1.35, 1.1, "FFFFFF", I.snack);
  texte(s, "Karim, ~35 ans", { x: 0.7, y: 2.6, w: 3.0, h: 0.4, fontSize: 19, bold: true, color: COL.orange, align: "center" });
  texte(s, "Snack ouvert depuis 2 ans. Veut embaucher son premier salarié. Lit tout sur son téléphone.", { x: 0.75, y: 3.05, w: 2.9, h: 1.2, fontSize: 14, align: "center" });
  texte(s, "Personnage inventé (persona), pas un vrai client.", { x: 0.7, y: 4.4, w: 3.0, h: 0.5, fontSize: 11, italic: true, color: COL.doux, align: "center" });
  texte(s, [
    { text: "Ses peurs", options: { bold: true, color: COL.nuit, breakLine: true } },
    { text: "Un contrôle surprise et un mauvais résultat affiché en ligne", options: { bullet: true, breakLine: true } },
    { text: "Se tromper dans l'embauche", options: { bullet: true, breakLine: true } },
    { text: "Ce qu'il n'a pas", options: { bold: true, color: COL.nuit, breakLine: true } },
    { text: "Document unique, plan de nettoyage écrit, tableau des allergènes", options: { bullet: true, breakLine: true } },
    { text: "Ce qui le décide à acheter", options: { bold: true, color: COL.nuit, breakLine: true } },
    { text: "Un exemple de snack comme le sien, un prix bas, un résultat rapide", options: { bullet: true, breakLine: true } },
    { text: "Ce qu'il dit", options: { bold: true, color: COL.nuit, breakLine: true } },
    { text: "« Dis-moi juste ce que je dois avoir si le contrôleur passe demain. »", options: { italic: true } },
  ], { x: 4.2, y: 1.15, w: 5.3, h: 3.9, fontSize: 14, paraSpaceAfter: 4 });
  note(s, "On écrit pour quelqu'un de précis. Karim est inventé : on ne l'utilise jamais comme témoignage. Il sert à garder le bon ton : simple, concret, sur téléphone.");

  s = contenu("Le marché : la restauration rapide en France", "2. Problème et marché");
  s.addChart(pres.charts.BAR, [{ name: "Entreprises", labels: ["2012", "2013", "2014", "2015", "2016"], values: [53566, 62982, 66915, 64128, 68947] }],
    Object.assign({}, axes, {
      x: 0.5, y: 1.1, w: 5.6, h: 3.9, barDir: "col", chartColors: [COL.nuit], showValue: true, dataLabelPosition: "outEnd",
      dataLabelFormatCode: "# ##0", valAxisLabelFormatCode: "# ##0", valAxisMinVal: 0,
      title: "Nombre d'entreprises « restauration de type rapide » (INSEE)",
    }));
  chiffre(s, 6.4, 1.2, 3.1, "68 947", "entreprises de restauration rapide en 2016", COL.nuit);
  carte(s, 6.4, 2.95, 3.1, 2.05, COL.bleuClair);
  texte(s, [
    { text: "À retenir", options: { bold: true, color: COL.bleu, breakLine: true } },
    { text: "Des dizaines de milliers de clients possibles, rien que pour le premier métier. Chiffre ancien (dernier de cette série INSEE) : à actualiser.", options: {} },
  ], { x: 6.6, y: 3.1, w: 2.75, h: 1.85, fontSize: 13 });
  texte(s, "Source : INSEE, série 010147649, code NAF 56.10C (consultée le 14/12/2026). Nombre d'entreprises, pas d'établissements.", { x: 0.5, y: 5.0, w: 9.0, h: 0.25, fontSize: 9, color: COL.doux });
  note(s, "Chiffre officiel de l'INSEE : environ 69 000 entreprises de restauration rapide en France en 2016. C'est le dernier chiffre de cette série, donc il date. Le but n'est pas de dire qu'on va toutes les toucher, mais que le marché est grand. Et on ajoutera d'autres métiers ensuite.");

  s = contenu("La concurrence : ce qui existe déjà", "2. Problème et marché");
  tableau(s, [
    ["Ce qui existe", "Prix affiché", "Ce que ça couvre"],
    ["Outils officiels (OiRA, fiches service-public…)", "Gratuit", "Un sujet à la fois, rien de pré-rempli"],
    ["Générateur de PMS en ligne + Excel", "49 € (puis 69 €)", "Hygiène seulement"],
    ["Kit PMS papier (classeur)", "129 € HT", "Hygiène seulement"],
    ["Applications HACCP", "~20 à 55 €/mois*", "Hygiène, avec abonnement"],
    ["Notre pack Snack", "39 € une fois", "Hygiène + salarié + sécurité"],
  ], { x: 0.5, y: 1.15, w: 5.4, colW: [2.5, 1.25, 1.65], fs: 12 });
  s.addChart(pres.charts.BAR, [{ name: "Prix", labels: ["Officiel", "Notre pack", "Générateur PMS", "Kit PMS (HT)"], values: [0, 39, 49, 129] }],
    Object.assign({}, axes, {
      x: 6.1, y: 1.1, w: 3.4, h: 3.5, barDir: "col", chartColors: ["8A94A0", COL.vert, COL.orange, COL.orange], showValue: true,
      dataLabelPosition: "outEnd", dataLabelFormatCode: "0 €", valAxisHidden: true, valGridLine: { style: "none" },
      title: "Prix d'achat unique (€)", catAxisLabelFontSize: 10,
    }));
  texte(s, "Prix relevés sur les sites des vendeurs le 11/12/2026. * Comparatif non vérifié sur les sites des éditeurs.", { x: 0.5, y: 4.85, w: 9.0, h: 0.3, fontSize: 9, color: COL.doux });
  note(s, "Personne ne fait les 3 sujets ensemble pour un snack. Les kits hygiène seuls coûtent 49 à 129 €. Nous, 39 € pour 3 sujets. Et on ne critique pas les outils officiels gratuits : on les cite, c'est nos sources.");

  s = contenu("Notre différence", "2. Problème et marché");
  tableau(s, [
    ["Ailleurs", "Chez nous"],
    ["Des modèles pour « toute entreprise »", "Un pack par métier, avec des exemples de snack"],
    ["Des textes juridiques longs", "Des phrases courtes, lisibles sur téléphone"],
    ["Des modèles vides", "Des exemples déjà remplis + le fichier vierge"],
    ["Un seul sujet à la fois", "Hygiène + salariés + sécurité dans un seul pack"],
    ["Des infos sans source ni date", "Chaque règle a sa source officielle et sa date"],
    ["Un abonnement mensuel", "Un achat unique, des fichiers qu'on garde"],
  ], { x: 0.5, y: 1.15, w: 9.0, colW: [4.0, 5.0], fs: 14 });
  note(s, "Ce qui nous rend différents. Le point le plus fort à mon avis : la fiabilité. Chaque règle a une source officielle, et quand on n'est pas sûr, on l'écrit (« À vérifier »).");

  // =====================================================================
  // PARTIE 3 — Le modèle économique
  // =====================================================================
  pres.addSection({ title: "3. Modèle économique" });
  s = pres.addSlide({ masterName: "PARTIE", sectionTitle: "3. Modèle économique" });
  s.addText("03", { placeholder: "numero" });
  s.addText("Comment on gagne de l'argent", { placeholder: "title" });
  s.addText("La gamme, les prix, la vente en ligne et le lien avec Orion.", { placeholder: "body" });

  s = contenu("La gamme et les prix", "3. Modèle économique");
  tableau(s, [
    ["Produit", "Contenu", "Prix", "Rôle"],
    ["Gratuit", "2 check-lists (contrôle d'hygiène, papiers)", "0 € contre un email", "Attirer des contacts"],
    ["Ebook seul", "1 ebook, sans les Excel", "14 €", "Porte d'entrée"],
    ["Pack Snack", "3 ebooks + 8 Excel + check-lists + 1 an de mises à jour", "39 €", "Produit principal"],
    ["Prix de lancement", "Le pack, la première semaine", "27 € (-30 %)", "Premières ventes et avis"],
    ["Plus tard", "Pack Pro (49-59 €), service « fait pour vous » (79-149 €)", "À décider", "Monter en gamme"],
  ], { x: 0.5, y: 1.15, w: 9.0, colW: [1.6, 4.1, 1.6, 1.7], fs: 13 });
  texte(s, "Prix validés le 11/12/2026 : ebook 14 €, pack 39 €, lancement 27 €.", { x: 0.5, y: 4.75, w: 9.0, h: 0.3, fontSize: 12, color: COL.doux });
  note(s, "Les prix sont validés. Logique : 3 ebooks seuls feraient 42 €, donc le pack à 39 € avec les Excel est clairement plus intéressant. Le gratuit sert à récupérer des emails.");

  s = contenu("Le parcours du client (le « tunnel de vente »)", "3. Modèle économique");
  const etapes = [
    [I.camera, "Il voit un post", "Facebook, Instagram, TikTok"],
    [I.cadeau, "Il prend le gratuit", "Check-list contre son email"],
    [I.mail, "Il reçoit des emails", "Conseils sur 10 jours"],
    [I.panier, "Il achète le pack", "Page de vente, 39 €"],
    [I.briefcase, "Il découvre Orion", "Pour la paperasse"],
  ];
  etapes.forEach(([ic, t, d], i) => {
    const x = 0.5 + i * 1.86;
    rond(s, x + 0.43, 1.35, 0.9, i === 3 ? COL.vertClair : COL.gris, ic);
    texte(s, t, { x, y: 2.4, w: 1.76, h: 0.6, fontSize: 15, bold: true, color: COL.nuit, align: "center" });
    texte(s, d, { x, y: 3.0, w: 1.76, h: 0.6, fontSize: 13, color: COL.doux, align: "center" });
    if (i < 4) s.addShape(pres.shapes.RIGHT_ARROW, { x: x + 1.48, y: 1.65, w: 0.3, h: 0.3, fill: { color: COL.ligne }, line: { color: COL.ligne }, objectName: "flèche" });
  });
  carte(s, 0.5, 3.85, 9.0, 1.1, COL.bleuClair);
  texte(s, [
    { text: "Outil choisi : Systeme.io, plan gratuit. ", options: { bold: true, color: COL.bleu } },
    { text: "Tout au même endroit (page, emails, paiement, envoi des fichiers), en français, et 0 % de commission. Limite du plan gratuit : 1 campagne d'emails, 1 automatisation, 1 code promo.", options: {} },
  ], { x: 0.75, y: 3.95, w: 8.5, h: 0.9, fontSize: 14, valign: "middle" });
  note(s, "Le chemin du client, du post sur les réseaux jusqu'à l'achat. Le gratuit est la clé : il nous donne l'email, et les emails font la vente. Systeme.io gère tout ça gratuitement au début.");

  s = contenu("Combien il nous reste sur une vente à 39 €", "3. Modèle économique");
  s.addChart(pres.charts.BAR, [{ name: "Reste", labels: ["Systeme.io (gratuit)", "Payhip (gratuit)", "Gumroad"], values: [38.15, 36.2, 33.5] }],
    Object.assign({}, axes, {
      x: 0.5, y: 1.1, w: 5.4, h: 3.8, barDir: "bar", chartColors: [COL.vert, "8A94A0", "8A94A0"], showValue: true,
      dataLabelPosition: "outEnd", dataLabelFormatCode: "0.00 €", valAxisMinVal: 0, valAxisMaxVal: 45, valAxisHidden: true,
      valGridLine: { style: "none" }, title: "Il reste environ… (€ par vente)", catAxisOrientation: "maxMin",
    }));
  carte(s, 6.2, 1.15, 3.3, 3.75, COL.gris);
  texte(s, [
    { text: "Comment c'est calculé", options: { bold: true, color: COL.nuit, breakLine: true } },
    { text: "Frais de carte bancaire : ~0,84 € par vente (carte européenne standard).", options: { bullet: true, breakLine: true } },
    { text: "Payhip prend 5 % en plus, Gumroad 10 % + 0,50 $.", options: { bullet: true, breakLine: true } },
    { text: "Gumroad : « environ 33 à 34 € ».", options: { bullet: true, breakLine: true } },
    { text: "Avant TVA, cotisations et impôts.", options: { bullet: true, bold: true } },
  ], { x: 6.4, y: 1.3, w: 2.95, h: 3.5, fontSize: 13, paraSpaceAfter: 6 });
  texte(s, "Tarifs relevés sur les pages officielles le 11/12/2026 (voir 00-strategie/plateformes-de-vente.md).", { x: 0.5, y: 4.95, w: 9.0, h: 0.25, fontSize: 9, color: COL.doux });
  note(s, "Avec Systeme.io, on garde presque tout : environ 38 € sur 39 €. Attention : c'est AVANT la TVA, les cotisations sociales et les impôts. Ça dépend du statut qu'on choisira, et ce n'est pas encore réglé.");

  s = contenu("Le lien avec Orion", "3. Modèle économique");
  carte(s, 0.5, 1.15, 4.35, 3.8, COL.gris);
  rond(s, 0.75, 1.35, 0.75, "FFFFFF", I.briefcase);
  texte(s, "Orion, c'est quoi ?", { x: 1.65, y: 1.5, w: 3.0, h: 0.45, fontSize: 18, bold: true, color: COL.nuit });
  texte(s, [
    { text: "Un outil en ligne de gestion pour indépendants et petites entreprises : contrats, paie, DSN, URSSAF, factures.", options: { breakLine: true } },
    { text: "29,99 € HT/mois, 7 jours d'essai gratuit.", options: { bold: true, breakLine: true } },
    { text: "Brahim (Orion) valide tout le projet.", options: {} },
  ], { x: 0.75, y: 2.3, w: 3.9, h: 2.5, fontSize: 14, paraSpaceAfter: 8 });
  carte(s, 5.15, 1.15, 4.35, 1.75, COL.vertClair);
  texte(s, [
    { text: "Le principe", options: { bold: true, color: COL.vert, breakLine: true } },
    { text: "L'ebook explique quoi faire. Orion aide à le faire. Chaque lien vers Orion est suivi, pour savoir combien d'essais viennent des ebooks.", options: {} },
  ], { x: 5.35, y: 1.25, w: 3.95, h: 1.6, fontSize: 14 });
  carte(s, 5.15, 3.05, 4.35, 1.9, COL.orangeClair);
  texte(s, [
    { text: "À négocier avec Brahim (par écrit)", options: { bold: true, color: COL.orange, breakLine: true } },
    { text: "Une commission par abonné", options: { bullet: true, breakLine: true } },
    { text: "Un mois offert aux acheteurs du pack", options: { bullet: true, breakLine: true } },
    { text: "Un partenariat affiché (« co-branding »)", options: { bullet: true } },
  ], { x: 5.35, y: 3.15, w: 3.95, h: 1.75, fontSize: 14 });
  note(s, "Orion est l'entreprise de mon oncle Brahim. Les ebooks renvoient vers Orion pour la paperasse. Rien n'est encore signé sur la contrepartie : commission, mois offert ou partenariat affiché. On le mettra par écrit.");

  // =====================================================================
  // PARTIE 4 — Les chiffres
  // =====================================================================
  pres.addSection({ title: "4. Les chiffres" });
  s = pres.addSlide({ masterName: "PARTIE", sectionTitle: "4. Les chiffres" });
  s.addText("04", { placeholder: "numero" });
  s.addText("Les chiffres : une simulation", { placeholder: "title" });
  s.addText("Des exemples de calcul pour comprendre, pas des promesses.", { placeholder: "body" });

  s = contenu("Simulation : combien ça peut rapporter ?", "4. Les chiffres");
  s.addChart(pres.charts.BAR, [{ name: "Par mois", labels: ["5 ventes / mois", "20 ventes / mois", "50 ventes / mois"], values: [191, 763, 1908] }],
    Object.assign({}, axes, {
      x: 0.5, y: 1.1, w: 5.0, h: 3.7, barDir: "col", chartColors: ["8A94A0", COL.bleu, COL.vert], showValue: true,
      dataLabelPosition: "outEnd", dataLabelFormatCode: "# ##0 €", valAxisHidden: true, valGridLine: { style: "none" },
      title: "Ce qui reste par mois (pack à 39 €, Systeme.io)",
    }));
  tableau(s, [
    ["Exemple", "Par mois", "Sur 12 mois"],
    ["5 ventes", "≈ 191 €", "≈ 2 289 €"],
    ["20 ventes", "≈ 763 €", "≈ 9 156 €"],
    ["50 ventes", "≈ 1 908 €", "≈ 22 890 €"],
  ], { x: 5.8, y: 1.2, w: 3.7, colW: [1.2, 1.2, 1.3], fs: 13 });
  carte(s, 5.8, 3.05, 3.7, 1.75, COL.rougeClair);
  texte(s, [
    { text: "Attention", options: { bold: true, color: COL.rouge, breakLine: true } },
    { text: "Ce ne sont pas des prévisions : on n'a encore aucune vente. Calcul : nombre de ventes × 38,15 €, avant TVA, cotisations et impôts.", options: {} },
  ], { x: 6.0, y: 3.15, w: 3.3, h: 1.6, fontSize: 13 });
  note(s, "Trois exemples pour comprendre l'ordre de grandeur : 5, 20 ou 50 ventes par mois. Ce ne sont PAS des objectifs ni des prévisions : on n'a encore rien vendu. On fixera des objectifs quand on aura la date de lancement et les premiers chiffres réels (emails collectés, ventes).");

  s = contenu("Ce que ça coûte", "4. Les chiffres");
  tableau(s, [
    ["Poste", "Coût", "Quand"],
    ["Plateforme de vente (Systeme.io)", "0 €", "Au démarrage"],
    ["Frais de carte bancaire", "~0,84 € par vente", "À chaque vente"],
    ["Plateforme, plan Startup", "17 €/mois", "Quand le plan gratuit ne suffit plus (2e pack)"],
    ["Statut, TVA, comptable", "À chiffrer", "Avant la première vente"],
    ["Notre temps", "Le vrai coût", "Écriture, mises à jour, réseaux sociaux"],
  ], { x: 0.5, y: 1.15, w: 6.0, colW: [2.5, 1.5, 2.0], fs: 13 });
  carte(s, 6.8, 1.15, 2.7, 3.7, COL.vertClair);
  rond(s, 7.7, 1.35, 0.9, "FFFFFF", I.euro);
  texte(s, "Un projet qui démarre presque sans argent", { x: 7.0, y: 2.4, w: 2.3, h: 0.9, fontSize: 16, bold: true, color: COL.vert, align: "center" });
  texte(s, "Le risque principal, c'est le temps passé, pas l'argent.", { x: 7.0, y: 3.35, w: 2.3, h: 1.2, fontSize: 14, align: "center" });
  note(s, "Bonne nouvelle : on peut démarrer presque gratuitement. Le coût qu'on doit encore chiffrer, c'est le statut juridique et la comptabilité (on voit ça avec un comptable ou Orion). Le vrai investissement, c'est notre temps.");

  // =====================================================================
  // PARTIE 5 — Où on en est
  // =====================================================================
  pres.addSection({ title: "5. Où on en est" });
  s = pres.addSlide({ masterName: "PARTIE", sectionTitle: "5. Où on en est" });
  s.addText("05", { placeholder: "numero" });
  s.addText("Où on en est", { placeholder: "title" });
  s.addText("Ce qui est fait, et comment on travaille.", { placeholder: "body" });

  s = contenu("L'avancement, phase par phase", "5. Où on en est");
  s.addChart(pres.charts.BAR, [{
    name: "Avancement",
    labels: ["0. Mise en place", "1. Stratégie", "2. Sources", "3. Gabarit", "4. Ebooks Snack", "5. Excel", "6. Gratuit", "7. Légal", "8. Export", "9. Vente", "10. Validation", "11. Lancement"],
    values: [100, 100, 100, 100, 36, 0, 0, 0, 0, 0, 0, 0],
  }], Object.assign({}, axes, {
    x: 0.5, y: 1.05, w: 6.0, h: 4.1, barDir: "bar", chartColors: [COL.vert], showValue: true, dataLabelPosition: "outEnd",
    dataLabelFormatCode: "0\"%\"", valAxisMinVal: 0, valAxisMaxVal: 115, valAxisHidden: true, valGridLine: { style: "none" },
    catAxisOrientation: "maxMin", catAxisLabelFontSize: 11, showTitle: false,
  }));
  carte(s, 6.8, 1.15, 2.7, 3.75, COL.gris);
  texte(s, [
    { text: "Comment lire", options: { bold: true, color: COL.nuit, breakLine: true } },
    { text: "Phases 0 à 3 : terminées et validées.", options: { bullet: true, breakLine: true } },
    { text: "Phase 4 : 12 chapitres écrits sur 33 (ebook 1 terminé, ebooks 2 et 3 à écrire).", options: { bullet: true, breakLine: true } },
    { text: "Phases 5 à 11 : pas commencées.", options: { bullet: true } },
  ], { x: 7.0, y: 1.3, w: 2.35, h: 3.5, fontSize: 13, paraSpaceAfter: 6 });
  note(s, "Le projet est découpé en 12 phases. Les 4 premières sont finies. On est dans la phase 4 (écrire les ebooks) : l'ebook 1 est terminé, il reste les ebooks 2 et 3. Ensuite : les Excel, le gratuit, le juridique, la mise en forme, la vente et le lancement.");

  s = contenu("L'ebook 1 en chiffres", "5. Où on en est");
  const st = [["95", "pages", COL.nuit], ["12", "chapitres", COL.bleu], ["62", "règles sourcées", COL.vert], ["25", "points encore à vérifier", COL.orange]];
  st.forEach(([v, l, c], i) => chiffre(s, 0.5 + i * 2.27, 1.25, 2.1, v, l, c));
  carte(s, 0.5, 3.0, 9.0, 1.9, COL.gris);
  texte(s, [
    { text: "« Contrôle d'hygiène sans stress » — version 0.9", options: { bold: true, color: COL.nuit, breakLine: true } },
    { text: "Qui contrôle · les niveaux de résultat · la formation · le plan de maîtrise sanitaire · les gestes · le froid · la traçabilité · le nettoyage · les allergènes · les nuisibles · la check-list · après un contrôle.", options: { breakLine: true } },
    { text: "Reste : relecture, validation par Brahim, et 5 points « À vérifier » dans le livre.", options: { italic: true, color: COL.doux } },
  ], { x: 0.75, y: 3.1, w: 8.5, h: 1.75, fontSize: 14, paraSpaceAfter: 6 });
  note(s, "L'ebook 1 est fini en version brouillon : 95 pages, 12 chapitres. Le projet compte 62 règles avec leur source officielle, et 25 points encore ouverts dans la liste à vérifier (dont 5 dans l'ebook 1).");

  s = contenu("Notre méthode : la fiabilité d'abord", "5. Où on en est");
  const regles = [
    [I.loupe, "Une source officielle pour chaque règle", "service-public, Légifrance, ministère de l'Agriculture, INRS…"],
    [I.pen, "Jamais de chiffre inventé", "Un doute ? On écrit « À VÉRIFIER » et on le note dans une liste."],
    [I.bouclier, "Pas de fausses promesses", "Jamais « 100 % conforme », pas de faux avis, pas de logo officiel."],
    [I.scale, "Une validation avant tout", "Brahim valide chaque contenu avant publication ou vente."],
  ];
  regles.forEach(([ic, t, d], i) => {
    const y = 1.15 + i * 0.97;
    rond(s, 0.5, y, 0.72, COL.gris, ic);
    texte(s, t, { x: 1.45, y: y + 0.02, w: 8.0, h: 0.38, fontSize: 17, bold: true, color: COL.nuit });
    texte(s, d, { x: 1.45, y: y + 0.4, w: 8.0, h: 0.38, fontSize: 14, color: COL.doux });
  });
  note(s, "C'est ce qui nous protège juridiquement et ce qui donne confiance aux clients. On préfère écrire « à vérifier » qu'inventer.");

  // =====================================================================
  // PARTIE 6 — La suite
  // =====================================================================
  pres.addSection({ title: "6. La suite" });
  s = pres.addSlide({ masterName: "PARTIE", sectionTitle: "6. La suite" });
  s.addText("06", { placeholder: "numero" });
  s.addText("La suite, et votre place dans le projet", { placeholder: "title" });
  s.addText("Ce qu'il reste à faire, les risques, et comment vous pouvez aider.", { placeholder: "body" });

  s = contenu("La feuille de route jusqu'au lancement", "6. La suite");
  const route = [
    ["Ebooks 2 et 3", "Premier salarié, document unique"], ["Fichiers Excel", "8 fichiers + tests"], ["Gratuit", "2 check-lists"],
    ["Juridique", "Statut, TVA, CGV"], ["Mise en forme", "Couvertures, PDF, PowerPoint"], ["Vente", "Page, emails, posts"], ["Lancement", "Prix -30 % une semaine"],
  ];
  s.addShape(pres.shapes.LINE, { x: 0.8, y: 2.05, w: 8.4, h: 0, line: { color: COL.ligne, width: 3 }, objectName: "ligne du temps" });
  route.forEach(([t, d], i) => {
    const x = 0.5 + i * 1.3;
    s.addShape(pres.shapes.OVAL, { x: x + 0.42, y: 1.8, w: 0.5, h: 0.5, fill: { color: i === 6 ? COL.vert : COL.nuit }, line: { color: "FFFFFF", width: 2 }, objectName: "étape" });
    texte(s, String(i + 1), { x: x + 0.42, y: 1.8, w: 0.5, h: 0.5, fontSize: 14, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    texte(s, t, { x, y: 2.5, w: 1.34, h: 0.55, fontSize: 14, bold: true, color: COL.nuit, align: "center" });
    texte(s, d, { x, y: 3.05, w: 1.34, h: 0.8, fontSize: 12, color: COL.doux, align: "center" });
  });
  carte(s, 0.5, 4.1, 9.0, 0.85, COL.bleuClair);
  texte(s, "Pas encore de date de lancement : elle dépend du temps que chacun peut donner par semaine.", { x: 0.75, y: 4.15, w: 8.5, h: 0.75, fontSize: 14, valign: "middle" });
  note(s, "Les grandes étapes jusqu'au lancement. Je n'ai pas mis de dates exprès : on les fixera ensemble selon le temps que chacun a.");

  s = contenu("Les risques, et ce qu'on fait contre", "6. La suite");
  tableau(s, [
    ["Risque", "Ce qu'on fait"],
    ["Une erreur dans une règle", "Sources officielles, liste « à vérifier », avertissement, relecture"],
    ["Vendre sans statut ni TVA réglés", "Statut et TVA vus avec un comptable ou Orion avant la 1re vente"],
    ["Pas assez de ventes", "Check-lists gratuites, testeurs, emails, posts réguliers"],
    ["La loi change", "Mises à jour 1 an, relecture des sources tous les 6 mois"],
    ["Malentendu avec Orion ou entre nous", "Tout mettre par écrit (rôles, argent, partenariat)"],
  ], { x: 0.5, y: 1.15, w: 9.0, colW: [3.3, 5.7], fs: 14 });
  note(s, "Les principaux risques. Le plus important pour nous : ne rien vendre tant que le statut et la TVA ne sont pas réglés, et tout écrire noir sur blanc entre nous et avec Orion.");

  s = contenu("Comment vous pouvez aider", "6. La suite");
  const aides = [
    [I.pen, "Relire et tester", "Lire les ebooks, tester les fichiers Excel, dire ce qui n'est pas clair."],
    [I.store, "Trouver des testeurs", "Des gérants de snack qui acceptent de donner leur avis."],
    [I.camera, "Créer du contenu", "Posts, vidéos courtes, visuels Canva pour les réseaux."],
    [I.users, "Prospecter", "Parler du gratuit aux commerçants autour de nous."],
  ];
  aides.forEach(([ic, t, d], i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 1.15 + Math.floor(i / 2) * 1.55;
    carte(s, x, y, 4.4, 1.4, COL.gris);
    rond(s, x + 0.2, y + 0.33, 0.72, "FFFFFF", ic);
    texte(s, t, { x: x + 1.1, y: y + 0.2, w: 3.1, h: 0.4, fontSize: 17, bold: true, color: COL.nuit });
    texte(s, d, { x: x + 1.1, y: y + 0.62, w: 3.1, h: 0.75, fontSize: 13 });
  });
  carte(s, 0.5, 4.3, 9.0, 0.7, COL.orangeClair);
  texte(s, "À décider ensemble, et par écrit : qui fait quoi, combien de temps, et comment on partage ce que ça rapporte.", { x: 0.75, y: 4.33, w: 8.5, h: 0.64, fontSize: 14, bold: true, color: COL.orange, valign: "middle" });
  note(s, "Voici les rôles possibles. Rien n'est imposé : dites-moi ce qui vous plaît et combien de temps vous avez. On écrira ensemble comment on partage le travail et l'argent, pour éviter les malentendus.");

  s = contenu("Les décisions qu'il reste à prendre", "6. La suite");
  tableau(s, [
    ["Question", "Avec qui"],
    ["Le nom de la collection et les couleurs", "Toute l'équipe"],
    ["Le statut pour encaisser et la TVA", "Comptable ou Orion"],
    ["La contrepartie avec Orion", "Brahim"],
    ["Les rôles et le partage entre nous", "Toute l'équipe"],
    ["La date de lancement", "Toute l'équipe"],
    ["Les testeurs (gérants de snack)", "Toute l'équipe"],
  ], { x: 0.5, y: 1.15, w: 6.0, colW: [3.9, 2.1], fs: 14 });
  carte(s, 6.8, 1.15, 2.7, 3.75, COL.vertClair);
  rond(s, 7.7, 1.35, 0.9, "FFFFFF", I.check);
  texte(s, "Prochaine étape", { x: 7.0, y: 2.4, w: 2.3, h: 0.45, fontSize: 17, bold: true, color: COL.vert, align: "center" });
  texte(s, "Relire l'ebook 1, le montrer à Brahim, puis écrire l'ebook 2 (le premier salarié).", { x: 7.0, y: 2.9, w: 2.3, h: 1.9, fontSize: 13, align: "center" });
  note(s, "Pour finir : voici les questions encore ouvertes. Certaines, on peut les trancher aujourd'hui ensemble (nom, rôles, date). D'autres demandent un comptable ou Brahim.");

  s = contenu("Petit lexique", "6. La suite");
  tableau(s, [
    ["Mot", "En clair"],
    ["Ebook", "Livre numérique, en PDF"],
    ["Pack", "3 ebooks + fichiers Excel + check-lists"],
    ["Tunnel de vente", "Le chemin du client : post → gratuit → emails → achat"],
    ["Lien suivi (UTM)", "Un lien qui dit d'où vient le visiteur"],
    ["DDPP", "Le service de l'État qui contrôle l'hygiène"],
    ["PMS", "Plan de maîtrise sanitaire : le dossier hygiène du commerce"],
    ["DUERP", "Document unique : la liste des risques pour les salariés"],
    ["BP", "Business plan : le plan du projet, avec les chiffres"],
  ], { x: 0.5, y: 1.1, w: 9.0, colW: [2.4, 6.6], fs: 13 });
  note(s, "Les mots qu'on utilise souvent dans le projet. Gardez cette page sous la main.");

  await pres.writeFile({ fileName: SORTIE });
  if (APPLY_THEME) await APPLY_THEME(SORTIE, THEME);
  console.log("PPTX :", SORTIE);
})();
