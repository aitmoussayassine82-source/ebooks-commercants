"""Assemble un ebook en PDF avec Chrome (quand WeasyPrint ne marche pas, ex. Windows sans GTK).

Usage, depuis la racine du projet :
  uv run -q --with pypdfium2 --with pillow python -X utf8 07-export/scripts/assembler-ebook-chrome.py 02-ebooks/esthetique/ebook-1-en-regle 07-export/pdf/<nom>.pdf
Même contenu et mêmes styles que assembler-ebook.sh. Demande internet (polices Google).
"""
import glob, html, os, re, subprocess, sys, tempfile
from pathlib import Path
import pypdfium2 as pdfium

CHROME = os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
ebook, sortie = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
modele = Path(__file__).resolve().parents[2] / "02-ebooks" / "_modele"
chap = ebook / "chapitres"
lire = lambda p: Path(p).read_text(encoding="utf-8")

fichiers = [ebook / "assemblage/00-debut.md", *sorted(glob.glob(str(chap / "[0-9][0-9]-*.md"))), ebook / "assemblage/99-fin.md"]
md = "\n\n".join(lire(f) for f in fichiers)
page = subprocess.run(
    ["pandoc", "-f", "markdown", "-t", "html5", "--section-divs", "--toc", "--toc-depth=1", "-B", str(ebook / "assemblage/couverture.html"),
     f"--template={modele / 'modele-page.html'}", f"--lua-filter={modele / 'chapitre-numero.lua'}"],
    input=md, capture_output=True, encoding="utf-8", check=True).stdout

# Schémas dans la page : une image SVG externe n'aurait pas accès aux polices.
page = re.sub(r'<img\s+src="([^"]+\.svg)"\s+alt="([^"]*)"\s*/?>',
              lambda m: lire(chap / m[1]).replace("<svg ", f'<svg class="schema" role="img" aria-label="{m[2]}" ', 1), page)
assert '<img' not in page, "image non intégrée"
# Espaces insécables du français (« », : ; ! ? € min), seulement dans le texte visible.
insecable = lambda s: re.sub(r"(?<=«) | (?=[»:;!?€])|(?<=\d) (?=min\b)", "\u00a0", s)
page = re.sub(r">[^<]+<", lambda m: insecable(m[0]), page)

texte = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
css_str = lambda s: '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
meta = lambda c: texte(re.search(rf'<div class="{c}">(.*?)</div>', page, re.S)[1])
chapitres = [(m[1], texte(m[2])) for m in re.finditer(r'<section\s+id="([^"]+)"\s+class="level1[^"]*"[^>]*>\s*<h1[^>]*>(.*?)</h1>', page, re.S)]
assert chapitres, "aucun chapitre trouvé"

css = lire(modele / "style.css") + lire(modele / "style-premier-pas.css") + f"""
@page {{ @top-left {{ content: {css_str(meta('meta-pack'))}; }} @top-right {{ content: ""; }} @bottom-left {{ content: {css_str(meta('meta-version'))}; }} }}
""" + "\n".join(f'#{i} {{ page: p{n}; }} @page p{n} {{ @top-right {{ content: {css_str(re.sub(r'^(Chapitre [0-9]+) ', r'\1 · ', t))}; }} }}' for n, (i, t) in enumerate(chapitres)) + """
@page { @bottom-right { margin: 6mm 0 7mm; } }
table, .source, p:has(+ table) { break-inside: avoid; }
body { padding: 0 0.5mm; }
p:has(+ table), p:has(+ ul), p:has(+ .checklist) { break-after: avoid; }
* { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
td:first-child { width: auto !important; }
h1 .numero { width: fit-content; }
figure svg.schema { width: 90%; height: auto; border: 1.3px solid var(--couleur-texte); border-radius: 8px; padding: 2.5mm; box-sizing: border-box; }
nav#TOC li a { display: flex; gap: 2mm; } nav#TOC li a::after { content: none; } nav#TOC .pg { margin-left: auto; color: var(--couleur-doux); }
"""
polices = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Instrument+Sans:ital,wght@0,400..700;1,400..700&display=block" rel="stylesheet">'
# La couverture (pleine page) est imprimée à part : mélangée aux pages à marges, Chrome réduit tout le document.
debut, fin = page.index('<div class="couverture">'), page.index('<nav id="TOC"')
habiller = lambda corps, plus="": f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">{polices}<style>{css}{plus}</style></head><body>{corps}</body></html>'
couverture = habiller(page[debut:fin], "@page { margin: 0; @top-left { content: none; } @top-right { content: none; } @bottom-left { content: none; } @bottom-right { content: none; background: none; border: none; } } body { padding: 0; } .couverture { page: auto; height: 209.8mm; } .meta-pack, .meta-version { display: none; }")
page = habiller('<div style="height:1px"></div>' + page[fin:page.index("</body>")], "nav#TOC { break-before: page; }")

def imprimer(contenu, sortie=sortie):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        (Path(d) / "e.html").write_text(contenu, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={d}/ch", "--no-pdf-header-footer",
                        "--virtual-time-budget=8000", f"--print-to-pdf={sortie}", (Path(d) / "e.html").as_uri()], check=True, capture_output=True)
    doc = pdfium.PdfDocument(str(sortie)); pages = [p.get_textpage().get_text_range() for p in doc]; doc.close()
    return pages

def page_de(pages, titre, depart):
    """Page dont le CORPS (pas l'en-tête) commence par ce titre."""
    cle = re.sub(r"\W", "", titre)
    for n in range(depart, len(pages)):
        if re.sub(r"\W", "", pages[n]).count(cle) >= 2:
            return n
    sys.exit(f"Titre introuvable dans le PDF : {titre}")

# Deux passages : Chrome ne sait pas écrire les numéros de page du sommaire.
def sommaire(pages):
    p, n = page, 1
    for ident, titre in chapitres:
        n = page_de(pages, titre, n)
        p, k = re.subn(rf'(<a\s+href="#{re.escape(ident)}"[^>]*>)(.*?)</a>', rf'\1<span>\2</span><span class="pg">{n + 1}</span></a>', p, count=1, flags=re.S)
        assert k == 1, ident
        n += 1
    return p

avant = imprimer(page)
finale = sommaire(avant)
apres = imprimer(finale)
assert sommaire(apres) == finale, "les numéros du sommaire ont bougé"
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
    assert len(imprimer(couverture, Path(d) / "c.pdf")) == 1, "la couverture doit tenir sur 1 page"
    doc, c = pdfium.PdfDocument(sortie.read_bytes()), pdfium.PdfDocument(str(Path(d) / "c.pdf"))
    doc.del_page(0); doc.import_pages(c, index=0); doc.save(str(sortie)); c.close(); doc.close()
print(f"PDF : {sortie} ({len(apres)} pages)")
