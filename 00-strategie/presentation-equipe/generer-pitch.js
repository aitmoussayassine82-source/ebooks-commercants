// Présentation n° 2 : le « pitch » pour donner envie à l'équipe + présentation de la check-list.
// Même commande que generer-presentation.js (voir README.md).
// Règle : aucun chiffre inventé. Les calculs sont signalés comme des exemples.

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
const SORTIE = path.join(__dirname, "pitch-equipe-nova.pptx");
const DATE = "14/12/2026";

const COL = {
  nuit: "1F3A5F", vert: "2E7D5B", bleu: "2B6CB0", orange: "C05621", rouge: "B3261E", jaune: "B7791F",
  texte: "1E2329", doux: "5B6672", gris: "F4F6F8", ligne: "C9D1DA",
  vertClair: "E9F6EF", bleuClair: "EBF4FC", orangeClair: "FDF0E7", rougeClair: "FBE3E1", ciel: "CADCFC",
};
const THEME = {
  name: "Projet Nova pitch",
  headFontFace: "Calibri",
  bodyFontFace: "Calibri",
  colors: {
    dk1: COL.texte, lt1: "FFFFFF", dk2: COL.nuit, lt2: "EEF2F6",
    accent1: COL.vert, accent2: COL.bleu, accent3: COL.orange, accent4: "4A4E8C",
    accent5: COL.bleuClair, accent6: COL.orangeClair, hlink: COL.bleu, folHlink: "4A4E8C",
  },
};

