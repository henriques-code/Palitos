# Palitoons — "toque" nas 7 personagens aprovadas (rig.py), SEM mudar o desenho, cores nem personalidades.
# Decisão do João (23/11/2026): nada de personagens novas; 2D original melhorado.
# O que este módulo acrescenta (basta "import rig_plus" depois de "import rig"):
#  1. Traço com espessura variável (contorno mais grosso em baixo/direita, mais fino em cima/esquerda).
#  2. Luz e sombra: brilho no topo da cabeça, sombra própria em cabeça, tronco e membros.
#  3. Mãos com dedos (3 dedos + polegar), orientadas pelo antebraço; punho e dedo a apontar.
#  4. Mais expressões e bocas (inclui as do S05) e visemas de lip sync.
#  5. Esqueleto 2D com joelhos e cotovelos: ciclo de andar, sentado de frente, agachado, salto, corrida.
import math
import rig, premium
from premium import K, OW, WOOD, WOODSH

def _mix(c1,c2,k):
    a=[int(c1[i:i+2],16) for i in (1,3,5)]; b=[int(c2[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join(f'{int(a[j]+(b[j]-a[j])*k):02X}' for j in range(3))
def light(c,k=0.45): return _mix(c,"#FFFFFF",k)
def dark(c,k=0.25): return _mix(c,"#000000",k)

# ---------------------------------------------------------------- 1+2. cabeça com traço variável, sombra e brilho
def head(cx,cy,rx,ry,base=WOOD,shade=WOODSH,cid="h"):
    o=[f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath>',
       # traço variável: "sombra de contorno" desviada para baixo/direita, por trás
       f'<ellipse cx="{cx+3}" cy="{cy+5}" rx="{rx+OW*0.75}" ry="{ry+OW*0.8}" fill="{K}"/>',
       f'<ellipse cx="{cx-1}" cy="{cy-1}" rx="{rx+OW*0.32}" ry="{ry+OW*0.32}" fill="{K}"/>',
       f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{base}"/>',
       f'<g clip-path="url(#{cid})">'
       # sombra própria (lado direito e queixo) em forma de crescente suave
       f'<ellipse cx="{cx+rx*.28}" cy="{cy-ry*.12}" rx="{rx*.95}" ry="{ry*1.02}" fill="none" stroke="{shade}" stroke-width="{rx*.38}"/>'
       f'<ellipse cx="{cx-rx*.12}" cy="{cy-ry*.25}" rx="{rx*1.05}" ry="{ry*1.1}" fill="none" stroke="{shade}" stroke-width="{rx*.14}" opacity=".55"/>'
       # luz de recorte (rim light) no lado esquerdo + brilho no topo
       f'<path d="M{cx-rx*.92},{cy+ry*.15} Q{cx-rx*.98},{cy-ry*.6} {cx-rx*.45},{cy-ry*.92}" stroke="{light(base,.55)}" stroke-width="{rx*.07}" fill="none" stroke-linecap="round" opacity=".85"/>'
       f'<ellipse cx="{cx-rx*.38}" cy="{cy-ry*.62}" rx="{rx*.26}" ry="{ry*.11}" fill="#FFFFFF" opacity=".55" transform="rotate(-22 {cx-rx*.38} {cy-ry*.62})"/>'
       f'<circle cx="{cx-rx*.14}" cy="{cy-ry*.74}" r="{rx*.04}" fill="#FFFFFF" opacity=".7"/>'
       f'</g>']
    return "".join(o)
rig.head=head; premium.head=head

def stick_neck(x,y,w,h):
    return (f'<rect x="{x-w/2+2}" y="{y+2}" width="{w+3}" height="{h}" rx="{w*.3}" fill="{K}"/>'
            f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="{w*.3}" fill="{WOOD}" stroke="{K}" stroke-width="{OW*.6}"/>'
            f'<rect x="{x+w*.12}" y="{y+4}" width="{w*.32}" height="{h-8}" fill="{WOODSH}" opacity=".75"/>'
            f'<rect x="{x-w*.38}" y="{y+5}" width="{w*.12}" height="{h-10}" fill="#FBE3BA" opacity=".9"/>'
            f'<path d="M{x-w*.05},{y+h*.18} q3,{h*.2} 0,{h*.45} M{x+w*.05},{y+h*.55} q-2,{h*.12} 0,{h*.28}" stroke="#B9874E" stroke-width="3" fill="none" opacity=".75"/>')
rig.stick_neck=stick_neck; premium.stick_neck=stick_neck

# ---------------------------------------------------------------- 3. membros com volume + mãos com dedos
def _tube(pts,col,w=18):
    d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    d2="M"+" L".join(f"{x+2:.1f},{y+3:.1f}" for x,y in pts)
    dl="M"+" L".join(f"{x-w*.18:.1f},{y-1:.1f}" for x,y in pts)
    return (f'<path d="{d2}" stroke="{K}" stroke-width="{w+13}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{K}" stroke-width="{w+10}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{dark(col,.18)}" stroke-width="{w*.35}" fill="none" stroke-linecap="round" stroke-linejoin="round" transform="translate({w*.28},0)" opacity=".7"/>'
            f'<path d="{dl}" stroke="{light(col,.35)}" stroke-width="{w*.18}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/>')
rig._tube=_tube

HANDCTX={"dir":(0,1),"kind":"open"}
def _hand(x,y,col,r=15,d=None,kind=None):
    """Mão cartoon: palma + 3 dedos + polegar, virada para a direção do antebraço."""
    dx,dy=d or HANDCTX["dir"]; L=math.hypot(dx,dy) or 1; dx,dy=dx/L,dy/L
    kind=kind or HANDCTX["kind"]; s=r/15.0
    ang=math.degrees(math.atan2(dy,dx))-90         # 0 = dedos para baixo
    g=[f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.2f})">']
    sk=f'fill="{col}" stroke="{K}" stroke-width="5" stroke-linejoin="round"'
    if kind=="fist":
        g.append(f'<rect x="-17" y="-8" width="34" height="30" rx="13" {sk}/>')
        g.append(f'<path d="M-9,16 v6 M0,17 v6 M9,16 v6" stroke="{K}" stroke-width="3.5" stroke-linecap="round"/>')
        g.append(f'<ellipse cx="-17" cy="4" rx="7" ry="11" {sk}/>')
    else:
        for i,(fx,ln,a) in enumerate(((-10,22,-10),(0,26,0),(10,22,10))):
            if kind=="point" and i!=1: ln=9
            g.append(f'<g transform="rotate({a})"><rect x="{fx-5.5}" y="2" width="11" height="{ln}" rx="5.5" {sk}/></g>')
        g.append(f'<ellipse cx="0" cy="0" rx="17" ry="15" {sk}/>')
        g.append(f'<g transform="rotate(-55)"><rect x="-5.5" y="4" width="11" height="17" rx="5.5" {sk}/></g>')
        g.append(f'<ellipse cx="-4" cy="-4" rx="6" ry="3.5" fill="#FFFFFF" opacity=".45"/>')
    g.append('</g>')
    return "".join(g)
rig._hand=_hand

# ---------------------------------------------------------------- 5. esqueleto 2D (pernas com joelho) + braços novos
rig.ARMS.update({
 "hips":[(0,0),(48,46),(12,86)], "write":[(0,0),(48,46),(92,80)], "clench":[(0,0),(30,70),(-20,118)],
 "nose":[(0,0),(18,-6),(-62,-118)], "think":[(0,0),(20,60),(-30,-30)], "both_up":[(0,0),(50,-60),(70,-140)],
 "run_f":[(0,0),(-10,50),(-50,30)], "run_b":[(0,0),(35,45),(60,80)], "hold":[(0,0),(25,58),(10,100)],
})
rig.FRONT.update({"clench","nose","think"})
# pernas: (anca, joelho, tornozelo) por perna
rig.LEGS.update({
 "sit_front":[((-32,0),(-56,24),(-52,92)),((32,0),(56,24),(52,92))],
 "crouch":[((-32,0),(-70,30),(-40,70)),((32,0),(70,30),(40,70))],
 "kick":[((-30,0),(-33,40),(-33,80)),((30,0),(80,30),(130,10))],
 "stand_k":[((-30,0),(-31,40),(-33,80)),((30,0),(31,40),(33,80))],
})
def walk_legs(t,stride=34,lift=26):
    """Ciclo de andar de frente/3-4 (t 0..1): uma perna avança, a outra recua, joelho dobra ao levantar."""
    out=[]
    for k,side in enumerate((-1,1)):
        ph=2*math.pi*t+(0 if k==0 else math.pi)
        fx=side*31+stride*math.sin(ph)*0.35; up=max(0,math.cos(ph))*lift
        knee=(side*30+stride*math.sin(ph)*0.2+side*up*0.25,40-up*0.35)
        out.append(((side*30,0),knee,(fx,80-up)))
    key=f"walk{int(t*100)}"; rig.LEGS[key]=out; return key
def walk_arms(t):
    k=math.sin(2*math.pi*t)
    a=[(0,0),(14+10*k,55),(8+38*k,108-8*abs(k))]; b=[(0,0),(14-10*k,55),(8-38*k,108-8*abs(k))]
    ka,kb=f"wa{int(t*100)}",f"wb{int(t*100)}"; rig.ARMS[ka]=a; rig.ARMS[kb]=b; return ka,kb

# ---------------------------------------------------------------- 4. expressões e bocas novas
rig.E.update({
 "fakecalm": dict(open=1.08,lid=0.05,pup=(0,0),ps=0.5,brow=(20,-12),mouth="grit_smile",fx=["vein","sweat"]),
 "pop":      dict(open=1.5,lid=0.0,pup=(0,0),ps=0.42,brow=(-32,-34),mouth="o",fx=["sweat"]),
 "deadpan":  dict(open=0.62,lid=0.42,pup=(0,0),ps=1.0,brow=(0,0),mouth="flat",fx=[]),
 "smug":     dict(open=0.6,lid=0.5,pup=(8,0),ps=1.0,brow=(10,-14),mouth="smirk_big",fx=[],asym=True),
 "crying":   dict(open=0.7,lid=0.35,pup=(0,6),ps=1.1,brow=(-20,12),mouth="cry",fx=["tears_joy","tear"]),
 "sleepy":   dict(open=0.35,lid=0.75,pup=(0,6),ps=1.0,brow=(-4,4),mouth="smile_s",fx=[]),
 "determined":dict(open=0.9,lid=0.3,pup=(0,0),ps=0.9,brow=(18,-4),mouth="grit",fx=[]),
 "disgusted":dict(open=0.6,lid=0.4,pup=(6,4),ps=0.9,brow=(16,8),mouth="grimace",fx=["green"]),
 "love":     dict(open=1.0,lid=0.0,pup=(0,0),ps=1.0,brow=(-14,-10),mouth="smile",fx=["blush_big"],hearts=True),
 "shocked":  dict(open=1.35,lid=0.0,pup=(0,0),ps=0.35,brow=(-30,-30),mouth="scream",fx=["sweat"]),
 "pout":     dict(open=0.9,lid=0.15,pup=(0,-2),ps=1.0,brow=(-10,-14),mouth="pout",fx=["blush"]),
})
_orig_mouth=rig._mouth
def _mouth(mx,my,kind,m=0.0,sc=1.0,inner="#3A1A16"):
    s=sc
    if isinstance(m,(int,float)) and m>0.12: return _orig_mouth(mx,my,kind,m,sc,inner)
    if kind=="flat": return f'<path d="M{mx-28*s},{my+4*s} h{56*s}" stroke="{K}" stroke-width="10" stroke-linecap="round"/>'
    if kind=="grit_smile":
        return (f'<path d="M{mx-42*s},{my-14*s} Q{mx},{my-2*s} {mx+42*s},{my-14*s} L{mx+36*s},{my+16*s} Q{mx},{my+26*s} {mx-36*s},{my+16*s}Z" fill="#fff" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
                f'<path d="M{mx-38*s},{my+4*s} Q{mx},{my+14*s} {mx+38*s},{my+4*s} M{mx-14*s},{my-8*s} v{30*s} M{mx+14*s},{my-8*s} v{30*s}" stroke="{K}" stroke-width="4" fill="none"/>')
    if kind=="smirk_big": return f'<path d="M{mx-36*s},{my+4*s} q{30*s},{14*s} {56*s},{-6*s} q{10*s},{-4*s} {16*s},{-18*s}" stroke="{K}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    if kind=="cry":
        return (f'<path d="M{mx-40*s},{my+20*s} Q{mx},{my-22*s} {mx+40*s},{my+20*s} Q{mx},{my+6*s} {mx-40*s},{my+20*s}Z" fill="{inner}" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>')
    if kind=="grimace":
        return (f'<path d="M{mx-40*s},{my} q{10*s},{-10*s} {20*s},0 q{10*s},{10*s} {20*s},0 q{10*s},{-10*s} {20*s},0 q{10*s},{10*s} {20*s},0" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>'
                f'<path d="M{mx-10*s},{my+8*s} q{10*s},{18*s} {20*s},0" fill="#9FCB4E" stroke="{K}" stroke-width="5"/>')
    if kind=="pout":
        return (f'<ellipse cx="{mx}" cy="{my}" rx="{20*s}" ry="{12*s}" fill="#E0566A" stroke="{K}" stroke-width="7"/>'
                f'<ellipse cx="{mx}" cy="{my+14*s}" rx="{17*s}" ry="{10*s}" fill="#E0566A" stroke="{K}" stroke-width="7"/><ellipse cx="{mx-6*s}" cy="{my-3*s}" rx="{6*s}" ry="{3*s}" fill="#fff" opacity=".6"/>')
    return _orig_mouth(mx,my,kind,m,sc,inner)
rig._mouth=_mouth
_orig_fx=rig._fx
def _fx(hx,hy,rx,ry,e,ex,ey,er):
    o=_orig_fx(hx,hy,rx,ry,e,ex,ey,er)
    if e.get("hearts"):
        for sd in (-1,1):
            x,y=hx+sd*ex,ey
            o+=f'<path d="M{x},{y+12} C{x-26},{y-6} {x-14},{y-26} {x},{y-12} C{x+14},{y-26} {x+26},{y-6} {x},{y+12}Z" fill="#FF4F7A" stroke="{K}" stroke-width="5"/>'
    return o
rig._fx=_fx

# ---------------------------------------------------------------- corpo: sombra do tronco + mãos orientadas
_orig_body=rig.body
def body(c,x,top,arms,legs="stand",hand_kind=None):
    C=rig.CHARS[c]
    # direção do antebraço de cada mão (para virar os dedos)
    dirs=[]
    for side,key in zip((-1,1),arms):
        pts=rig.ARMS[key]; (ax,ay),(bx,by)=pts[-2],pts[-1]
        dirs.append((side*(bx-ax),by-ay))
    kinds={"point":"point","fist_up":"fist","cross":"fist","hips":"fist","hip":"fist","clench":"open","facepalm":"open"}
    out=[]; i=[0]
    def hand_override(hx,hy,col,r=15):
        k=i[0]; i[0]+=1; k=min(k,1)
        return _hand(hx,hy,col,r,dirs[k],hand_kind or kinds.get(arms[k],"open"))
    rig._hand=hand_override
    try: s,hands,jy=_orig_body(c,x,top,arms,legs)
    finally: rig._hand=_hand
    hip=top+125
    d=f'M{x-78},{top+18} Q{x},{top-14} {x+78},{top+18} L{x+88},{hip} Q{x},{hip+18} {x-88},{hip}Z'
    behind=f'<path d="{d}" fill="{K}" stroke="{K}" stroke-width="{OW}" stroke-linejoin="round" transform="translate(3,5)"/>'
    s=s.replace('<path d="'+d+'"',behind+'<path d="'+d+'"',1)
    hl=(f'<path d="M{x-58},{top+22} Q{x-20},{top+6} {x+30},{top+10}" stroke="{light(C["shirt"],.4)}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/>')
    s=s.replace(f'fill="{C["shirt_sh"]}"/>',f'fill="{C["shirt_sh"]}"/>'+hl,1)
    return s,hands,jy
rig.body=body

# ---------------------------------------------------------------- MATCHY: pedidos do João (tronco de madeira escura, calções laranja, pernas de palito, chama nova)
rig.CHARS["matchy"].update(shirt="#B9783F",shirt_sh="#9A6232",pants=WOOD,shorts="#FF8A1F",grain="#8E5A2B")
_body2=rig.body
def body_matchy(c,x,top,arms,legs="stand",hand_kind=None):
    s,hands,jy=_body2(c,x,top,arms,legs,hand_kind)
    C=rig.CHARS[c]
    if not C.get("shorts"): return s,hands,jy
    hip=top+125; sc=C["shorts"]; dk=dark(sc,.2)
    lg=rig.LEGS[legs]
    tubes="".join(_tube([(x+a[0],hip-5+a[1]),(x+a[0]+(b[0]-a[0])*0.45,hip-5+a[1]+(b[1]-a[1])*0.45)],sc,40) for a,b,*_ in [(l[0],l[1]) for l in lg])
    band=(f'<path d="M{x-90},{hip-12} L{x+90},{hip-12} L{x+90},{hip+14} Q{x},{hip+24} {x-90},{hip+14}Z" fill="{sc}" stroke="{K}" stroke-width="{OW}" stroke-linejoin="round"/>'
          f'<path d="M{x-90},{hip-12} L{x+90},{hip-12} L{x+90},{hip-2} L{x-90},{hip-2}Z" fill="{dk}" stroke="{K}" stroke-width="5"/>'
          f'<path d="M{x},{hip-4} v24" stroke="{dk}" stroke-width="5"/>')
    grain=''.join(f'<path d="M{x+gx},{top+gy0} q6,{(gy1-gy0)/2} 0,{gy1-gy0}" stroke="{C["grain"]}" stroke-width="4" fill="none" opacity=".8" stroke-linecap="round"/>' for gx,gy0,gy1 in ((-30,40,95),(12,30,80),(42,55,105)))
    hl=f'fill="{C["shirt_sh"]}"/>'
    i=s.find(hl)
    if i>=0: s=s[:i+len(hl)]+grain+tubes+band+s[i+len(hl):]
    else: s=s+tubes+band
    return s,hands,jy
rig.body=body_matchy

def _flame(hx,hy,e):
    big={"angry":1.6,"laugh":1.15,"happy":1.05,"surprised":1.3,"scared":0.6,"sad":0.55,"sick":0.5,"suspicious":0.9,"embarrassed":0,"fakecalm":1.25,"pop":1.3}.get(e,1.0)
    bx,by=hx,hy-112; big*=0.72
    if big==0:
        return (f'<path d="M{hx-6},{hy-122} q-20,-30 6,-52 q22,-24 0,-56" stroke="#9A9A9A" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/>')
    def shape(k,dy=0):
        # chama cartoon com 3 línguas (centro mais alto, inclinada para a direita)
        P=[(0,0),(46,-8),(62,-46),(52,-84),(70,-122),(38,-104),(30,-140),(12,-178),(-8,-134),(-26,-122),(-40,-150),(-44,-108),(-62,-74),(-58,-34),(-44,-8)]
        pts=[(bx+px*k*big,by+dy+py*k*big) for px,py in P]
        d=f"M{pts[0][0]:.1f},{pts[0][1]:.1f} "
        for i in range(1,len(pts)):
            x0,y0=pts[i-1]; x1,y1=pts[i]; d+=f"Q{(x0+x1)/2+((y1-y0)*0.18):.1f},{(y0+y1)/2-((x1-x0)*0.18):.1f} {x1:.1f},{y1:.1f} "
        return d+"Z"
    return (f'<path d="{shape(1.0)}" fill="#F2461C" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="{shape(0.68,-6)}" fill="#FF9A1F"/>'
            f'<path d="{shape(0.38,-10)}" fill="#FFE27A"/>'
            f'<circle cx="{bx+70*big}" cy="{by-120*big}" r="6" fill="#FFC23A" stroke="{K}" stroke-width="3"/><circle cx="{bx-62*big}" cy="{by-150*big}" r="4.5" fill="#FFC23A" stroke="{K}" stroke-width="3"/>')
rig._flame=_flame
