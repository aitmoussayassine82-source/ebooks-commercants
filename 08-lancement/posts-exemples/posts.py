import re
L="/home/user/ebooks-commercants/00-strategie/logo/final/"
def inl(f,h):
    s=open(L+f).read(); s=re.sub(r'width="[\d.]+" height="[\d.]+"',f'height="{h}"',s,count=1); return s
logo=inl("rond-logo.svg",62); logow=inl("rond-logo-blanc.svg",62)
CSS="""@font-face{font-family:Fraunces;src:url(file:///root/.fonts/Fraunces-700-normal.ttf);font-weight:700}
@font-face{font-family:Fraunces;src:url(file:///root/.fonts/Fraunces-600-normal.ttf);font-weight:600}
@font-face{font-family:Inst;src:url(file:///root/.fonts/InstrumentSans-400-normal.ttf);font-weight:400}
@font-face{font-family:Inst;src:url(file:///root/.fonts/InstrumentSans-600-normal.ttf);font-weight:600}
@font-face{font-family:Inst;src:url(file:///root/.fonts/InstrumentSans-700-normal.ttf);font-weight:700}
*{box-sizing:border-box}body{margin:0;width:1080px;height:1350px;font-family:Inst;color:#17171a;background:#fff;position:relative;overflow:hidden}
.top{position:absolute;left:72px;right:72px;top:60px;display:flex;justify-content:space-between;align-items:center}
.chip{font-weight:700;font-size:26px;border:3px solid #17171a;border-radius:999px;padding:10px 24px;background:#fff4c9}
h1{font-family:Fraunces;font-weight:700;letter-spacing:-1.5px;margin:0}
.foot{position:absolute;left:72px;right:72px;bottom:56px;font-size:21px;color:#5d5f66;line-height:1.4}
.foot b{color:#17171a}
.card{border:4px solid #17171a;border-radius:40px;background:#fff}
"""
def page(body,extra=""): return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra}</style></head><body>{body}</body></html>"
# POST 1 : vrai ou faux
p1=page(f"""
<div class=top>{logo}<span class=chip>Pack Coiffeur</span></div>
<div style="position:absolute;left:72px;right:72px;top:200px">
 <div style="font-weight:700;font-size:34px;letter-spacing:3px;color:#2f8f5b">VRAI OU FAUX&nbsp;?</div>
 <div class=card style="margin-top:26px;padding:54px 56px 60px;background:#e2ecfd;position:relative">
  <h1 style="font-size:76px;line-height:1.05">«&nbsp;Mon apprentie de 17 ans peut travailler le dimanche.&nbsp;»</h1>
  <div style="position:absolute;right:-18px;bottom:-46px;transform:rotate(-8deg);background:#ff7a59;color:#fff;border:4px solid #17171a;border-radius:28px;padding:16px 44px;font-family:Fraunces;font-weight:700;font-size:78px;box-shadow:8px 8px 0 #17171a">FAUX</div>
 </div>
 <div style="margin-top:96px;font-size:37px;line-height:1.38">
  Pour un apprenti <b>de moins de 18 ans</b>, le dimanche n'est permis que dans certains métiers (restauration, boulangerie, fleurs…).<br><br>
  <span style="background:#ffd447;padding:2px 10px;border-radius:8px;font-weight:700">La coiffure n'est pas dans la liste.</span> Donc le dimanche, c'est repos.
 </div>
 <div style="display:flex;gap:12px;margin-top:56px"><div style="flex:1;border:3px solid #17171a;border-radius:18px;padding:14px 0;text-align:center;font-weight:700;font-size:26px;background:#fff">LUN<div style="font-size:22px;font-weight:600;margin-top:4px">&nbsp;</div></div><div style="flex:1;border:3px solid #17171a;border-radius:18px;padding:14px 0;text-align:center;font-weight:700;font-size:26px;background:#fff">MAR<div style="font-size:22px;font-weight:600;margin-top:4px">&nbsp;</div></div><div style="flex:1;border:3px solid #17171a;border-radius:18px;padding:14px 0;text-align:center;font-weight:700;font-size:26px;background:#fff">MER<div style="font-size:22px;font-weight:600;margin-top:4px">&nbsp;</div></div><div style="flex:1;border:3px solid #17171a;border-radius:18px;padding:14px 0;text-align:center;font-weight:700;font-size:26px;background:#fff">JEU<div style="font-size:22px;font-weight:600;margin-top:4px">&nbsp;</div></div><div style="flex:1;border:3px solid #17171a;border-radius:18px;padding:14px 0;text-align:center;font-weight:700;font-size:26px;background:#fff">VEN<div style="font-size:22px;font-weight:600;margin-top:4px">&nbsp;</div></div><div style="flex:1;border:3px solid #17171a;border-radius:18px;padding:14px 0;text-align:center;font-weight:700;font-size:26px;background:#fff">SAM<div style="font-size:22px;font-weight:600;margin-top:4px">&nbsp;</div></div><div style="flex:1;border:3px solid #17171a;border-radius:18px;padding:14px 0;text-align:center;font-weight:700;font-size:26px;background:#ff7a59;color:#fff">DIM<div style="font-size:22px;font-weight:600;margin-top:4px">repos</div></div></div>
 
</div>
<div class=foot>Source : Code du travail, article R3164-1 (legifrance.gouv.fr) · à jour au 16/12/2026<br><b>Le guide complet : lien en bio</b></div>
""")
# POST 2 : la phrase à copier
p2=page(f"""
<div class=top>{logo}<span class=chip>Micro-entrepreneur</span></div>
<div style="position:absolute;left:72px;right:72px;top:190px">
 <h1 style="font-size:82px;line-height:1.02">La phrase à mettre<br>sur <span style="background:#dcf2e3;padding:0 14px;border-radius:14px">chaque note</span></h1>
 <p style="font-size:34px;line-height:1.4;margin:28px 0 0">Tu es en micro-entreprise et tu ne factures pas la TVA&nbsp;? Cette mention doit apparaître, mot pour mot&nbsp;:</p>
 <div class=card style="margin-top:44px;padding:40px 48px;transform:rotate(-1.5deg);box-shadow:12px 12px 0 #17171a">
  <div style="display:flex;justify-content:space-between;font-weight:700;font-size:28px"><span>NOTE N° 0042</span><span style="color:#5d5f66;font-weight:600">Salon Sofia</span></div>
  <div style="border-top:3px dashed #e6e4df;margin:22px 0;"></div>
  <div style="display:flex;justify-content:space-between;font-size:30px;margin:10px 0"><span>Coupe + brushing</span><span>— €</span></div>
  <div style="display:flex;justify-content:space-between;font-size:30px;margin:10px 0"><span>Couleur</span><span>— €</span></div>
  <div style="border-top:3px dashed #e6e4df;margin:22px 0"></div>
  <div style="font-size:33px;font-weight:700;background:#ffd447;border:3px solid #17171a;border-radius:16px;padding:16px 20px;text-align:center">TVA non applicable - article 293 B du CGI</div>
 </div>
 <p style="font-size:34px;line-height:1.4;margin:60px 0 0;color:#17171a">⚠️ Sans elle, tu risques un <b>redressement</b>.</p>
 <div class=card style="margin-top:34px;padding:28px 36px;background:#fff4c9;font-size:31px;line-height:1.4;display:flex;gap:20px;align-items:center"><span style="font-size:46px">💡</span><span><b>Astuce :</b> mets-la une fois pour toutes dans le modèle de ta note. Elle sera toujours là.</span></div>
</div>
<div class=foot>Source : entreprendre.service-public.gouv.fr, fiche F21746 · à jour au 16/12/2026<br>Exemple de note inventé · <b>Le guide complet : lien en bio</b></div>
""")
# POST 3 : patron non coiffeur (fond foncé)
p3=page(f"""
<div class=top>{logow}<span class=chip>Ouvrir un salon</span></div>
<div style="position:absolute;left:72px;right:72px;top:180px;color:#fff">
 <h1 style="font-size:80px;line-height:1.03">«&nbsp;Je ne suis pas coiffeur. Je peux ouvrir un salon&nbsp;?&nbsp;»</h1>
 <div style="margin-top:44px;display:inline-block;background:#2f8f5b;border:4px solid #fff;border-radius:24px;padding:12px 34px;font-family:Fraunces;font-weight:700;font-size:60px">Oui, mais…</div>
 <div style="margin-top:40px;display:flex;flex-direction:column;gap:18px">
  <div class=card style="padding:30px 36px;font-size:34px;line-height:1.35;color:#17171a;display:flex;gap:22px;align-items:flex-start"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:#ffd447;border:3px solid #17171a;display:grid;place-items:center;font-family:Fraunces;font-weight:700">1</span><span>Le salon doit être sous le <b>contrôle effectif et permanent</b> d'une personne qualifiée.</span></div>
  <div class=card style="padding:30px 36px;font-size:34px;line-height:1.35;color:#17171a;display:flex;gap:22px;align-items:flex-start"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:#ff7a59;border:3px solid #17171a;display:grid;place-items:center;font-family:Fraunces;font-weight:700">2</span><span>Cette personne a un <b>BP</b>, un <b>brevet de maîtrise</b> ou un diplôme de niveau égal ou supérieur. <b>Un CAP seul ne suffit pas</b> pour ce rôle.</span></div>
  <div class=card style="padding:30px 36px;font-size:34px;line-height:1.35;color:#17171a;display:flex;gap:22px;align-items:flex-start;background:#dcf2e3"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:#5b8def;border:3px solid #17171a;display:grid;place-items:center;font-family:Fraunces;font-weight:700;color:#fff">3</span><span>Avant de te lancer, demande à ta <b>CMA</b> comment déclarer cette personne.</span></div>
 </div>
</div>
<div class=foot style="color:#cfcfd4">Source : Code de l'artisanat, articles L121-1 et R121-2 (legifrance.gouv.fr) · à jour au 16/12/2026<br><b style="color:#fff">Le guide complet : lien en bio</b></div>
""","body{background:#17171a}")
O="/home/user/ebooks-commercants/08-lancement/posts-exemples/"
for n,h in [("post-1-vrai-ou-faux",p1),("post-2-phrase-tva",p2),("post-3-patron-non-coiffeur",p3)]:
    open(O+n+".html","w").write(h)
print("ok")
