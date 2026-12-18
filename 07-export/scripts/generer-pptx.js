// Version PowerPoint d'un ebook Premier Pas (style du site : fond blanc, jaune, encre).
// Usage (depuis la racine du projet) :
//   NODE_PATH=<dossier avec pptxgenjs, sharp, react, react-dom, react-icons> \
//   node 07-export/scripts/generer-pptx.js 02-ebooks/snack/ebook-1-hygiene 07-export/pptx/snack-ebook-1-hygiene.pptx e1-fin
// Le texte vient des chapitres Markdown (rien n'est réécrit à la main) :
//   chapitre -> intercalaire, « La règle en 3 phrases », schémas, « Ce que tu dois faire »,
//   « Les erreurs fréquentes », fichier + sources. Notes = voix off (texte du chapitre).
// Options : PPTX_SKILL_DIR=<dossier du skill pptx> pour appliquer les couleurs au thème.

const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const sharp = require("sharp");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const fa = require("react-icons/fa6");

const [, , EBOOK_ARG, SORTIE_ARG, UTM_CONTENT] = process.argv;
const EBOOK = path.resolve(EBOOK_ARG);
const SORTIE = path.resolve(SORTIE_ARG);
const METIER = path.basename(path.dirname(EBOOK)); // snack, coiffeur
const APPLY_THEME = process.env.PPTX_SKILL_DIR
  ? require(path.join(process.env.PPTX_SKILL_DIR, "scripts/apply_theme.js")).applyTheme
  : null;

// ---------- Couleurs Premier Pas ----------
const ENCRE = "17171A", JAUNE = "FFD447", JAUNE_CL = "FFF4C9", VERT = "2F8F5B", VERT_CL = "DCF2E3",
  CORAIL = "FF7A59", CORAIL_CL = "FFE5DB", GRIS = "5D5F66", CARTE = "F4F2EC", BLANC = "FFFFFF";
const THEME = {
  name: "Premier Pas",
  headFontFace: "Georgia",
  bodyFontFace: "Calibri",
  colors: {
    dk1: ENCRE, lt1: BLANC, dk2: ENCRE, lt2: CARTE,
    accent1: JAUNE, accent2: VERT, accent3: CORAIL, accent4: GRIS,
    accent5: JAUNE_CL, accent6: VERT_CL, hlink: ENCRE, folHlink: GRIS,
  },
};
const TITRE_FONT = THEME.headFontFace, TEXTE_FONT = THEME.bodyFontFace;

// ---------- Lecture du Markdown ----------
function propre(s) {
  return s
    .replace(/<[^>]+>/g, "")
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
    .replace(/\^([^^]+)\^/g, "$1")
    .replace(/\s+/g, " ")
    .trim();
}
// "texte **gras** *italique*" -> runs pptxgenjs
function runs(s, base = {}) {
  s = propre(s);
  const out = [];
  const re = /(\*\*[^*]+\*\*|\*[^*]+\*)/g;
  let last = 0, m;
  while ((m = re.exec(s))) {
    if (m.index > last) out.push({ text: s.slice(last, m.index), options: { ...base } });
    const t = m[0];
    if (t.startsWith("**")) out.push({ text: t.slice(2, -2), options: { ...base, bold: true } });
    else out.push({ text: t.slice(1, -1), options: { ...base, italic: true } });
    last = m.index + t.length;
  }
  if (last < s.length) out.push({ text: s.slice(last), options: { ...base } });
  return out.length ? out : [{ text: s, options: { ...base } }];
}
const brut = (s) => propre(s).replace(/\*\*|\*/g, "");

