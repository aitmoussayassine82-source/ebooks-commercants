INK="#17171a";SUN="#ffd447";CORAL="#ff7a59";LEAF="#2f8f5b";SKY="#5b8def";SUNT="#fff4c9";LEAFT="#dcf2e3"
def sym(k,ink=INK,bg=None):
    if k=="A":  # la marche + toi
        return f'''<svg viewBox="0 0 64 64"><rect x="3" y="3" width="58" height="58" rx="17" fill="{SUN}" stroke="{ink}" stroke-width="3.5"/>
<path d="M12 50h40V16H42v11H32v11H22v12z" fill="{INK}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>
<circle cx="17" cy="42.5" r="5.5" fill="{CORAL}" stroke="{INK}" stroke-width="3"/></svg>'''
    if k=="B":  # blocs qui montent
        return f'''<svg viewBox="0 0 64 64"><rect x="4" y="42" width="19" height="18" rx="4" fill="{CORAL}" stroke="{ink}" stroke-width="3.5"/>
<rect x="23" y="28" width="19" height="32" rx="4" fill="{SUN}" stroke="{ink}" stroke-width="3.5"/>
<rect x="42" y="14" width="19" height="46" rx="4" fill="{LEAF}" stroke="{ink}" stroke-width="3.5"/>
<circle cx="13.5" cy="33" r="5.5" fill="{SKY}" stroke="{ink}" stroke-width="3"/></svg>'''
    if k=="C":  # boutique + marche
        sc=""
        cols=[SUN,"#fff",SUN,"#fff",SUN]
        for i,c in enumerate(cols):
            x=6+i*10.4
            sc+=f'<path d="M{x} 20h10.4v5a5.2 5.2 0 0 1-10.4 0z" fill="{c}" stroke="{ink}" stroke-width="3" stroke-linejoin="round"/>'
        return f'''<svg viewBox="0 0 64 64"><path d="M10 26v26h44V26" fill="{"#fff" if ink==INK else INK}" stroke="{ink}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M12 8h40l6 12H6z" fill="{SUN}" stroke="{ink}" stroke-width="3.5" stroke-linejoin="round"/>{sc}
<path d="M26 52V37a6 6 0 0 1 12 0v15" fill="{LEAFT}" stroke="{ink}" stroke-width="3" stroke-linejoin="round"/>
<path d="M4 59h56" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/><path d="M22 55h20" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>
<circle cx="35" cy="45" r="1.8" fill="{ink}"/></svg>'''
    return ""
def word(k,ink=INK,tag=True,size=1):
    t=f'<div class="tag" style="color:{ "#cfcfd4" if ink!=INK else "#5d5f66"}">Guides pratiques pour commerçants</div>' if tag else ""
    if k=="D":
        return f'''<div class="wm"><div class="name" style="color:{ink}">Premier <span class="hl">Pas</span></div>{t}</div>'''
    return f'<div class="wm"><div class="name" style="color:{ink}">Premier Pas</div>{t}</div>'
def lockup(k,dark=False):
    ink="#fff" if dark else INK
    s=sym(k,ink=ink)
    return f'<div class="lock">{"<div class=s>"+s+"</div>" if s else ""}{word(k,ink)}</div>'
def icon(k,px):
    if k=="D":
        return f'<div class="dic" style="width:{px}px;height:{px}px;font-size:{px*0.62}px">P</div>'
    return f'<div style="width:{px}px;height:{px}px">{sym(k)}</div>'
names={"A":("La marche","Le carré jaune du site, en plus net : un escalier, et le petit rond corail, c'est toi, prêt à faire le premier pas."),
"B":("Les blocs qui montent","Trois blocs de couleur en escalier, et toi (le rond bleu) au pied. On avance pas à pas. Gai, comme les illustrations du site."),
"C":("La boutique","Une petite boutique avec son store et sa marche devant la porte. On comprend tout de suite : c'est pour les commerçants."),
"D":("Juste le nom","Pas de dessin : le nom, avec « Pas » surligné en jaune comme au stabilo. Simple et chic.")}
cards=""
for k,(n,d) in names.items():
    cards+=f'''<section class="card"><div class="head"><span class="k">{k}</span><div><h2>{n}</h2><p>{d}</p></div></div>
<div class="row"><div class="light">{lockup(k)}</div><div class="dark">{lockup(k,True)}</div></div>
<div class="icons"><span>En petit (icône, favicon) :</span>{icon(k,64)}{icon(k,32)}{icon(k,16)}</div></section>'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Fraunces;src:url(file:///root/.fonts/Fraunces-700-normal.ttf);font-weight:700}}
@font-face{{font-family:Inst;src:url(file:///root/.fonts/InstrumentSans-400-normal.ttf);font-weight:400}}
@font-face{{font-family:Inst;src:url(file:///root/.fonts/InstrumentSans-600-normal.ttf);font-weight:600}}
body{{margin:0;background:#fff;font-family:Inst;color:{INK};padding:40px}}
h1{{font-family:Fraunces;font-size:38px;margin:0 0 6px}} .sub{{color:#5d5f66;margin:0 0 30px;font-size:17px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:26px}}
.card{{border:2px solid {INK};border-radius:22px;padding:24px;background:#fff}}
.head{{display:flex;gap:14px;align-items:flex-start;margin-bottom:18px}} .k{{flex:none;width:40px;height:40px;border-radius:12px;background:{SUN};border:2px solid {INK};display:grid;place-items:center;font-family:Fraunces;font-size:22px}}
h2{{font-family:Fraunces;margin:0 0 4px;font-size:23px}} .head p{{margin:0;color:#5d5f66;font-size:15px;line-height:1.4}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:12px}} .light,.dark{{border-radius:16px;padding:26px 18px;display:flex;align-items:center;justify-content:center;min-height:120px}}
.light{{background:#fbfbf8;border:1.5px solid #e6e4df}} .dark{{background:{INK}}}
.lock{{display:flex;align-items:center;gap:12px}} .lock .s{{width:54px;height:54px;flex:none}} svg{{width:100%;height:100%;display:block}}
.name{{font-family:Fraunces;font-weight:700;font-size:29px;line-height:1;letter-spacing:-.5px;white-space:nowrap}} .tag{{white-space:nowrap;font-size:11.5px;margin-top:6px;font-weight:600;letter-spacing:.2px}}
.hl{{background:linear-gradient(transparent 48%,{SUN} 48%,{SUN} 88%,transparent 88%);padding:0 3px;border-radius:2px}} .dark .hl{{color:{INK};background:{SUN};border-radius:6px;padding:0 6px}}
.icons{{display:flex;align-items:center;gap:16px;margin-top:16px;color:#5d5f66;font-size:14px}}
.dic{{background:{SUN};border:2px solid {INK};border-radius:28%;display:grid;place-items:center;font-family:Fraunces;font-weight:700;box-sizing:border-box;line-height:1}}
</style></head><body><h1>Logo Premier Pas — 4 pistes</h1><p class="sub">Mêmes couleurs et mêmes polices que le site (Fraunces + Instrument Sans). Choisis une piste, je la peaufine.</p>
<div class="grid">{cards}</div></body></html>'''
open("logo-pistes.html","w").write(html)
