// Usage : node rendu_pdf.js <fichier.html> <sortie.pdf> <apercu-prefixe>
// Fait le PDF A4 et une image PNG par page (pour vérifier).
const { chromium } = require('playwright');
(async () => {
  const [html, pdf, png] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1 });
  await p.goto('file://' + require('path').resolve(html)); await p.waitForTimeout(400);
  await p.pdf({ path: pdf, format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  const n = await p.$$eval('.page', e => e.length);
  for (let i = 0; i < n; i++) { const el = (await p.$$('.page'))[i]; await el.screenshot({ path: `${png}-${i + 1}.png` }); }
  await b.close();
})();
