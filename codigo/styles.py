import math, wood
from wood import DEFS, limb, joint, figure, INK, C, W
P=wood.POSES["wave"]
def skel(x,y,s):
    sh=(x,y+22*s); hip=(x,y+120*s)
    A=lambda p:(sh[0]+p[0]*s,sh[1]+p[1]*s); L=lambda p:(hip[0]+p[0]*s,hip[1]+p[1]*s)
    r=46*s; head=(x,y-r+6*s,r)
    return dict(neck=(x,y),sh=sh,hip=hip,le=A(P["ls"]),lh=A(P["le"]),re=A(P["rs"]),rh=A(P["re"]),
                lk=L(P["lk"]),lf=L(P["lf"]),rk=L(P["rk"]),rf=L(P["rf"]),head=head)
def segs(k): return [(k["neck"],k["hip"]),(k["sh"],k["le"]),(k["le"],k["lh"]),(k["sh"],k["re"]),(k["re"],k["rh"]),
                     (k["hip"],k["lk"]),(k["lk"],k["lf"]),(k["hip"],k["rk"]),(k["rk"],k["rf"])]
def face(x,y,r,col=INK,w=None,white=None):
    w=w or r*.09; ex=r*.33; ey=y-r*.12
    o=[]
    if white: o.append(f'<circle cx="{x-ex}" cy="{ey}" r="{r*.2}" fill="{white}"/><circle cx="{x+ex}" cy="{ey}" r="{r*.2}" fill="{white}"/>')
    o.append(f'<circle cx="{x-ex}" cy="{ey}" r="{r*.11}" fill="{col}"/><circle cx="{x+ex}" cy="{ey}" r="{r*.11}" fill="{col}"/>')
    o.append(f'<path d="M{x-ex-r*.18},{ey-r*.3} q{r*.18},{-r*.12} {r*.36},{-r*.02} M{x+ex-r*.18},{ey-r*.36} q{r*.18},{-r*.06} {r*.36},{r*.06}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M{x-r*.38},{y+r*.3} q{r*.42},{r*.32} {r*.78},{-r*.12}" stroke="{col}" stroke-width="{w*1.1}" fill="none" stroke-linecap="round"/>')
    return "".join(o)