async function icone(nom, couleur) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(fa[nom], { color: "#" + couleur, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}
async function png(fichier, densite) {
  const buf = densite ? await sharp(fichier, { density: densite }).png().toBuffer() : await sharp(fichier).png().toBuffer();
  const m = await sharp(buf).metadata();
  return { data: "image/png;base64," + buf.toString("base64"), ratio: m.width / m.height };
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = "Projet Nova — pourquoi nous rejoindre";
  pres.author = "Nova";
  const C = pres.SchemeColor;

  // ---------- Dispositions ----------
  pres.defineSlideMaster({
    title: "SOMBRE",
    background: { color: C.text2 },
    objects: [
      { placeholder: { options: { name: "surtitre", type: "body", x: 0.6, y: 0.9, w: 8.8, h: 0.4, fontSize: 14, color: COL.ciel, bold: true, charSpacing: 2 }, text: "" } },
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.4, w: 8.8, h: 1.7, fontSize: 40, bold: true, color: C.background1, valign: "top", align: "left" }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.3, w: 8.8, h: 1.3, fontSize: 18, color: C.background2, valign: "top" }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENU",
    background: { color: C.background1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.25, w: 9.0, h: 0.75, fontSize: 30, bold: true, color: C.text2, valign: "middle", align: "left" }, text: "" } },
      { text: { text: `Projet Nova · document interne · ${DATE}`, options: { x: 0.5, y: 5.22, w: 6, h: 0.3, fontSize: 10, color: COL.doux } } },
    ],
    slideNumber: { x: 9.0, y: 5.22, w: 0.5, h: 0.3, fontSize: 10, color: COL.doux, align: "right" },
  });

  // ---------- Icônes et images ----------
  const I = {};
  const liste = {
    porte: ["FaDoorOpen", "FFFFFF"], horloge: ["FaClock", COL.orange],
    papiers: ["FaFolderOpen", COL.nuit], froid: ["FaSnowflake", COL.bleu], camion: ["FaTruck", COL.vert],
    eponge: ["FaSprayCanSparkles", COL.bleu], allergie: ["FaWheatAwn", COL.jaune], souris: ["FaBug", COL.orange],
    equipe: ["FaUsers", COL.vert], check: ["FaSquareCheck", COL.vert], calme: ["FaFaceSmile", COL.vert],
    suivre: ["FaPersonWalking", COL.bleu], montrer: ["FaFolderOpen", COL.nuit], franc: ["FaHandshake", COL.vert],
    note: ["FaPenToSquare", COL.orange], globe: ["FaGlobe", COL.bleu],
    fusee: ["FaRocket", COL.vert], euro: ["FaEuroSign", COL.vert], multi: ["FaLayerGroup", COL.bleu],
    maj: ["FaRotate", COL.orange], orion: ["FaBriefcase", COL.nuit], livre: ["FaBookOpen", COL.nuit],
    cible: ["FaBullseye", COL.orange], canva: ["FaPalette", COL.orange], tel: ["FaMobileScreen", COL.bleu],
    cv: ["FaIdCard", COL.nuit], vente: ["FaCartShopping", COL.vert], store: ["FaStore", COL.bleu],
    camera: ["FaCamera", COL.orange], pen: ["FaPenToSquare", COL.nuit], cadeau: ["FaGift", COL.orange],
    mail: ["FaEnvelope", COL.bleu], panier: ["FaCartShopping", COL.vert], mallette: ["FaBriefcase", COL.nuit],
    warn1: ["FaCircleExclamation", COL.jaune], warn2: ["FaEye", COL.orange], warn3: ["FaFileSignature", COL.rouge], warn4: ["FaLock", COL.rouge],
  };
  for (const [k, [n, c]] of Object.entries(liste)) I[k] = await icone(n, c);
  const jauge = await png(path.join(SVG, "jauge-niveaux-hygiene.svg"), 220);
  const classeur = await png(path.join(SVG, "classeur-controle.svg"), 220);

  // ---------- Outils ----------
  const contenu = (titre, partie) => {
    const s = pres.addSlide({ masterName: "CONTENU", sectionTitle: partie });
    s.addText(titre, { placeholder: "title" });
    return s;
  };
  const sombre = (partie, sur, titre, corps) => {
    const s = pres.addSlide({ masterName: "SOMBRE", sectionTitle: partie });
    s.addText(sur, { placeholder: "surtitre" });
    s.addText(titre, { placeholder: "title" });
    if (corps) s.addText(corps, { placeholder: "body" });
    return s;
  };
  const carte = (s, x, y, w, h, fond, nom) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fond }, line: { color: fond, width: 1 }, objectName: nom || "carte" });
  const texte = (s, t, o) => s.addText(t, Object.assign({ isTextBox: true, margin: 0, color: COL.texte, valign: "top" }, o));
  const rond = (s, x, y, d, fond, ico) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fond }, line: { color: fond }, objectName: "pastille" });
    s.addImage({ data: ico, x: x + d * 0.25, y: y + d * 0.25, w: d * 0.5, h: d * 0.5, altText: "icône" });
  };
  const caseCochee = (s, x, y, coche) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 0.2, h: 0.2, rectRadius: 0.03, fill: { color: coche ? COL.vert : "FFFFFF" }, line: { color: coche ? COL.vert : COL.doux, width: 1 }, objectName: "case à cocher" });
    if (coche) texte(s, "✓", { x, y: y - 0.02, w: 0.2, h: 0.22, fontSize: 12, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
  };
  const note = (s, t) => s.addNotes(t);
  const axes = {
    catAxisLabelColor: COL.doux, valAxisLabelColor: COL.doux, catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt",
    dataLabelFontFace: "+mn-lt", titleFontFace: "+mn-lt", catAxisLabelFontSize: 12, valAxisLabelFontSize: 11,
    dataLabelFontSize: 12, dataLabelColor: COL.texte, valGridLine: { style: "none" }, catGridLine: { style: "none" },
    showLegend: false, showTitle: true, titleFontSize: 14, titleColor: COL.texte, valAxisHidden: true,
  };

  // =====================================================================
  // 1. L'accroche
  // =====================================================================
  pres.addSection({ title: "L'accroche" });
  let s = sombre("L'accroche", "PROJET NOVA · PRÉSENTATION N° 2", "Pourquoi ce projet peut marcher, et pourquoi je veux le faire avec vous",
    `Avec la présentation de notre arme principale : la check-list · ${DATE}`);
  note(s, "Cette deuxième présentation est plus courte. Le but : vous montrer pourquoi j'y crois, et vous présenter la check-list, qui est le cœur de ce qu'on va donner gratuitement pour attirer les clients.");

  s = sombre("L'accroche", "IMAGINE…", "Mardi, 12 h 30. Le snack est plein. Un contrôleur entre.",
    "Pas de rendez-vous, pas de coup de fil. Les fiches sont dans la voiture. L'équipier qui sait tout est en congé.");
  rond(s, 8.4, 4.2, 0.9, COL.orange, I.porte);
  texte(s, "Scène inventée pour illustrer. Les contrôles sans prévenir, eux, sont réels.", { x: 0.6, y: 4.75, w: 7.5, h: 0.3, fontSize: 11, italic: true, color: COL.ciel });
  note(s, "C'est la scène qui ouvre le chapitre 11 de l'ebook. Elle est inventée, mais la règle est vraie : les contrôles d'hygiène se font sans prévenir, pendant les heures d'ouverture. C'est la peur numéro 1 des gérants de snack.");

  s = contenu("Ce qu'il risque, du plus léger au plus grave", "L'accroche");
  const risques = [
    [I.warn1, "Un avertissement", COL.jaune, "FFF6E0"],
    [I.warn2, "Un mauvais niveau sur Alim'confiance, visible par tous", COL.orange, COL.orangeClair],
    [I.warn3, "Un procès-verbal", COL.rouge, COL.rougeClair],
    [I.warn4, "Au pire, la fermeture", COL.rouge, "F6CFCB"],
  ];
  risques.forEach(([ic, t, c, f], i) => {
    const x = 0.5 + i * 2.27, h = 1.5 + i * 0.6, y = 4.95 - h;
    carte(s, x, y, 2.12, h, f, "marche");
    rond(s, x + 0.66, y + 0.2, 0.8, "FFFFFF", ic);
    texte(s, t, { x: x + 0.15, y: y + 1.1, w: 1.82, h: 0.9, fontSize: 15, bold: true, color: c, align: "center" });
  });
  note(s, "Les 4 marches, tirées des sources officielles (service-public, ministère de l'Agriculture). Je ne donne pas de montant d'amende : on ne cite que ce qui est vérifié.");

  s = contenu("Et le résultat est public, pendant 1 an", "L'accroche");
  const hJ = 3.9, wJ = hJ * jauge.ratio;
  s.addImage({ data: jauge.data, x: 0.5, y: 1.1, w: wJ, h: hJ, altText: "Les 4 niveaux d'hygiène d'Alim'confiance" });
  carte(s, 0.7 + wJ, 1.15, 9.5 - (0.7 + wJ), 3.8, COL.gris);
  rond(s, 0.95 + wJ, 1.35, 0.75, "FFFFFF", I.globe);
  texte(s, [
    { text: "Alim'confiance", options: { bold: true, fontSize: 18, color: COL.nuit, breakLine: true } },
    { text: "Le site officiel qui publie le résultat de chaque contrôle d'hygiène. N'importe quel client peut le consulter sur son téléphone, avant de choisir où manger.", options: { breakLine: true } },
    { text: "Pour un gérant, c'est sa réputation en jeu.", options: { bold: true, color: COL.orange } },
  ], { x: 0.95 + wJ, y: 2.25, w: 9.25 - (0.95 + wJ), h: 2.6, fontSize: 14, paraSpaceAfter: 8 });
  note(s, "C'est ce qui rend le sujet urgent pour nos clients : le niveau d'hygiène est publié en ligne pendant 1 an après le contrôle. Un client qui hésite entre deux snacks peut regarder. Source : ministère de l'Agriculture et service-public (fiche F34201).");

  // =====================================================================
  // 2. La check-list
  // =====================================================================
  pres.addSection({ title: "La check-list" });
  s = sombre("La check-list", "NOTRE RÉPONSE", "Une check-list. 30 minutes par semaine.",
    "Le gérant fait le contrôle lui-même, chaque semaine. Le jour où le vrai contrôleur arrive, c'est une formalité.");
  rond(s, 8.4, 4.2, 0.9, COL.vert, await icone("FaListCheck", "FFFFFF"));
  note(s, "Voilà l'idée simple : au lieu de stresser la veille d'un contrôle qui ne prévient pas, le gérant fait son propre contrôle chaque semaine, à jour fixe. C'est le chapitre 11 de l'ebook 1.");

  s = contenu("La check-list en 7 blocs, 27 points à cocher", "La check-list");
  const blocs = [
    [I.papiers, "1. Les papiers", "Déclaration, formation hygiène, plan sanitaire, classeur au snack", 4],
    [I.froid, "2. Le froid", "Thermomètres, fiches de températures, rien de périmé", 4],
    [I.camion, "3. Les livraisons", "Fournisseurs, bons de livraison, étiquettes, origine des viandes", 4],
    [I.eponge, "4. Le nettoyage", "Plan affiché, bons produits, huile, hottes, bac à graisse", 5],
    [I.allergie, "5. Les allergènes", "Tableau à jour, aussi sur les plateformes en ligne", 2],
    [I.souris, "6. Les nuisibles", "Contrat, aucune trace, poubelles fermées", 3],
    [I.equipe, "7. L'équipe", "Tenues, lavage des mains, marche en avant, classeur connu", 5],
  ];
  blocs.forEach(([ic, t, d, n], i) => {
    const col = i % 4, lig = Math.floor(i / 4);
    const x = 0.5 + col * 2.27, y = 1.15 + lig * 1.95;
    carte(s, x, y, 2.12, 1.8, COL.gris);
    rond(s, x + 0.15, y + 0.15, 0.6, "FFFFFF", ic);
    texte(s, `${n} pts`, { x: x + 1.2, y: y + 0.27, w: 0.77, h: 0.35, fontSize: 13, bold: true, color: COL.vert, align: "right" });
    texte(s, t, { x: x + 0.15, y: y + 0.85, w: 1.85, h: 0.35, fontSize: 15, bold: true, color: COL.nuit });
    texte(s, d, { x: x + 0.15, y: y + 1.18, w: 1.85, h: 0.6, fontSize: 11, color: COL.doux });
  });
  carte(s, 0.5 + 3 * 2.27, 1.15 + 1.95, 2.12, 1.8, COL.nuit, "carte total");
  texte(s, "30 min", { x: 0.5 + 3 * 2.27, y: 3.3, w: 2.12, h: 0.7, fontSize: 34, bold: true, color: "FFFFFF", align: "center" });
  texte(s, "chaque semaine, à jour fixe", { x: 0.65 + 3 * 2.27, y: 4.05, w: 1.82, h: 0.6, fontSize: 13, color: COL.ciel, align: "center" });
  note(s, "La check-list complète, chapitre 11 de l'ebook. 7 blocs, 27 points en tout. Chaque bloc renvoie au chapitre qui explique le pourquoi. Tout vient du guide officiel de la restauration rapide (2024) et des fiches service-public.");

  s = contenu("À quoi ça ressemble, concrètement", "La check-list");
  // Maquette d'une page imprimée
  s.addShape(pres.shapes.RECTANGLE, { x: 0.5, y: 1.1, w: 4.3, h: 3.95, fill: { color: "FFFFFF" }, line: { color: COL.ligne, width: 1 }, shadow: { type: "outer", color: "000000", opacity: 0.18, blur: 5, offset: 2, angle: 90 }, objectName: "page imprimée" });
  texte(s, "2. Le froid", { x: 0.75, y: 1.25, w: 3.8, h: 0.35, fontSize: 16, bold: true, color: COL.bleu });
  const items = [
    ["Un thermomètre dans la chambre froide", true],
    ["Fiches de températures du jour", true],
    ["Chaque frigo à la bonne température", false],
    ["Rien de périmé, entamés étiquetés", true],
  ];
  items.forEach(([t, c], i) => { caseCochee(s, 0.75, 1.75 + i * 0.42, c); texte(s, t, { x: 1.05, y: 1.72 + i * 0.42, w: 3.0, h: 0.35, fontSize: 13 }); });
  texte(s, "6. Les nuisibles", { x: 0.75, y: 3.5, w: 3.8, h: 0.35, fontSize: 16, bold: true, color: COL.orange });
  [["Contrat + fiches de passage", true], ["Aucune trace derrière les frigos", true], ["Poubelles fermées", false]].forEach(([t, c], i) => {
    caseCochee(s, 0.75, 3.95 + i * 0.36, c); texte(s, t, { x: 1.05, y: 3.92 + i * 0.36, w: 3.0, h: 0.32, fontSize: 13 });
  });
  // La règle du post-it
  s.addShape(pres.shapes.RECTANGLE, { x: 4.15, y: 3.45, w: 1.35, h: 1.15, fill: { color: "FFE680" }, line: { color: "E6C84F", width: 0.5 }, rotate: 4, shadow: { type: "outer", color: "000000", opacity: 0.2, blur: 3, offset: 2, angle: 90 }, objectName: "post-it" });
  texte(s, "À régler cette semaine : frigo 2 à +6 °C", { x: 4.23, y: 3.55, w: 1.2, h: 0.95, fontSize: 12, bold: true, color: "5A4A00", rotate: 4, align: "center", valign: "middle" });
  texte(s, [
    { text: "Comment on l'utilise", options: { bold: true, color: COL.nuit, fontSize: 18, breakLine: true } },
    { text: "On imprime les pages.", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "Le lundi avant l'ouverture, on fait le tour du snack et on coche.", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "Ce qui n'est pas coché va sur un post-it.", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "On le règle dans la semaine.", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "Exemple inventé, mais c'est exactement la méthode de l'ebook.", options: { italic: true, color: COL.doux, fontSize: 12 } },
  ], { x: 5.85, y: 1.2, w: 3.65, h: 3.8, fontSize: 15, paraSpaceAfter: 8 });
  note(s, "Voici à quoi ressemble une page imprimée : des cases à cocher, des phrases courtes. Le gérant fait le tour, coche, et note sur un post-it ce qui ne va pas. C'est simple, et c'est ça qui plaît.");

  s = contenu("Le classeur « contrôle » : tout au même endroit", "La check-list");
  const hC = 3.95, wC = hC * classeur.ratio;
  s.addImage({ data: classeur.data, x: 0.5, y: 1.1, w: wC, h: hC, altText: "Le classeur contrôle en 8 onglets" });
  const xC = 0.9 + wC;
  carte(s, xC, 1.15, 9.5 - xC, 3.8, COL.vertClair);
  texte(s, [
    { text: "Pourquoi c'est malin", options: { bold: true, fontSize: 18, color: COL.vert, breakLine: true } },
    { text: "Le contrôleur demande des papiers : tout est dans un seul classeur.", options: { bullet: true, breakLine: true } },
    { text: "Les 8 onglets suivent la liste officielle des documents demandés.", options: { bullet: true, breakLine: true } },
    { text: "Toute l'équipe sait où il est, même quand le patron n'est pas là.", options: { bullet: true, breakLine: true } },
    { text: "Les fichiers Excel du pack remplissent ces onglets.", options: { bullet: true } },
  ], { x: xC + 0.25, y: 1.3, w: 9.5 - xC - 0.45, h: 3.5, fontSize: 14, paraSpaceAfter: 8 });
  note(s, "Le classeur en 8 onglets. C'est un schéma de l'ebook, construit d'après la liste des documents que le contrôleur peut demander (service-public F32189) et le guide officiel. Et nos fichiers Excel servent à remplir ces onglets : c'est là que le pack payant prend tout son sens.");

  s = contenu("Le jour du contrôle : 5 réflexes", "La check-list");
  const reflexes = [
    [I.calme, "Rester calme et poli", "Le contrôleur fait son travail."],
    [I.suivre, "L'accompagner", "Répondre simplement."],
    [I.montrer, "Montrer le classeur", "Tout est au même endroit."],
    [I.franc, "Ne rien cacher", "Si un papier manque, le dire."],
    [I.note, "Noter les remarques", "Pour corriger vite."],
  ];
  reflexes.forEach(([ic, t, d], i) => {
    const x = 0.5 + i * 1.82;
    carte(s, x, 1.2, 1.7, 3.0, COL.gris);
    rond(s, x + 0.43, 1.4, 0.84, "FFFFFF", ic);
    texte(s, t, { x: x + 0.1, y: 2.45, w: 1.5, h: 0.7, fontSize: 15, bold: true, color: COL.nuit, align: "center" });
    texte(s, d, { x: x + 0.1, y: 3.2, w: 1.5, h: 0.8, fontSize: 13, color: COL.doux, align: "center" });
  });
  carte(s, 0.5, 4.4, 9.0, 0.6, COL.bleuClair);
  texte(s, "Et si le résultat est mauvais ? Le chapitre 12 explique quoi faire ensuite, étape par étape.", { x: 0.75, y: 4.43, w: 8.5, h: 0.54, fontSize: 14, valign: "middle", color: COL.nuit });
  note(s, "La fin du chapitre 11 : les bons réflexes le jour J. Puis le chapitre 12 couvre l'après-contrôle si ça se passe mal.");

  s = contenu("La check-list, c'est notre aimant à clients", "La check-list");
  const etapes = [
    [I.cadeau, "Gratuit", "Une version courte : « Prêt pour le contrôle d'hygiène »"],
    [I.mail, "Son email", "Le gérant la reçoit contre son adresse email"],
    [I.livre, "10 jours de conseils", "Des emails utiles, qui donnent confiance"],
    [I.panier, "Le pack à 39 €", "Ebooks + Excel pour aller au bout"],
    [I.mallette, "Orion", "Pour la paperasse, essai gratuit 7 jours"],
  ];
  etapes.forEach(([ic, t, d], i) => {
    const x = 0.5 + i * 1.86;
    rond(s, x + 0.43, 1.3, 0.9, i === 0 ? COL.orangeClair : COL.gris, ic);
    texte(s, t, { x, y: 2.35, w: 1.76, h: 0.4, fontSize: 15, bold: true, color: COL.nuit, align: "center" });
    texte(s, d, { x: x + 0.05, y: 2.8, w: 1.66, h: 0.9, fontSize: 12, color: COL.doux, align: "center" });
    if (i < 4) s.addShape(pres.shapes.RIGHT_ARROW, { x: x + 1.48, y: 1.6, w: 0.3, h: 0.3, fill: { color: COL.ligne }, line: { color: COL.ligne }, objectName: "flèche" });
  });
  carte(s, 0.5, 3.9, 9.0, 1.05, COL.orangeClair);
  texte(s, [
    { text: "Pourquoi ça marche : ", options: { bold: true, color: COL.orange } },
    { text: "on donne d'abord quelque chose d'utile, gratuitement. Le gérant voit la qualité, il a confiance, et le pack devient la suite logique. Version gratuite à créer (phase 6).", options: {} },
  ], { x: 0.75, y: 3.98, w: 8.5, h: 0.9, fontSize: 14, valign: "middle" });
  note(s, "La check-list gratuite sera une version courte de celle de l'ebook. On la donne contre un email, puis la séquence d'emails amène vers le pack. C'est ce qu'on appelle un « aimant à prospects ». Elle reste à créer : c'est la phase 6.");

  // =====================================================================
  // 3. L'opportunité
  // =====================================================================
  pres.addSection({ title: "L'opportunité" });
  s = sombre("L'opportunité", "POURQUOI MAINTENANT", "Le plus dur est commencé. La suite, c'est plus rapide à plusieurs.");
  note(s, "Transition : on passe à pourquoi c'est une bonne opportunité pour nous.");

  s = contenu("5 raisons d'y croire", "L'opportunité");
  const raisons = [
    [I.livre, "Le produit existe déjà", "L'ebook 1 est écrit : 95 pages, 12 chapitres, 18 schémas."],
    [I.euro, "Presque aucun argent à mettre", "Plateforme gratuite au départ. Le vrai investissement, c'est notre temps."],
    [I.multi, "Une méthode qui se répète", "Une fois le pack Snack fini, on refait pareil pour 14 autres métiers."],
    [I.maj, "Un sujet qui ne disparaît pas", "Les contrôles existent toujours, et la loi change : on met à jour."],
    [I.orion, "Une entreprise derrière nous", "Orion (Brahim) valide le contenu et apporte son expertise."],
  ];
  raisons.forEach(([ic, t, d], i) => {
    const y = 1.12 + i * 0.8;
    rond(s, 0.5, y, 0.62, COL.gris, ic);
    texte(s, t, { x: 1.3, y: y + 0.02, w: 8.2, h: 0.32, fontSize: 16, bold: true, color: COL.nuit });
    texte(s, d, { x: 1.3, y: y + 0.34, w: 8.2, h: 0.32, fontSize: 13, color: COL.doux });
  });
  note(s, "Mes 5 raisons. La plus importante : la méthode se répète. Le gabarit, les sources, le style et les scripts sont prêts. Le 2e métier ira beaucoup plus vite que le 1er.");

  s = contenu("L'effet « plusieurs métiers » : un exemple de calcul", "L'opportunité");
  s.addChart(pres.charts.BAR, [{ name: "Par mois", labels: ["1 pack (Snack)", "3 packs", "5 packs"], values: [763, 2289, 3815] }],
    Object.assign({}, axes, {
      x: 0.5, y: 1.1, w: 5.2, h: 3.8, barDir: "col", chartColors: ["8A94A0", COL.bleu, COL.vert], showValue: true,
      dataLabelPosition: "outEnd", dataLabelFormatCode: "# ##0 €", title: "Si chaque pack fait 20 ventes par mois (€ par mois)",
    }));
  carte(s, 6.0, 1.15, 3.5, 1.2, COL.bleuClair);
  texte(s, [
    { text: "Le calcul", options: { bold: true, color: COL.bleu, breakLine: true } },
    { text: "20 ventes × ~38,15 € (ce qui reste sur 39 €) × nombre de packs.", options: {} },
  ], { x: 6.2, y: 1.27, w: 3.1, h: 1.0, fontSize: 13 });
  carte(s, 6.0, 2.55, 3.5, 1.6, COL.rougeClair);
  texte(s, [
    { text: "Attention", options: { bold: true, color: COL.rouge, breakLine: true } },
    { text: "Exemple pour comprendre, pas une prévision : aucune vente pour l'instant. Les prix varieront selon les métiers. Avant TVA, cotisations et impôts.", options: {} },
  ], { x: 6.2, y: 2.67, w: 3.1, h: 1.4, fontSize: 13 });
  note(s, "Pour montrer l'effet de plusieurs métiers. Avec le même effort de vente par pack, plus on a de packs, plus ça s'additionne. Mais c'est un exemple : on ne sait pas encore combien on vendra. Et tous les packs ne seront pas à 39 € (le pack Coiffeur est prévu à 29 €).");

  s = contenu("Ce que vous y gagnez", "L'opportunité");
  const gains = [
    [I.vente, "Vendre en ligne", "Page de vente, emails automatiques, paiement : tout le circuit."],
    [I.tel, "Les réseaux sociaux", "Créer des posts et des vidéos qui attirent des clients."],
    [I.canva, "Le design", "Canva, visuels, couvertures, présentations."],
    [I.cv, "Un vrai projet sur ton CV", "Un produit lancé, avec une entreprise partenaire."],
  ];
  gains.forEach(([ic, t, d], i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 1.15 + Math.floor(i / 2) * 1.55;
    carte(s, x, y, 4.4, 1.4, COL.gris);
    rond(s, x + 0.2, y + 0.33, 0.72, "FFFFFF", ic);
    texte(s, t, { x: x + 1.1, y: y + 0.2, w: 3.1, h: 0.4, fontSize: 17, bold: true, color: COL.nuit });
    texte(s, d, { x: x + 1.1, y: y + 0.62, w: 3.1, h: 0.7, fontSize: 13 });
  });
  carte(s, 0.5, 4.3, 9.0, 0.7, COL.vertClair);
  texte(s, "Et une part de ce que ça rapporte : on la fixe ensemble, par écrit, avant de lancer.", { x: 0.75, y: 4.33, w: 8.5, h: 0.64, fontSize: 15, bold: true, color: COL.vert, valign: "middle" });
  note(s, "Ce que vous apprenez, même si le projet démarre doucement : la vente en ligne de A à Z, le marketing sur les réseaux, le design. Pour l'argent : je ne promets pas de montant, mais on écrit ensemble comment on partage, avant la première vente.");

  // =====================================================================
  // 4. On y va
  // =====================================================================
  pres.addSection({ title: "On y va" });
  s = contenu("Vos premières missions possibles", "On y va");
  const missions = [
    [I.store, "Montrer la check-list à un vrai gérant de snack", "Avec son accord : est-ce clair ? est-ce utile ? qu'est-ce qui manque ?"],
    [I.cible, "Trouver 3 gérants testeurs", "Ils testent le pack gratuitement contre un avis honnête."],
    [I.camera, "Préparer 3 posts « 5 erreurs »", "Par exemple « 5 erreurs qui énervent le contrôleur d'hygiène »."],
    [I.pen, "Relire l'ebook 1", "Repérer ce qui n'est pas clair pour quelqu'un qui découvre."],
  ];
  missions.forEach(([ic, t, d], i) => {
    const y = 1.12 + i * 0.98;
    carte(s, 0.5, y, 9.0, 0.85, i % 2 ? "FFFFFF" : COL.gris);
    rond(s, 0.65, y + 0.1, 0.65, "FFFFFF", ic);
    texte(s, t, { x: 1.5, y: y + 0.1, w: 7.8, h: 0.35, fontSize: 16, bold: true, color: COL.nuit });
    texte(s, d, { x: 1.5, y: y + 0.46, w: 7.8, h: 0.33, fontSize: 13, color: COL.doux });
  });
  note(s, "Des missions concrètes pour commencer, sans attendre que tout soit fini. Chacun choisit selon ce qu'il aime et le temps qu'il a. Les testeurs sont très importants : ce seront nos premiers vrais retours (et on n'invente jamais d'avis).");

  s = sombre("On y va", "ON Y VA ?", "Prochaine étape : on se pose ensemble et on écrit qui fait quoi.",
    "Rôles · temps par semaine · partage de ce que ça rapporte · date de lancement. Tout par écrit, validé avec Brahim.");
  rond(s, 8.4, 4.2, 0.9, COL.vert, await icone("FaRocket", "FFFFFF"));
  note(s, "Pour finir : je vous propose qu'on se voie pour écrire ensemble les rôles et le partage. Posez toutes vos questions. Il n'y a pas d'engagement tant que ce n'est pas écrit et clair pour tout le monde.");

  await pres.writeFile({ fileName: SORTIE });
  if (APPLY_THEME) await APPLY_THEME(SORTIE, THEME);
  console.log("PPTX :", SORTIE);
})();
