import math, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
OUT="/home/user/ebooks-commercants/00-strategie/logo/final/"
INK="#17171a";SUN="#ffd447";SUNT="#fff4c9";CORAL="#ff7a59";LEAF="#2f8f5b";SKY="#5b8def";LEAFT="#dcf2e3"
FR="/root/.fonts/Fraunces-700-normal.ttf";IS="/root/.fonts/InstrumentSans-700-normal.ttf"
_c={}
def shape(ff,text,size,spacing=0):
    if ff not in _c:
        tt=TTFont(ff);_c[ff]=(hb.Font(hb.Face(hb.Blob.from_file_path(ff))),tt,tt.getGlyphSet(),tt.getGlyphOrder(),tt["head"].unitsPerEm)
    font,tt,gs,order,upm=_c[ff];s=size/upm
    buf=hb.Buffer();buf.add_str(text);buf.guess_segment_properties();hb.shape(font,buf,{"kern":True})
    out=[];x=0
    for i,p in zip(buf.glyph_infos,buf.glyph_positions):
        out.append((gs[order[i.codepoint]],x*s,p.x_advance*s));x+=p.x_advance+spacing/s
    return out,x*s,s
def text_path(ff,text,size,x0,base,spacing=0):
    g,w,s=shape(ff,text,size,spacing);d="";gs=_c[ff][2]
    for gl,x,adv in g:
        pen=SVGPathPen(gs);gl.draw(TransformPen(pen,(s,0,0,-s,x0+x,base)));d+=pen.getCommands()
    return d,w
def arc_text(ff,text,size,cx,cy,r,spacing,top=True):
    g,w,s=shape(ff,text,size,spacing);d="";gs=_c[ff][2]
    total=w/r  # radians
    for gl,x,adv in g:
        mid=x+adv/2
        if top:
            a=-math.pi/2-total/2+mid/r  # angle of glyph centre
            rot=a+math.pi/2
            px,py=cx+r*math.cos(a),cy+r*math.sin(a)
            ca,sa=math.cos(rot),math.sin(rot)
            # glyph local: x from -adv/2.., baseline at 0, y up -> svg
            m=(s*ca,s*sa,s*sa,-s*ca)  # scale+flip then rotate
            # local point (u,v) font units -> (u*s - adv/2, -v*s) rotated + p
            ox=px+ca*(-adv/2); oy=py+sa*(-adv/2)
            pen=SVGPathPen(gs);gl.draw(TransformPen(pen,(s*ca,s*sa,s*sa,-s*ca,ox,oy)));d+=pen.getCommands()
        else:
            a=math.pi/2+total/2-mid/r
            rot=a-math.pi/2
            px,py=cx+r*math.cos(a),cy+r*math.sin(a)
            ca,sa=math.cos(rot),math.sin(rot)
            ox=px+ca*(-adv/2); oy=py+sa*(-adv/2)
            pen=SVGPathPen(gs);gl.draw(TransformPen(pen,(s*ca,s*sa,s*sa,-s*ca,ox,oy)));d+=pen.getCommands()
    return d
def rond(stroke=INK,fond=SUNT,uid="a"):
    # pastille ronde : escalier de blocs coupé par le cercle
    return f'''<defs><clipPath id="c{uid}"><circle cx="50" cy="50" r="44"/></clipPath></defs>
<circle cx="50" cy="50" r="44" fill="{fond}"/>
<g clip-path="url(#c{uid})" stroke="{stroke}" stroke-width="4.5">
<rect x="14" y="62" width="25" height="50" rx="5" fill="{CORAL}"/>
<rect x="39" y="45" width="25" height="67" rx="5" fill="{SUN}"/>
<rect x="64" y="28" width="25" height="84" rx="5" fill="{LEAF}"/></g>
<circle cx="26.5" cy="49" r="7" fill="{SKY}" stroke="{stroke}" stroke-width="4"/>
<circle cx="50" cy="50" r="44" fill="none" stroke="{stroke}" stroke-width="5"/>'''
def badge(stroke=INK,ring="#ffffff",txt=INK,uid="b"):
    inner=f'<g transform="translate(50 50) scale(0.66) translate(-50 -50)">{rond(stroke,SUNT,uid)}</g>'
    top=arc_text(IS,"PREMIER PAS",10.5,50,50,36.5,2.2,True)
    bot=arc_text(IS,"GUIDES POUR COMMERÇANTS",6.3,50,50,41.6,0.55,False)
    dots=f'<circle cx="{50-40.5}" cy="52" r="1.8" fill="{txt}"/><circle cx="{50+40.5}" cy="52" r="1.8" fill="{txt}"/>'
    return f'''<circle cx="50" cy="50" r="48" fill="{ring}" stroke="{stroke}" stroke-width="3.5"/>{inner}
<path d="{top}" fill="{txt}"/><path d="{bot}" fill="{txt}"/>{dots}'''
def svg(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.1f}" height="{h:.1f}" role="img" aria-label="Premier Pas">{b}{body}</svg>\n'
def lockup(sym,color,tag,uidbody):
    d,wd=text_path(FR,"Premier Pas",44,112,56 if tag else 63,-0.4)
    body=f'<g transform="scale(1)">{sym}</g><path d="{d}" fill="{color}"/>'
    W=112+wd+6
    if tag:
        dt,wt=text_path("/root/.fonts/InstrumentSans-600-normal.ttf","Guides pratiques pour commerçants",13.5,113,77,0.2)
        body+=f'<path d="{dt}" fill="{ "#5d5f66" if color==INK else "#cfcfd4"}"/>';W=max(W,113+wt+6)
    return svg(W,100,body)
files={
 "rond-symbole.svg":svg(100,100,rond()),
 "rond-symbole-fond-fonce.svg":svg(100,100,rond("#ffffff",SUNT,"d")),
 "rond-badge.svg":svg(100,100,badge()),
 "rond-badge-fond-fonce.svg":svg(100,100,badge("#ffffff",INK,"#ffffff","e")),
 "rond-logo.svg":lockup(rond(uid="f"),INK,False,"f"),
 "rond-logo-slogan.svg":lockup(rond(uid="g"),INK,True,"g"),
 "rond-logo-blanc.svg":lockup(rond("#ffffff",SUNT,"h"),"#ffffff",False,"h"),
 "favicon-rond.svg":svg(100,100,rond(INK,SUNT,"i").replace('stroke-width="4.5"','stroke-width="6"').replace('r="44" fill="none" stroke="#17171a" stroke-width="5"','r="44" fill="none" stroke="#17171a" stroke-width="7"')),
}
for n,c in files.items(): open(OUT+n,"w").write(c)
print("ok")