function sections(md) {
  const res = { titre: "", num: "", parts: {} };
  const t = md.match(/^# Chapitre (\d+) — (.+)$/m);
  if (t) { res.num = t[1]; res.titre = t[2].trim(); }
  const blocs = md.split(/^## /m).slice(1);
  for (const b of blocs) {
    const i = b.indexOf("\n");
    res.parts[b.slice(0, i).trim()] = b.slice(i + 1);
  }
  return res;
}
const avantEncadre = (txt) => (txt || "").split(/^:::(?! checklist)/m)[0];
const dansChecklist = (txt) => { const m = (txt || "").match(/::: checklist([\s\S]*?):::/); return m ? m[1] : avantEncadre(txt); };
const puces = (txt) => (txt || "").split("\n").filter((l) => /^\s*- /.test(l)).map((l) => l.replace(/^\s*- /, "").trim());
const numeros = (txt) => (txt || "").split("\n").filter((l) => /^\d+\. /.test(l)).map((l) => l.replace(/^\d+\. /, "").trim());
function paragraphes(txt) {
  // texte simple pour la voix off : sans encadrés, images, citations en italique
  return (txt || "")
    .replace(/^:::.*$/gm, "")
    .replace(/^!\[.*$/gm, "")
    .replace(/^<div.*$/gm, "")
    .replace(/^>\s?/gm, "")
    .split(/\n\s*\n/)
    .map((p) => brut(p.replace(/^\s*[-\d]+\.?\s+/gm, "")))
    .filter((p) => p && !p.startsWith("|"))
    .join("\n\n");
}
const images = (txt) => [...(txt || "").matchAll(/!\[([^\]]*)\]\(([^)]+)\)/g)].map((m) => ({ alt: m[1], src: m[2] }));
function sources(md) {
  const m = md.match(/::: source([\s\S]*?):::/);
  return m ? puces(m[1]).map((l) => brut(l).replace(/\s*:\s*https?:\S+/g, "").replace(/https?:\S+/g, "").trim()) : [];
}
function fichier(txt) {
  const m = (txt || "").match(/<strong>([^<]+\.xlsx)<\/strong>/);
  return m ? m[1] : null;
}

// Infos de couverture
function couverture() {
  const html = fs.readFileSync(path.join(EBOOK, "assemblage/couverture.html"), "utf8");
  const txt = (re) => { const m = html.match(re); return m ? brut(m[1]) : ""; };
  const date = (html.match(/à jour au (\d\d\/\d\d\/\d{4})/) || [])[1] || "";
  const h1 = txt(/<div class="titre">([\s\S]*?)<\/div>/);
  const sous = txt(/<div class="sous-titre">([\s\S]*?)<\/div>/);
  const sur = (html.match(/Pack \w+ · Ebook \d sur 3/) || [""])[0];
  return { date, titre: h1, sous, sur };
}

// ---------- Images ----------
async function svgEnPng(fichierSvg) {
  const buf = await sharp(fichierSvg, { density: 200 }).png().toBuffer();
  const meta = await sharp(buf).metadata();
  return { data: "image/png;base64," + buf.toString("base64"), ratio: meta.width / meta.height };
}
async function icone(nom, couleur) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(fa[nom], { color: "#" + couleur, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

// Taille du texte selon la quantité (pour ne jamais déborder)
// plus grand corps de texte (entre mini et base) tel que l'item le plus long tienne :
// capacité ≈ K / taille², K mesuré pour chaque type de boîte.
function taille(items, base, mini, K) {
  const max = Math.max(...items.map((s) => brut(s).length), 1);
  let t = base;
  while (t > mini && max * t * t > K) t -= 1;
  return t;
}
// découpe en blocs équilibrés (8 items, max 6 -> 4 + 4)
function decouper(items, max) {
  const n = Math.ceil(items.length / max) || 1, par = Math.ceil(items.length / n), out = [];
  for (let i = 0; i < items.length; i += par) out.push(items.slice(i, i + par));
  return out;
}

(async () => {
  const cv = couverture();
  const metierNom = METIER.charAt(0).toUpperCase() + METIER.slice(1);
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5,625 pouces
  pres.theme = { headFontFace: TITRE_FONT, bodyFontFace: TEXTE_FONT };
  pres.title = cv.titre;
  pres.author = "Premier Pas";
  pres.company = "Premier Pas";
  const C = pres.SchemeColor;
  const pied = `Pack ${metierNom} · ${cv.titre} · à jour au ${cv.date}`;

  // point jaune du logo provisoire (un rond dessiné en PNG : les dispositions n'acceptent pas les ovales)
  const POINT = "image/png;base64," + (await sharp(Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64"><circle cx="32" cy="32" r="32" fill="#FFD447"/></svg>')).png().toBuffer()).toString("base64");

  // ---------- Dispositions ----------
  pres.defineSlideMaster({
    title: "INTERCALAIRE",
    background: { color: ENCRE },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.7, y: 2.05, w: 8.6, h: 1.6, fontFace: TITRE_FONT, fontSize: 36, bold: true, color: C.background1, valign: "top", align: "left" }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.7, y: 3.75, w: 8.2, h: 1.2, fontFace: TEXTE_FONT, fontSize: 16, color: "D9D7D0", valign: "top" }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENU",
    background: { color: BLANC },
    margin: [0.4, 0.5, 0.55, 0.5],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9.0, h: 0.7, fontFace: TITRE_FONT, fontSize: 26, bold: true, color: C.text1, valign: "middle", align: "left" }, text: "" } },
      { text: { text: pied, options: { x: 0.5, y: 5.22, w: 7.2, h: 0.28, fontFace: TEXTE_FONT, fontSize: 9, color: GRIS } } },
      { image: { x: 8.45, y: 5.29, w: 0.13, h: 0.13, data: POINT } },
      { text: { text: "Premier Pas", options: { x: 8.62, y: 5.22, w: 0.9, h: 0.28, fontFace: TITRE_FONT, fontSize: 9, bold: true, color: ENCRE, align: "left", margin: 0 } } },
    ],
    slideNumber: { x: 9.15, y: 0.08, w: 0.5, h: 0.25, fontFace: TEXTE_FONT, fontSize: 9, color: GRIS, align: "right" },
  });

  pres.defineSlideMaster({
    title: "CONTENU_ICONE",
    background: { color: BLANC },
    margin: [0.4, 0.5, 0.55, 0.5],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 1.2, y: 0.3, w: 8.3, h: 0.7, fontFace: TITRE_FONT, fontSize: 26, bold: true, color: C.text1, valign: "middle", align: "left" }, text: "" } },
      { text: { text: pied, options: { x: 0.5, y: 5.22, w: 7.2, h: 0.28, fontFace: TEXTE_FONT, fontSize: 9, color: GRIS } } },
      { image: { x: 8.45, y: 5.29, w: 0.13, h: 0.13, data: POINT } },
      { text: { text: "Premier Pas", options: { x: 8.62, y: 5.22, w: 0.9, h: 0.28, fontFace: TITRE_FONT, fontSize: 9, bold: true, color: ENCRE, align: "left", margin: 0 } } },
    ],
    slideNumber: { x: 9.15, y: 0.08, w: 0.5, h: 0.25, fontFace: TEXTE_FONT, fontSize: 9, color: GRIS, align: "right" },
  });

  const ico = {
    regle: await icone("FaScaleBalanced", ENCRE),
    faire: await icone("FaListCheck", ENCRE),
    erreur: await icone("FaTriangleExclamation", ENCRE),
    fichier: await icone("FaFileExcel", VERT),
    source: await icone("FaBookOpen", GRIS),
  };
  const cartouche = (s, icon, couleur) => {
    s.addShape(pres.shapes.OVAL, { x: 0.5, y: 0.38, w: 0.55, h: 0.55, fill: { color: couleur }, line: { color: couleur }, objectName: "pastille" });
    s.addImage({ data: icon, x: 0.63, y: 0.51, w: 0.29, h: 0.29, objectName: "icone" });
  };
  const titreDecale = (s, t) => s.addText(t, { placeholder: "title" });

  // ---------- Couverture ----------
  const sCouv = pres.addSlide();
  sCouv.background = { color: BLANC };
  sCouv.addShape(pres.shapes.OVAL, { x: 6.6, y: -1.0, w: 4.6, h: 4.6, fill: { color: JAUNE }, line: { color: JAUNE }, objectName: "rond jaune" });
  sCouv.addShape(pres.shapes.OVAL, { x: 7.9, y: 3.4, w: 1.6, h: 1.6, fill: { color: VERT_CL }, line: { color: VERT_CL }, objectName: "rond vert" });
  sCouv.addText(cv.sur.toUpperCase(), { x: 0.7, y: 1.0, w: 6, h: 0.35, fontFace: TEXTE_FONT, fontSize: 11, bold: true, color: GRIS, charSpacing: 2, isTextBox: true });
  sCouv.addText(cv.titre, { x: 0.7, y: 1.45, w: 5.4, h: 1.9, fontFace: TITRE_FONT, fontSize: cv.titre.length > 26 ? 32 : 38, fit: "shrink", bold: true, color: ENCRE, valign: "top", isTextBox: true });
  sCouv.addText(cv.sous, { x: 0.7, y: 3.5, w: 5.8, h: 0.9, fontFace: TEXTE_FONT, fontSize: 15, color: GRIS, valign: "top", isTextBox: true });
  sCouv.addShape(pres.shapes.OVAL, { x: 0.72, y: 4.83, w: 0.17, h: 0.17, fill: { color: JAUNE }, line: { color: JAUNE } });
  sCouv.addText(`Premier Pas  ·  à jour au ${cv.date}`, { x: 0.95, y: 4.72, w: 5, h: 0.4, fontFace: TITRE_FONT, fontSize: 12, bold: true, color: ENCRE, isTextBox: true });
  sCouv.addNotes(`${cv.titre}. ${cv.sous} Version diapos du guide Premier Pas, à jour au ${cv.date}.`);

  // ---------- Avertissement ----------
  const sAv = pres.addSlide({ masterName: "CONTENU" });
  sAv.addText("Avant de commencer", { placeholder: "title" });
  sAv.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 1.3, w: 9.0, h: 3.5, fill: { color: JAUNE_CL }, line: { color: JAUNE_CL }, rectRadius: 0.15 });
  const avert = [
    "Ce guide est un document d'**information générale**. Il ne remplace pas l'avis d'un professionnel ni les réponses de l'administration.",
    `Les règles viennent de **sources officielles**, citées à la fin de chaque chapitre, à jour au ${cv.date}. La réglementation change : vérifie les sources avant d'agir.`,
    "**Tu restes responsable** de l'application des règles dans ton commerce. Ce guide ne garantit pas le résultat d'un contrôle.",
    "Les exemples sont **inventés**. Premier Pas est un éditeur indépendant, sans lien avec l'administration.",
  ];
  sAv.addText(avert.flatMap((a, i) =>
    runs(a, { fontSize: 15, color: ENCRE, breakLine: false }).map((r, j, arr) => (j === arr.length - 1 && i < avert.length - 1 ? { ...r, options: { ...r.options, breakLine: true } } : r))),
    { x: 0.8, y: 1.45, w: 8.4, h: 3.2, fontFace: TEXTE_FONT, valign: "middle", paraSpaceAfter: 10, isTextBox: true });
  sAv.addNotes(avert.map(brut).join(" "));

  // ---------- Chapitres ----------
  const fichiers = fs.readdirSync(path.join(EBOOK, "chapitres")).filter((f) => /^\d\d-.*\.md$/.test(f)).sort();
  const chap = fichiers.map((f) => ({ f, md: fs.readFileSync(path.join(EBOOK, "chapitres", f), "utf8") }));

  // Sommaire
  const sSom = pres.addSlide({ masterName: "CONTENU" });
  sSom.addText("Au programme", { placeholder: "title" });
  const liste = chap.map(({ md }) => sections(md)).map((c) => `${c.num}. ${c.titre}`);
  const moitie = Math.ceil(liste.length / 2);
  const fs1 = liste.length > 10 ? 14 : 16;
  [liste.slice(0, moitie), liste.slice(moitie)].forEach((col, k) => {
    sSom.addText(col.map((l, i) => ({ text: l, options: { breakLine: i < col.length - 1 } })),
      { x: 0.5 + k * 4.6, y: 1.25, w: 4.4, h: 3.8, fontFace: TEXTE_FONT, fontSize: fs1, color: ENCRE, valign: "top", paraSpaceAfter: 7, isTextBox: true });
  });
  sSom.addNotes("Voici les chapitres du guide. Chacun se lit en quelques minutes et se termine par une liste de choses à faire.");

  for (const { md } of chap) {
    const c = sections(md);
    const P = c.parts;

    // 1. Intercalaire
    const sI = pres.addSlide({ masterName: "INTERCALAIRE" });
    sI.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.7, y: 1.35, w: 1.7, h: 0.48, fill: { color: JAUNE }, line: { color: JAUNE }, rectRadius: 0.24, objectName: "pastille chapitre" });
    sI.addText(`Chapitre ${c.num}`, { x: 0.7, y: 1.35, w: 1.7, h: 0.48, fontFace: TEXTE_FONT, fontSize: 14, bold: true, color: ENCRE, align: "center", valign: "middle", isTextBox: true });
    sI.addText(c.titre, { placeholder: "title" });
    const regles = numeros(P["La règle en 3 phrases"]);
    sI.addText(brut(regles[0] || ""), { placeholder: "body" });
    sI.addNotes(paragraphes(P["Ce qui peut t'arriver"]));

    // 2. La règle en 3 phrases
    if (regles.length) {
      const s = pres.addSlide({ masterName: "CONTENU_ICONE" });
      cartouche(s, ico.regle, JAUNE);
      titreDecale(s, "La règle en 3 phrases");
      const n = regles.length, gap = 0.25, w = (9.0 - gap * (n - 1)) / n;
      const fsR = taille(regles, 20, 13, w * 16000);
      regles.forEach((r, i) => {
        const x = 0.5 + i * (w + gap);
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.35, w, h: 3.55, fill: { color: CARTE }, line: { color: CARTE }, rectRadius: 0.12, objectName: `carte ${i + 1}` });
        s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: 1.6, w: 0.55, h: 0.55, fill: { color: ENCRE }, line: { color: ENCRE } });
        s.addText(String(i + 1), { x: x + 0.25, y: 1.6, w: 0.55, h: 0.55, fontFace: TEXTE_FONT, fontSize: 16, bold: true, color: BLANC, align: "center", valign: "middle", isTextBox: true });
        s.addText(runs(r, { fontSize: fsR, color: ENCRE }), { x: x + 0.2, y: 2.35, w: w - 0.4, h: 2.4, fontFace: TEXTE_FONT, valign: "top", isTextBox: true });
      });
      s.addNotes(regles.map(brut).join(" ") + "\n\n" + paragraphes(P["Pourquoi c'est important"]));
    }

    // 3. Schémas
    const imgs = [...images(P["Pourquoi c'est important"]), ...images(P["Pour ton snack"]), ...images(P["Pour ton salon"])];
    for (const im of imgs) {
      const fsvg = path.resolve(path.join(EBOOK, "chapitres"), im.src);
      if (!fs.existsSync(fsvg)) continue;
      const png = await svgEnPng(fsvg);
      const s = pres.addSlide({ masterName: "CONTENU" });
      s.addText(im.alt, { placeholder: "title", fontSize: im.alt.length > 55 ? 20 : 24 });
      const maxW = 9.0, maxH = 3.95;
      let w = maxW, h = w / png.ratio;
      if (h > maxH) { h = maxH; w = h * png.ratio; }
      s.addImage({ data: png.data, x: 0.5 + (maxW - w) / 2, y: 1.15 + (maxH - h) / 2, w, h, altText: im.alt, objectName: "schéma" });
      s.addNotes(paragraphes(P["Pourquoi c'est important"]).split("\n\n").slice(0, 3).join("\n\n"));
    }

    // 4. Ce que tu dois faire
    const faire = puces(dansChecklist(P["Ce que tu dois faire"]));
    decouper(faire, 6).forEach((bloc, k, tous) => {
      const s = pres.addSlide({ masterName: "CONTENU_ICONE" });
      cartouche(s, ico.faire, VERT_CL);
      titreDecale(s, "Ce que tu dois faire" + (tous.length > 1 ? ` (${k + 1}/${tous.length})` : ""));
      const h = Math.min(3.75 / bloc.length, 0.85);
      const fsF = taille(bloc, 18, 12, h * 75000);
      bloc.forEach((it, i) => {
        const y = 1.2 + i * h;
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.55, y: y + h / 2 - 0.14, w: 0.28, h: 0.28, fill: { color: BLANC }, line: { color: ENCRE, width: 1.5 }, rectRadius: 0.05, objectName: "case" });
        s.addText(runs(it, { fontSize: fsF, color: ENCRE }), { x: 1.0, y, w: 8.5, h, fontFace: TEXTE_FONT, valign: "middle", isTextBox: true });
      });
      s.addNotes(paragraphes(P["Pour ton snack"] || P["Pour ton salon"]).split("\n\n").slice(0, 4).join("\n\n"));
    });

    // 5. Les erreurs fréquentes
    const err = puces(avantEncadre(P["Les erreurs fréquentes"]));
    decouper(err, 5).forEach((bloc, k, tous) => {
      const s = pres.addSlide({ masterName: "CONTENU_ICONE" });
      cartouche(s, ico.erreur, CORAIL_CL);
      titreDecale(s, "Les erreurs fréquentes" + (tous.length > 1 ? ` (${k + 1}/${tous.length})` : ""));
      const h = Math.min((3.75 - 0.1 * (bloc.length - 1)) / bloc.length, 0.95);
      const fsE = taille(bloc, 17, 12, h * 70000);
      bloc.forEach((it, i) => {
        const y = 1.2 + i * (h + 0.1);
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y, w: 9.0, h, fill: { color: CORAIL_CL }, line: { color: CORAIL_CL }, rectRadius: 0.08, objectName: "erreur" });
        s.addText(runs(it, { fontSize: fsE, color: ENCRE }), { x: 0.7, y, w: 8.6, h, fontFace: TEXTE_FONT, valign: "middle", isTextBox: true });
      });
      s.addNotes(err.map(brut).join(" "));
    });

    // 6. Fichier + sources
    const src = sources(md);
    const xl = fichier(P["Le fichier qui t'aide"]);
    if (src.length || xl) {
      const s = pres.addSlide({ masterName: "CONTENU_ICONE" });
      cartouche(s, ico.source, CARTE);
      titreDecale(s, "Pour aller plus loin");
      let y = 1.25;
      if (xl) {
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y, w: 9.0, h: 0.75, fill: { color: VERT_CL }, line: { color: VERT_CL }, rectRadius: 0.1 });
        s.addImage({ data: ico.fichier, x: 0.75, y: y + 0.2, w: 0.35, h: 0.35 });
        s.addText([{ text: "Le fichier qui t'aide : ", options: { bold: false } }, { text: xl, options: { bold: true } }],
          { x: 1.3, y, w: 8.0, h: 0.75, fontFace: TEXTE_FONT, fontSize: 15, color: ENCRE, valign: "middle", isTextBox: true });
        y += 1.0;
      }
      if (src.length) {
        s.addText("Sources officielles", { x: 0.5, y, w: 9, h: 0.35, fontFace: TITRE_FONT, fontSize: 14, bold: true, color: ENCRE, isTextBox: true });
        const fsS = src.length > 5 ? 10 : 11.5;
        s.addText(src.map((l, i) => ({ text: l, options: { bullet: true, breakLine: i < src.length - 1 } })),
          { x: 0.5, y: y + 0.4, w: 9.0, h: 5.05 - (y + 0.4), fontFace: TEXTE_FONT, fontSize: fsS, color: GRIS, valign: "top", paraSpaceAfter: 4, isTextBox: true });
      }
      s.addNotes("Toutes les règles de ce chapitre viennent des sources officielles listées ici. Vérifie-les si plusieurs mois ont passé.");
    }
  }

  // ---------- Fin ----------
  const utm = `https://orionfrance.eu/offre?utm_source=ebook&utm_medium=pptx&utm_campaign=${METIER}&utm_content=${UTM_CONTENT}`;
  const sF = pres.addSlide({ masterName: "CONTENU" });
  sF.addText("Et maintenant ?", { placeholder: "title" });
  sF.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 1.3, w: 5.0, h: 3.6, fill: { color: ENCRE }, line: { color: ENCRE }, rectRadius: 0.12 });
  sF.addText([
    { text: `Le pack ${metierNom}`, options: { fontFace: TITRE_FONT, fontSize: 24, bold: true, color: JAUNE, breakLine: true } },
    { text: "3 guides courts, des fichiers Excel prêts à remplir, des check-lists et une affiche. Chaque règle avec sa source officielle.", options: { fontSize: 18, color: BLANC, breakLine: true } },
    { text: "Ce guide est pour ton établissement seulement : ne le revends pas et ne le mets pas en ligne.", options: { fontSize: 12, italic: true, color: "D9D7D0" } },
  ], { x: 0.75, y: 1.45, w: 4.5, h: 3.3, fontFace: TEXTE_FONT, valign: "top", paraSpaceAfter: 8, isTextBox: true });
  sF.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.75, y: 1.3, w: 3.75, h: 3.6, fill: { color: CORAIL_CL }, line: { color: CORAIL_CL }, rectRadius: 0.12 });
  sF.addText([
    { text: "Et pour la paperasse ?", options: { fontFace: TITRE_FONT, fontSize: 20, bold: true, color: ENCRE, breakLine: true } },
    { text: "Contrats, paie, déclarations (DSN, Urssaf), factures : Orion t'aide à les faire. 7 jours d'essai gratuit.", options: { fontSize: 16, color: ENCRE, breakLine: true } },
    { text: "orionfrance.eu/offre", options: { fontSize: 16, bold: true, color: ENCRE, hyperlink: { url: utm } } },
  ], { x: 5.95, y: 1.45, w: 3.4, h: 3.3, fontFace: TEXTE_FONT, valign: "top", paraSpaceAfter: 8, isTextBox: true });
  sF.addNotes("Merci d'avoir suivi ce guide. Utilise les check-lists chaque semaine. Ce guide est protégé : il est pour ton établissement seulement, ne le revends pas et ne le mets pas en ligne.");

  fs.mkdirSync(path.dirname(SORTIE), { recursive: true });
  await pres.writeFile({ fileName: SORTIE });
  if (APPLY_THEME) await APPLY_THEME(SORTIE, THEME);
  console.log("PPTX :", SORTIE);
})();