def lines(k,col,w,extra=""):
    d=" ".join(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" for a,b in segs(k))
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none" {extra}/>'

X,Y,S=0,0,1.0  # drawn in card-local coords
def st_line(cx,cy):
    k=skel(cx,cy,1); x,y,r=k["head"]
    return lines(k,INK,13)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="12"/>'+face(x,y,r)
def st_wood(cx,cy): return figure(cx,cy,1,"wave","smirk","wood","tuft")
def st_olive(cx,cy):
    k=skel(cx,cy,1); x,y,r=k["head"]
    o=['<g filter="url(#sh)">']+[limb(*a,*b,8) for a,b in segs(k)]
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r*.95}" ry="{r*1.1}" fill="url(#olv)" stroke="#2F4A12" stroke-width="3"/>')
    o.append(f'<ellipse cx="{x}" cy="{y-r*1.02}" rx="{r*.28}" ry="{r*.14}" fill="#D9342B" stroke="#7a1410" stroke-width="2"/>')
    o.append(f'<ellipse cx="{x-r*.35}" cy="{y-r*.45}" rx="{r*.22}" ry="{r*.1}" fill="#fff" opacity=".35"/>')
    o.append(face(x,y,r,INK,None,"#fff")+'</g>'); return "".join(o)
def st_chalk(cx,cy):
    k=skel(cx,cy,1); x,y,r=k["head"]
    return f'<g filter="url(#chalk)">'+lines(k,"#F4F4EE",10)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#F4F4EE" stroke-width="9"/>'+face(x,y,r,"#F4F4EE")+'</g>'
def st_doodle(cx,cy):
    k=skel(cx,cy,1); x,y,r=k["head"]; col="#1F3FA8"
    return f'<g filter="url(#rough)">'+lines(k,col,6)+lines(k,col,3,'transform="translate(3,2)" opacity=".6"')+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="6"/><circle cx="{x+2}" cy="{y+2}" r="{r-3}" fill="none" stroke="{col}" stroke-width="3" opacity=".6"/>'+face(x,y,r,col)+'</g>'
def st_neon(cx,cy):
    k=skel(cx,cy,1); x,y,r=k["head"]; col="#3CF2FF"
    body=lines(k,col,9)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#FF4FD8" stroke-width="9"/>'+face(x,y,r,"#FF4FD8")
    return f'<g filter="url(#glow)">{body}</g>'
def st_clay(cx,cy):
    k=skel(cx,cy,1); x,y,r=k["head"]
    d=" ".join(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" for a,b in segs(k))
    o=['<g filter="url(#sh)">',f'<path d="{d}" stroke="#C94A2A" stroke-width="36" stroke-linecap="round" stroke-linejoin="round" fill="none"/>',
       f'<path d="{d}" stroke="#F06B42" stroke-width="28" stroke-linecap="round" stroke-linejoin="round" fill="none"/>',
       f'<path d="{d}" stroke="#FFB08F" stroke-width="7" stroke-linecap="round" fill="none" opacity=".6" transform="translate(-6,-5)"/>',
       f'<circle cx="{x}" cy="{y}" r="{r*1.08}" fill="url(#clay)" stroke="#B53E20" stroke-width="3"/>',
       f'<ellipse cx="{x-r*.4}" cy="{y-r*.5}" rx="{r*.25}" ry="{r*.13}" fill="#fff" opacity=".45"/>',face(x,y,r,INK,None,"#fff"),'</g>']
    return "".join(o)
def st_pixel(cx,cy):
    k=skel(cx,cy,1); x,y,r=k["head"]; p=12; cells=set()
    def plot(a,b):
        x0,y0=round(a[0]/p),round(a[1]/p); x1,y1=round(b[0]/p),round(b[1]/p)
        n=max(abs(x1-x0),abs(y1-y0),1)
        for i in range(n+1): cells.add((round(x0+(x1-x0)*i/n),round(y0+(y1-y0)*i/n)))
    for a,b in segs(k): plot(a,b)
    hx,hy,hr=round(x/p),round(y/p),round(r/p)
    for i in range(-hr-1,hr+2):
        for j in range(-hr-1,hr+2):
            dd=math.hypot(i,j)
            if hr-0.6<=dd<=hr+0.6: cells.add((hx+i,hy+j))
    o=[f'<rect x="{c[0]*p-p/2}" y="{c[1]*p-p/2}" width="{p}" height="{p}" fill="#1B1B3A"/>' for c in cells]
    for c in ((hx-1,hy-1),(hx+1,hy-1)): o.append(f'<rect x="{c[0]*p-p/2}" y="{c[1]*p-p/2}" width="{p}" height="{p}" fill="#1B1B3A"/>')
    for c in ((hx-1,hy+1),(hx,hy+1),(hx+1,hy+1)): o.append(f'<rect x="{c[0]*p-p/2}" y="{c[1]*p-p/2+4}" width="{p}" height="{p}" fill="#E94E77"/>')
    return "".join(o)
def st_paper(cx,cy):
    k=skel(cx,cy,1); x,y,r=k["head"]
    o=['<g filter="url(#paper)">']
    for i,(a,b) in enumerate(segs(k)):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); ang=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
        o.append(f'<g transform="translate({a[0]},{a[1]}) rotate({ang})"><rect x="-8" y="-10" width="{L+16}" height="20" fill="{["#2D6CDF","#F2F2EC"][i%2==0 and i<1]}" /></g>')
    for p in (k["le"],k["re"],k["lk"],k["rk"],k["sh"],k["hip"]): o.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="5" fill="#E8C547" stroke="#8a6d1a" stroke-width="2"/>')
    o.append(f'<path d="M{x-r},{y} a{r},{r} 0 1,1 {2*r},0 a{r},{r} 0 1,1 {-2*r},0" fill="#F7E4C8" transform="rotate(-4 {x} {y})"/>')
    o.append(face(x,y,r)+'</g>'); return "".join(o)
def st_shadow(cx,cy):
    k=skel(cx,cy,1); x,y,r=k["head"]
    return lines(k,"#111",15)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111"/>'+f'<circle cx="{x-15}" cy="{y-6}" r="9" fill="#fff"/><circle cx="{x+15}" cy="{y-6}" r="9" fill="#fff"/><path d="M{x-14},{y+16} q14,10 28,-2" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'

EXTRA_DEFS='''<defs>
<radialGradient id="olv" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#B9D46A"/><stop offset=".6" stop-color="#6E8F26"/><stop offset="1" stop-color="#3F5A14"/></radialGradient>
<radialGradient id="clay" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FF9A72"/><stop offset=".7" stop-color="#EE6038"/><stop offset="1" stop-color="#C94A2A"/></radialGradient>
<filter id="chalk"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/><feComponentTransfer><feFuncA type="discrete" tableValues="0 .7 1 1 .9 1"/></feComponentTransfer></filter>
<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6"/></filter>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="paper" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="3" dy="5" stdDeviation="3" flood-opacity=".35"/></filter>
<pattern id="lined" width="40" height="34" patternUnits="userSpaceOnUse"><rect width="40" height="34" fill="#FDFDF6"/><path d="M0,33 H40" stroke="#9EC3E6" stroke-width="2"/></pattern>
</defs>'''
STY=[("1 · CLÁSSICO","Traço preto, estilo animação viral",st_line,"#FFFFFF"),
     ("2 · MADEIRA","O atual: palito de madeira 3D",st_wood,"#FFF4D6"),
     ("3 · PALITO &amp; AZEITONA","Palito de petisco, cabeça de azeitona",st_olive,"#F6EBD2"),
     ("4 · GIZ","Desenho a giz no quadro da escola",st_chalk,"#2F4F3E"),
     ("5 · CADERNO","Rabisco a esferográfica no caderno",st_doodle,"url(#lined)"),
     ("6 · NÉON","Linhas brilhantes, estilo gamer",st_neon,"#0E0B1F"),
     ("7 · PLASTICINA","Boneco gordinho de massa",st_clay,"#FFE8D6"),
     ("8 · PIXEL","Retro 8-bit, videojogo antigo",st_pixel,"#BFE6C3"),
     ("9 · RECORTE","Papel recortado e colado",st_paper,"#D9B98C"),
     ("10 · SILHUETA","Preto total, olhos brancos",st_shadow,"#FFD23F")]
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="1340" viewBox="0 0 2000 1340">',DEFS,EXTRA_DEFS,'<rect width="2000" height="1340" fill="#EFE7DA"/>']
o.append(f'<text x="1000" y="78" text-anchor="middle" font-family="Archivo Black" font-size="54" fill="{INK}">PALITOONS — ESTILOS DO BONECO</text>')
for i,(n,d,fn,bg) in enumerate(STY):
    col,row=i%5,i//5; x0=30+col*390; y0=130+row*600; cx=x0+180; cy=y0+150
    o.append(f'<clipPath id="c{i}"><rect x="{x0}" y="{y0}" width="360" height="580" rx="24"/></clipPath>')
    o.append(f'<g clip-path="url(#c{i})"><rect x="{x0}" y="{y0}" width="360" height="580" fill="{bg}"/>')
    o.append(fn(cx,cy))
    dark=bg in ("#2F4F3E","#0E0B1F")
    o.append(f'<rect x="{x0}" y="{y0+478}" width="360" height="102" fill="{"#000" if dark else "#fff"}" opacity="{.35 if dark else .85}"/></g>')
    tc="#fff" if dark else INK
    o.append(f'<text x="{cx}" y="{y0+520}" text-anchor="middle" font-family="Archivo Black" font-size="27" fill="{tc}">{n}</text>')
    o.append(f'<text x="{cx}" y="{y0+557}" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="18" fill="{tc}" opacity=".85">{d}</text>')
o.append('</svg>'); open("styles.svg","w").write("\n".join(o))
