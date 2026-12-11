// Génère la version PowerPoint de la page test (chapitre 6 « Le froid » + extrait DPAE).
// Lancer depuis 02-ebooks/_modele/powerpoint :  node generer-page-test-pptx.js
// Besoin de : pptxgenjs, sharp, react, react-dom, react-icons (voir README.md).
// Tous les chiffres viennent des lignes ✅ de 01-sources/sources-officielles.md.

const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const sharp = require("sharp");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const fa = require("react-icons/fa6");

const APPLY_THEME = process.env.PPTX_SKILL_DIR
  ? require(path.join(process.env.PPTX_SKILL_DIR, "scripts/apply_theme.js")).applyTheme
  : null;

const IMG_DIR = path.join(__dirname, "../../snack/images");
const SORTIE = path.join(__dirname, "../page-test.pptx");
const DATE_MAJ = "11/12/2026";
const LIEN_ORION =
  "https://orionfrance.eu/offre?utm_source=ebook&utm_medium=pptx&utm_campaign=snack&utm_content=diapo-dpae";

// Couleurs = celles de style.css (provisoires tant que la charte n'est pas validée)
const THEME = {
  name: "Pack commerçants",
  headFontFace: "Calibri",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1E2329", lt1: "FFFFFF", dk2: "1F3A5F", lt2: "EEF2F6",
    accent1: "2E7D5B", accent2: "2B6CB0", accent3: "C05621", accent4: "4A4E8C",
    accent5: "EBF4FC", accent6: "FDF0E7", hlink: "2B6CB0", folHlink: "4A4E8C",
  },
};

async function svgEnPng(nom) {
  const buf = await sharp(path.join(IMG_DIR, nom), { density: 220 }).png().toBuffer();
  const meta = await sharp(buf).metadata();
  return { data: "image/png;base64," + buf.toString("base64"), ratio: meta.width / meta.height };
}

