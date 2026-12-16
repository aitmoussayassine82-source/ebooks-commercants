import re
exec(open('posts.py').read().split('# POST 1')[0])
badge=open(L+"rond-badge.svg").read(); badge=re.sub(r'width="[\d.]+" height="[\d.]+"','height="300"',badge,count=1)
def chipm(t,c,soon=False):
    return f'<span style="font-weight:700;font-size:32px;border:3px solid #17171a;border-radius:999px;padding:12px 28px;background:{c};{"opacity:.55;border-style:dashed;" if soon else ""}">{t}</span>'
p1=page(f"""
<div style="position:absolute;inset:0;background:#fff4c9"></div>
<div style="position:absolute;left:0;right:0;top:110px;display:flex;justify-content:center">{badge}</div>
<div style="position:absolute;left:80px;right:80px;top:470px;text-align:center">
 <div style="font-weight:700;font-size:34px;letter-spacing:3px;color:#2f8f5b">BIENVENUE CHEZ PREMIER PAS 👋</div>
 <h1 style="font-size:84px;line-height:1.03;margin-top:26px">Fais le premier pas, sans te perdre dans la paperasse.</h1>
 <p style="font-size:36px;line-height:1.4;margin:34px 0 0">Des guides simples pour les petits commerçants.<br>Tu sais <b>quoi faire</b>, <b>dans quel ordre</b>, et <b>pourquoi</b>.</p>
 <div style="display:flex;gap:16px;justify-content:center;flex-wrap:wrap;margin-top:50px">{chipm("🍔 Snack","#ffe5db")}{chipm("✂️ Coiffeur","#dcf2e3")}{chipm("🍽️ Restaurant · bientôt","#fff",True)}</div>
</div>
<div class=foot style="text-align:center"><b>Suis-nous pour ne rien rater · lien en bio</b></div>
""")
def card(n,col,titre,txt,ic):
    return f'''<div class=card style="padding:44px 40px;display:flex;gap:28px;align-items:flex-start;box-shadow:8px 8px 0 #17171a">
<div style="flex:none;width:96px;height:96px;border-radius:26px;background:{col};border:3px solid #17171a;display:grid;place-items:center;font-size:50px">{ic}</div>
<div><div style="font-family:Fraunces;font-weight:700;font-size:44px;line-height:1.1">{titre}</div><div style="font-size:33px;line-height:1.4;margin-top:12px">{txt}</div></div></div>'''
p2=page(f"""
<div class=top>{logo}<span class=chip>Nos services</span></div>
<div style="position:absolute;left:72px;right:72px;top:190px">
 <h1 style="font-size:86px;line-height:1.02">Ce qu'on te propose</h1>
 <div style="display:flex;flex-direction:column;gap:40px;margin-top:60px">
 {card(1,"#ffd447","Un pack par métier","3 guides illustrés pour ton commerce : les règles, l'embauche, la sécurité. Avec des check-lists.","📘")}
 {card(2,"#dcf2e3","Une checklist gratuite","Les étapes pour créer ton entreprise, à cocher une par une.","✅")}
 {card(3,"#e2ecfd","De l'aide pour le faire","Pour la paperasse (paie, déclarations), notre partenaire <b>Orion</b> peut s'en occuper avec toi.","🤝")}
 </div>
</div>
<div class=foot><b>Sans abonnement · chaque règle avec sa source officielle · lien en bio</b></div>
""")
def step(n,col,h,titre,txt,left,fg="#17171a"):
    return f'''<div style="position:absolute;left:{left}px;bottom:0;width:300px;height:{h}px;background:{col};color:{fg};border:4px solid #17171a;border-radius:26px 26px 0 0;padding:26px 24px">
<div style="width:64px;height:64px;border-radius:50%;background:#fff;border:3px solid #17171a;display:grid;place-items:center;font-family:Fraunces;font-weight:700;font-size:36px;color:#17171a">{n}</div>
<div style="font-family:Fraunces;font-weight:700;font-size:38px;line-height:1.08;margin-top:18px">{titre}</div><div style="font-size:26px;line-height:1.35;margin-top:10px">{txt}</div></div>'''
p3=page(f"""
<div class=top>{logo}<span class=chip>Comment ça marche</span></div>
<div style="position:absolute;left:72px;right:72px;top:190px">
 <h1 style="font-size:86px;line-height:1.02">3 pas pour<br><span style="background:#dcf2e3;padding:0 14px;border-radius:14px">y voir clair</span></h1>
 <p style="font-size:34px;line-height:1.4;margin:26px 0 0">On avance marche par marche, comme dans notre logo.</p>
</div>
<div style="position:absolute;left:72px;right:72px;bottom:140px;height:700px">
 {step(1,"#ff7a59",380,"Choisis ton métier","Snack, coiffeur… ton pack est fait pour toi.",0)}
 {step(2,"#ffd447",540,"Lis ton guide","Des schémas et des exemples, pas un pavé de texte.",318)}
 {step(3,"#2f8f5b",700,"Coche ta check-list","Chaque règle a sa source officielle.",636,"#fff")}
</div>
<div style="position:absolute;left:60px;right:60px;bottom:136px;height:6px;background:#17171a;border-radius:3px"></div>
<div class=foot><b>Commence par la checklist gratuite · lien en bio</b></div>
""")
O="/home/user/ebooks-commercants/08-lancement/posts-lancement/"
import os;os.makedirs(O,exist_ok=True)
for n,h in [("lancement-1-bienvenue",p1),("lancement-2-nos-services",p2),("lancement-3-comment-ca-marche",p3)]:
    open(O+n+".html","w").write(h)
print("ok")