async function icone(nom, couleur) {
  const svg = ReactDOMServer.renderToStaticMarkup(
    React.createElement(fa[nom], { color: "#" + couleur, size: 256 })
  );
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625 pouces
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = "Contrôle d'hygiène sans stress — page test (diapos)";
  pres.author = "Nova";
  const C = pres.SchemeColor;

  // ---------- Dispositions (layouts) ----------
  pres.defineSlideMaster({
    title: "TITRE",
    background: { color: C.text2 },
    objects: [
      { placeholder: { options: { name: "surtitre", type: "body", x: 0.6, y: 1.2, w: 8.8, h: 0.4, fontSize: 13, color: C.background2, bold: true, charSpacing: 2 }, text: "" } },
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.7, w: 8.8, h: 1.3, fontSize: 40, bold: true, color: C.background1, valign: "top", align: "left" }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.4, w: 8.8, h: 1.0, fontSize: 18, color: C.background2, valign: "top" }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENU",
    background: { color: C.background1 },
    margin: [0.5, 0.5, 0.6, 0.5],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9.0, h: 0.75, fontSize: 30, bold: true, color: C.text2, valign: "middle" }, text: "" } },
      { text: { text: `Pack Snack · à jour au ${DATE_MAJ}`, options: { x: 0.5, y: 5.2, w: 6, h: 0.3, fontSize: 10, color: "5B6672" } } },
    ],
    slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: "5B6672", align: "right" },
  });

  const ico = {
    neige: await icone("FaSnowflake", "2B6CB0"),
    neigeBlanc: await icone("FaSnowflake", "FFFFFF"),
    loupe: await icone("FaMagnifyingGlass", "2B6CB0"),
    alerte: await icone("FaTriangleExclamation", "C05621"),
    horloge: await icone("FaClock", "FFFFFF"),
    malette: await icone("FaBriefcase", "4A4E8C"),
    livre: await icone("FaBookOpen", "FFFFFF"),
    virus: await icone("FaVirus", "C05621"),
  };
  const imgTemp = await svgEnPng("schema-temperatures.svg");
  const imgGestes = await svgEnPng("schema-3-gestes-froid.svg");
  const imgFrise = await svgEnPng("frise-embauche.svg");

  const carte = (s, x, y, w, h, fond, nom) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: fond }, line: { color: fond }, objectName: nom });

  // ---------- 1. Titre ----------
  pres.addSection({ title: "Ouverture" });
  let s = pres.addSlide({ masterName: "TITRE", sectionTitle: "Ouverture" });
  s.addText("PACK SNACK · CHAPITRE 6", { placeholder: "surtitre" });
  s.addText("Le froid et les relevés de températures", { placeholder: "title" });
  s.addText(`Contrôle d'hygiène sans stress · version diapos (exemple) · à jour au ${DATE_MAJ}`, { placeholder: "body" });
  s.addImage({ data: ico.neigeBlanc, x: 8.4, y: 4.2, w: 0.9, h: 0.9, transparency: 70, objectName: "icone-neige" });
  s.addNotes(
    "Bonjour. Dans ce chapitre, on parle du froid : les températures à respecter dans ton snack, et comment prouver au contrôleur que tu les respectes. " +
    "À la fin, tu sauras quoi faire dès ce soir. Ce support est informatif : il ne remplace pas l'avis d'un professionnel."
  );

  // ---------- 2. La règle en 3 phrases ----------
  pres.addSection({ title: "Le froid" });
  s = pres.addSlide({ masterName: "CONTENU", sectionTitle: "Le froid" });
  s.addText("La règle en 3 phrases", { placeholder: "title" });
  const regles = [
    ["1", "Chaque aliment a une température maximale de conservation, fixée par la réglementation."],
    ["2", "Tu dois pouvoir le prouver : le contrôleur peut te demander tes fiches de relevés."],
    ["3", "Un produit décongelé ne doit jamais être recongelé."],
  ];
  regles.forEach(([n, t], i) => {
    const x = 0.5 + i * 3.07;
    carte(s, x, 1.35, 2.85, 3.5, C.background2, `carte-regle-${n}`);
    s.addShape(pres.shapes.OVAL, { x: x + 0.3, y: 1.65, w: 0.75, h: 0.75, fill: { color: C.accent1 }, line: { color: C.accent1 }, objectName: `rond-${n}` });
    s.addText(n, { x: x + 0.3, y: 1.65, w: 0.75, h: 0.75, align: "center", valign: "middle", fontSize: 26, bold: true, color: C.background1, margin: 0, isTextBox: true });
    s.addText(t, { x: x + 0.3, y: 2.6, w: 2.3, h: 2.0, fontSize: 20, color: C.text1, valign: "top", margin: 0, isTextBox: true });
  });
  s.addNotes(
    "Retiens trois idées. Un : chaque aliment a une température maximale, fixée par la réglementation. " +
    "Deux : il ne suffit pas de la respecter, tu dois pouvoir le prouver avec des fiches de relevés. " +
    "Trois : un produit décongelé ne se recongèle jamais."
  );

  // ---------- 3. Pourquoi c'est important ----------
  s = pres.addSlide({ masterName: "CONTENU", sectionTitle: "Le froid" });
  s.addText("Pourquoi c'est important", { placeholder: "title" });
  carte(s, 0.5, 1.3, 4.3, 3.6, C.accent5, "carte-froid");
  s.addImage({ data: ico.neige, x: 0.8, y: 1.6, w: 0.7, h: 0.7, objectName: "icone-froid" });
  s.addText([
    { text: "Le froid ralentit les microbes.", options: { bold: true, color: C.accent2, breakLine: true } },
    { text: "Il ne les tue pas. Dès que la température remonte, ils recommencent à se multiplier, sans changer l'odeur ni l'aspect du produit." },
  ], { x: 0.8, y: 2.45, w: 3.7, h: 2.3, fontSize: 18, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 6, isTextBox: true });
  carte(s, 5.2, 1.3, 4.3, 3.6, C.accent6, "carte-recongeler");
  s.addImage({ data: ico.virus, x: 5.5, y: 1.6, w: 0.7, h: 0.7, objectName: "icone-microbe" });
  s.addText([
    { text: "Pourquoi on ne recongèle jamais ?", options: { bold: true, color: C.accent3, breakLine: true } },
    { text: "Pendant la décongélation, les microbes se sont remis à se multiplier. Les recongeler ne les fait pas disparaître." },
  ], { x: 5.5, y: 2.45, w: 3.7, h: 2.3, fontSize: 18, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 6, isTextBox: true });
  s.addNotes(
    "Pourquoi toutes ces règles ? Parce que le froid ralentit les microbes, mais ne les tue pas. " +
    "Si la température remonte, ils repartent, et tu ne le vois pas : le produit a la même odeur, le même aspect. " +
    "C'est pour ça qu'on fixe un maximum par aliment et qu'on te demande des preuves écrites. Et c'est pour ça qu'on ne recongèle jamais."
  );

  // ---------- 4. Les températures ----------
  s = pres.addSlide({ masterName: "CONTENU", sectionTitle: "Le froid" });
  s.addText("Les températures à retenir", { placeholder: "title" });
  const hT = 3.95;
  s.addImage({ data: imgTemp.data, x: 0.5, y: 1.15, w: hT * imgTemp.ratio, h: hT, altText: "Échelle des températures maximales : +2 °C viande hachée, +3 °C préparations faites à l'avance, +4 °C volaille, préparations de viande et produits avec DLC, +8 °C autres périssables.", objectName: "schema-temperatures" });
  carte(s, 5.1, 1.3, 4.4, 3.6, C.background2, "carte-exemple");
  s.addText([
    { text: "Exemple : le frigo de Karim", options: { bold: true, color: C.text2, breakLine: true } },
    { text: "Steaks hachés et sauces dans le même frigo, qui affiche +4 °C.", options: { breakLine: true } },
    { text: "Trop chaud pour les sauces (+3 °C max) et pour les steaks (+2 °C max).", options: { breakLine: true } },
    { text: "Il règle le frigo plus froid et range les steaks dans la zone la plus froide.", options: { bold: true, color: C.accent1 } },
  ], { x: 5.4, y: 1.55, w: 3.8, h: 3.2, fontSize: 17, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 9, isTextBox: true });
  s.addNotes(
    "Voici les températures maximales qui concernent le plus un snack. Viande hachée : plus 2 degrés maximum. " +
    "Préparations faites à l'avance, comme tes sauces maison : plus 3. Volaille, viande marinée et produits avec une date limite de consommation : plus 4. " +
    "Exemple : Karim met ses steaks et ses sauces dans un frigo à plus 4. C'est trop chaud pour les deux. Il baisse le réglage et range les steaks dans la zone la plus froide. " +
    "Source : tableau des températures du ministère de l'Agriculture."
  );

  // ---------- 5. Les 3 gestes ----------
  s = pres.addSlide({ masterName: "CONTENU", sectionTitle: "Le froid" });
  s.addText("Ta routine du froid", { placeholder: "title" });
  const wG = 6.6;
  s.addImage({ data: imgGestes.data, x: 0.5, y: 1.2, w: wG, h: wG / imgGestes.ratio, altText: "Trois étapes : mesurer, noter, réagir.", objectName: "schema-3-gestes" });
  carte(s, 7.3, 1.3, 2.2, 3.6, C.background2, "carte-fichier");
  s.addText([
    { text: "Le fichier qui t'aide", options: { bold: true, color: C.text2, breakLine: true } },
    { text: "01-releves-temperatures.xlsx", options: { color: C.accent1, bold: true, breakLine: true } },
    { text: "La case devient rouge toute seule si tu dépasses la limite." },
  ], { x: 7.5, y: 1.5, w: 1.85, h: 3.2, fontSize: 15, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 8, isTextBox: true });
  s.addNotes(
    "Chaque jour, trois gestes. Mesurer : tu lis le thermomètre de chaque frigo. Noter : date, heure, température et tes initiales. " +
    "Réagir : si c'est trop chaud, tu notes ce que tu as fait, par exemple produit jeté ou frigo réparé. " +
    "Le fichier Excel du pack fait le calcul pour toi : la case devient rouge si tu dépasses la limite."
  );

  // ---------- 6. Contrôleur + sanction ----------
  s = pres.addSlide({ masterName: "CONTENU", sectionTitle: "Le froid" });
  s.addText("Le jour du contrôle", { placeholder: "title" });
  carte(s, 0.5, 1.3, 4.3, 3.6, C.accent5, "carte-controleur");
  s.addImage({ data: ico.loupe, x: 0.8, y: 1.55, w: 0.55, h: 0.55, objectName: "icone-loupe" });
  s.addText("Ce que regarde le contrôleur", { x: 1.5, y: 1.55, w: 3.1, h: 0.55, fontSize: 16, bold: true, color: C.accent2, valign: "middle", margin: 0, isTextBox: true });
  s.addText([
    { text: "Tes fiches de relevés de températures", options: { bullet: true, breakLine: true } },
    { text: "La présence de thermomètres", options: { bullet: true, breakLine: true } },
    { text: "Les dates limites de tes produits", options: { bullet: true } },
  ], { x: 0.8, y: 2.35, w: 3.8, h: 2.3, fontSize: 17, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 8, isTextBox: true });
  carte(s, 5.2, 1.3, 4.3, 3.6, C.accent6, "carte-sanction");
  s.addImage({ data: ico.alerte, x: 5.5, y: 1.55, w: 0.55, h: 0.55, objectName: "icone-alerte" });
  s.addText("Sanction possible", { x: 6.2, y: 1.55, w: 3.1, h: 0.55, fontSize: 16, bold: true, color: C.accent3, valign: "middle", margin: 0, isTextBox: true });
  s.addText("En cas de problème d'hygiène, la sanction peut aller de l'avertissement au procès-verbal, jusqu'à la fermeture de l'établissement.", { x: 5.5, y: 2.35, w: 3.8, h: 2.3, fontSize: 17, color: C.text1, valign: "top", margin: 0, isTextBox: true });
  s.addNotes(
    "Le jour du contrôle, on te demandera tes fiches de relevés, on vérifiera que tu as des thermomètres, et on regardera les dates limites. " +
    "En cas de problème d'hygiène, la sanction peut aller de l'avertissement jusqu'à la fermeture de l'établissement. Source : service-public, règles d'hygiène dans un restaurant."
  );

  // ---------- 7. En 5 minutes ----------
  s = pres.addSlide({ masterName: "CONTENU", sectionTitle: "Le froid" });
  s.addText("En 5 minutes, ce soir", { placeholder: "title" });
  carte(s, 0.5, 1.3, 9.0, 3.6, C.accent1, "carte-5-minutes");
  s.addImage({ data: ico.horloge, x: 0.9, y: 2.25, w: 1.3, h: 1.3, objectName: "icone-horloge" });
  s.addText([
    { text: "Ouvre tes frigos.", options: { breakLine: true } },
    { text: "Lis le thermomètre.", options: { breakLine: true } },
    { text: "Note la température, la date et l'heure.", options: { breakLine: true } },
    { text: "Tu viens de commencer ta fiche.", options: { bold: true } },
  ], { x: 2.7, y: 1.55, w: 6.6, h: 3.1, fontSize: 24, color: C.background1, valign: "middle", margin: 0, paraSpaceAfter: 10, isTextBox: true });
  s.addNotes("Pas besoin d'attendre. Ce soir, ouvre tes frigos, lis le thermomètre, et note la température avec la date et l'heure. Ça y est : ta fiche de relevés a commencé.");

  // ---------- 8. DPAE : règle + pourquoi ----------
  pres.addSection({ title: "L'embauche (extrait)" });
  s = pres.addSlide({ masterName: "CONTENU", sectionTitle: "L'embauche (extrait)" });
  s.addText("Déclarer l'embauche : la DPAE", { placeholder: "title" });
  s.addText([
    { text: "Avant que ton salarié commence, tu fais sa DPAE (déclaration préalable à l'embauche).", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "Au plus tôt 8 jours avant, au plus tard avant sa prise de poste.", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "Tu lui en remets une copie (ou l'accusé de réception).", options: { bullet: { type: "number" } } },
  ], { x: 0.5, y: 1.3, w: 4.5, h: 3.6, fontSize: 18, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 12, isTextBox: true });
  carte(s, 5.3, 1.3, 4.2, 3.6, C.background2, "carte-pourquoi-dpae");
  s.addText([
    { text: "Pourquoi c'est important", options: { bold: true, color: C.text2, breakLine: true } },
    { text: "La DPAE prévient les organismes sociaux que ton salarié travaille chez toi. Elle déclenche aussi la demande de visite à la médecine du travail.", options: { breakLine: true } },
    { text: "Sans elle, ton salarié n'est pas déclaré : il n'est pas protégé, et toi tu risques gros." },
  ], { x: 5.6, y: 1.55, w: 3.6, h: 3.2, fontSize: 16, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 9, isTextBox: true });
  s.addNotes(
    "Extrait de l'ebook sur le premier salarié. Avant que ton salarié commence, tu fais sa DPAE, la déclaration préalable à l'embauche. " +
    "Au plus tôt 8 jours avant, et au plus tard avant qu'il commence. Tu lui remets une copie. " +
    "À quoi ça sert ? À prévenir les organismes sociaux qu'il travaille chez toi, et à déclencher sa visite à la médecine du travail. Source : service-public, fiche F23107."
  );

  // ---------- 9. Frise + sanctions ----------
  s = pres.addSlide({ masterName: "CONTENU", sectionTitle: "L'embauche (extrait)" });
  s.addText("DPAE : le calendrier et les risques", { placeholder: "title" });
  const hF = 3.95;
  s.addImage({ data: imgFrise.data, x: 0.5, y: 1.15, w: hF * imgFrise.ratio, h: hF, altText: "Calendrier : 8 jours avant, jour J DPAE et registre, J+7 infos principales, J+1 mois autres infos, J+3 mois visite d'information et de prévention.", objectName: "schema-frise" });
  const stats = [["1 317 €", "par salarié sans DPAE"], ["45 000 €", "d'amende maximum (travail dissimulé)"], ["3 ans", "de prison maximum (travail dissimulé)"]];
  stats.forEach(([chiffre, legende], i) => {
    const y = 1.3 + i * 1.22;
    carte(s, 5.2, y, 4.3, 1.05, C.accent6, `stat-${i + 1}`);
    s.addText(chiffre, { x: 5.4, y, w: 1.75, h: 1.05, fontSize: 26, bold: true, color: C.accent3, valign: "middle", margin: 0, isTextBox: true });
    s.addText(legende, { x: 7.2, y, w: 2.15, h: 1.05, fontSize: 13, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  s.addNotes(
    "Voici le calendrier. Huit jours avant au plus tôt : tu peux faire la DPAE. Le jour J, avant la prise de poste : DPAE faite, et salarié inscrit au registre du personnel. " +
    "Sept jours après : tu lui remets les informations principales. Un mois après : les autres informations. Trois mois après : la visite d'information et de prévention. " +
    "Sans DPAE, la pénalité est de 1 317 euros par salarié. Si l'oubli est volontaire, c'est du travail dissimulé : jusqu'à 45 000 euros d'amende et 3 ans de prison."
  );

  // ---------- 10. Orion ----------
  pres.addSection({ title: "Pour finir" });
  s = pres.addSlide({ masterName: "CONTENU", sectionTitle: "Pour finir" });
  s.addText("Gagne du temps avec Orion", { placeholder: "title" });
  carte(s, 0.5, 1.3, 9.0, 3.6, C.background2, "carte-orion");
  s.addImage({ data: ico.malette, x: 0.9, y: 1.7, w: 1.1, h: 1.1, objectName: "icone-orion" });
  s.addText([
    { text: "Ce guide t'explique quoi faire. Orion t'aide à le faire.", options: { bold: true, color: C.accent4, breakLine: true } },
    { text: "Le contrat de ton salarié, sa fiche de paie et la DSN (la déclaration sociale envoyée chaque mois) : tu peux tout préparer dans Orion.", options: { breakLine: true } },
    { text: "7 jours d'essai gratuit.", options: { bold: true, breakLine: true } },
    { text: "orionfrance.eu/offre", options: { hyperlink: { url: LIEN_ORION }, color: C.accent2, bold: true } },
  ], { x: 2.3, y: 1.6, w: 6.9, h: 3.1, fontSize: 19, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 10, isTextBox: true });
  s.addNotes(
    "Ce guide t'explique quoi faire. Pour le faire plus vite, tu peux utiliser Orion : contrat, fiche de paie et DSN au même endroit. " +
    "Il y a 7 jours d'essai gratuit, le lien est sur la diapo. (Transparence : Nova travaille avec Orion.)"
  );

  // ---------- 11. Sources + avertissement ----------
  s = pres.addSlide({ masterName: "TITRE", sectionTitle: "Pour finir" });
  s.addText("SOURCES OFFICIELLES", { placeholder: "surtitre" });
  s.addText([
    { text: "Règles d'hygiène dans un restaurant — entreprendre.service-public.gouv.fr (F32189)", options: { bullet: true, breakLine: true } },
    { text: "Températures de conservation — ministère de l'Agriculture (arrêté du 21/12/2009)", options: { bullet: true, breakLine: true } },
    { text: "Procédure et formalités d'embauche — entreprendre.service-public.gouv.fr (F23107)", options: { bullet: true } },
  ], { x: 0.6, y: 1.65, w: 8.8, h: 1.6, fontSize: 14, color: C.background1, valign: "top", margin: 0, paraSpaceAfter: 6, isTextBox: true });
  s.addText(
    `Ce support est informatif. Il ne remplace pas l'avis d'un professionnel (juriste, comptable, formateur en hygiène). La réglementation évolue : vérifie les sources citées. Tu restes responsable de son application dans ton commerce. À jour au ${DATE_MAJ}.`,
    { x: 0.6, y: 3.5, w: 8.8, h: 1.3, fontSize: 12, italic: true, color: C.background2, valign: "top", margin: 0, isTextBox: true }
  );
  s.addNotes("Toutes les règles de ce chapitre viennent de sources officielles, listées ici. Ce support est informatif et ne remplace pas l'avis d'un professionnel.");

  await pres.writeFile({ fileName: SORTIE });
  if (APPLY_THEME) await APPLY_THEME(SORTIE, THEME);
  console.log("OK :", SORTIE, APPLY_THEME ? "(thème appliqué)" : "(thème NON appliqué)");
})();
