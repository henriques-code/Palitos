# Palitoons — rig v2: vistas de lado e de costas, deitado, sentado, andar, correr, cair
# e mais movimentos de braços e pernas. Usa o rig.py (expressões, caras, CHARS).
# Uso: pose2(nome, pose, expr=None, cx, top, m=0, uid=None, phase=0.0, flip=False) -> SVG
import math
import rig
from rig import CHARS, E, K, OW, face, _tube, _hand, ARMS, FRONT, LEGS, props
from premium import head, stick_neck, WOOD

# ---- novas expressões ----------------------------------------------------------
E["sleep"]=dict(open=0.0,lid=0,pup=(0,0),ps=1,brow=(4,4),mouth="o",fx=["zzz"],closed="sleep")
E["determined"]=dict(open=0.9,lid=0.25,pup=(4,0),ps=1,brow=(14,-4),mouth="grit",fx=[])
rig.EXPR_PT.update(sleep="a dormir",determined="determinado")
_old_eye=rig._eye
def _eye2(x,y,r,e,lidcol,cid,side):
    if e.get("closed")=="sleep":
        return f'<path d="M{x-r*.8},{y} q{r*.8},{r*.45} {r*1.6},0" stroke="{K}" stroke-width="{OW*.8}" fill="none" stroke-linecap="round"/>'
    return _old_eye(x,y,r,e,lidcol,cid,side)
rig._eye=_eye2
_old_fx=rig._fx
def _fx2(hx,hy,rx,ry,e,ex,ey,er):
    o=_old_fx(hx,hy,rx,ry,e,ex,ey,er)
    if "zzz" in e["fx"]:
        o+=(f'<g font-family="Archivo Black" fill="#5A7BD6" stroke="{K}" stroke-width="3">'
            f'<text x="{hx+rx*.7}" y="{hy-ry*.7}" font-size="44">Z</text><text x="{hx+rx*.95}" y="{hy-ry*1.05}" font-size="34">z</text>'
            f'<text x="{hx+rx*1.15}" y="{hy-ry*1.3}" font-size="26">z</text></g>')
    return o
rig._fx=_fx2

# ---- mais braços e pernas (vista de frente) ---------------------------------------
ARMS.update({
 "surrender":[(0,0),(55,-5),(50,-85)],          # mãos no ar (rendição)
 "head":[(0,0),(70,-60),(45,-225)],             # mãos na cabeça (pânico)
 "thumb":[(0,0),(40,50),(85,15)],               # polegar para cima
 "open":[(0,0),(65,-12),(130,-34)],             # braços abertos
 "phone":[(0,0),(78,-40),(72,-178)],            # telemóvel ao ouvido
 "clap":[(0,0),(22,48),(-52,28)],               # bater palmas
 "stretch":[(0,0),(38,-62),(62,-138)],          # espreguiçar
 "flail_a":[(0,0),(55,-45),(118,-82)],          # a esbracejar
 "flail_b":[(0,0),(62,18),(128,-12)],
 "behind":[(0,0),(10,50),(-22,95)],             # mãos atrás das costas
 "fist":[(0,0),(30,40),(-5,-30)],               # punho cerrado à frente (determinado)
})
FRONT.update({"clap","fist"})
LEGS.update({
 "kick":[((-30,0),(-33,80)),((30,0),(80,-12),(142,-40))],
 "crouch":[((-30,0),(-82,22),(-46,52)),((30,0),(82,22),(46,52))],
 "star":[((-30,0),(-95,68)),((30,0),(95,68))],
 "wide":[((-30,0),(-58,80)),((30,0),(58,80))],
 "tiptoe":[((-26,0),(-28,92)),((26,0),(28,92))],
 "cross_legs":[((-30,0),(10,40),(28,80)),((30,0),(-10,40),(-28,80))],
})
LEG_DY={"crouch":28,"star":-70,"tiptoe":-12,"kick":0}

def _hand_style(x,y,col,style):
    if style=="thumb":
        return (f'<rect x="{x-17}" y="{y-14}" width="34" height="28" rx="12" fill="{col}" stroke="{K}" stroke-width="6"/>'
                f'<rect x="{x-6}" y="{y-42}" width="13" height="32" rx="6" fill="{col}" stroke="{K}" stroke-width="6"/>')
    if style=="phone":
        return f'<rect x="{x-14}" y="{y-48}" width="28" height="60" rx="7" fill="#222" stroke="{K}" stroke-width="6"/>'+_hand(x,y,col)
    return _hand(x,y,col)

# ---- corpo de frente / de costas com a nova lista de braços e pernas ---------------------
def body_fb(c,x,top,arms,legs="stand",view="front"):
    C=CHARS[c]; o=[]; sh_y=top; hip=top+125
    if C.get("clouds") and view=="front":
        o.append("".join(f'<g opacity=".85"><circle cx="{x+dx}" cy="{top-322+dy}" r="{r}" fill="#B9D77A" stroke="#6E8C2E" stroke-width="5"/><circle cx="{x+dx+r*.8}" cy="{top-322+dy+8}" r="{r*.8}" fill="#B9D77A" stroke="#6E8C2E" stroke-width="5"/></g>' for dx,dy,r in ((-150,470,38),(120,500,32),(-170,390,24))))
    if c=="lexi": o.append(f'<path d="M{x},{top-322+160+178} v120" stroke="#555" stroke-width="10"/>')
    for leg in LEGS[legs]:
        pts=[(x+a,hip-5+b) for a,b in leg]; o.append(_tube(pts,C["pants"],22))
        fx,fy=pts[-1]; d=(10 if fx>x else -10)
        o.append(f'<ellipse cx="{fx+d}" cy="{fy+8}" rx="28" ry="14" fill="#2A2A2A" stroke="{K}" stroke-width="6"/>')
    armsvg={}
    for side,key in zip((-1,1),arms):
        sx,sy=x+side*70,sh_y+22; pts=[(sx+side*px,sy+py) for px,py in ARMS[key]]
        armsvg[side]=(_tube(pts,C["shirt"],26),pts[-1],key)
    behind_torso=lambda k: (k not in FRONT) if view=="front" else (k in FRONT)
    for side in (-1,1):
        if behind_torso(armsvg[side][2]): o.append(armsvg[side][0])
    o.append(f'<path d="M{x-78},{sh_y+18} Q{x},{sh_y-14} {x+78},{sh_y+18} L{x+88},{hip} Q{x},{hip+18} {x-88},{hip}Z" fill="{C["shirt"]}" stroke="{K}" stroke-width="{OW}" stroke-linejoin="round"/>')
    o.append(f'<path d="M{x-74},{sh_y+26} L{x-84},{hip-4} Q{x-60},{hip+6} {x-40},{hip+8} Q{x-60},{sh_y+80} {x-44},{sh_y+8}Z" fill="{C["shirt_sh"]}"/>')
    if C.get("stripes"): o.append("".join(f'<path d="M{x-86},{top+8+i*26} H{x+86}" stroke="{C["stripes"]}" stroke-width="9" opacity=".85"/>' for i in range(4)))
    if view=="front":
        if C.get("buttons"): o.append("".join(f'<circle cx="{x}" cy="{top+23+i*32}" r="7" fill="#E8D3A8" stroke="{K}" stroke-width="3"/>' for i in range(3)))
        if C.get("robot"): o.append(f'<path d="M{x-40},{top+28} h30 v30 h40 M{x+10},{top+78} h30" stroke="#34C6FF" stroke-width="6" fill="none"/><circle cx="{x+45}" cy="{top+78}" r="7" fill="#34C6FF"/>')
        if C.get("hood"): o.append(f'<path d="M{x-60},{top-22} q60,50 120,0" stroke="{K}" stroke-width="7" fill="#3A2368"/>')
        if C.get("collar"): o.append(f'<path d="M{x-78},{top-4} l40,40 l38,-48" stroke="#fff" stroke-width="7" fill="none"/>')
    else:
        if C.get("robot"): o.append(f'<rect x="{x-40}" y="{top+30}" width="80" height="60" rx="10" fill="#C3CAD6" stroke="{K}" stroke-width="5"/>'+"".join(f'<circle cx="{x+dx}" cy="{top+dy}" r="5" fill="{K}"/>' for dx,dy in((-30,40),(30,40),(-30,80),(30,80))))
        if C.get("hood"): o.append(f'<path d="M{x-62},{top-6} q62,-40 124,0 q-10,60 -62,62 q-52,-2 -62,-62Z" fill="#3A2368" stroke="{K}" stroke-width="7"/>')
    for side in (-1,1):
        if not behind_torso(armsvg[side][2]): o.append(armsvg[side][0])
    hands=[armsvg[-1][1],armsvg[1][1]]
    if view=="front" or True:
        for (hx,hy),side in zip(hands,(-1,1)):
            k=armsvg[side][2]
            if view=="back" and k in FRONT: continue
            st="thumb" if k=="thumb" else ("phone" if k=="phone" else "")
            o.append(_hand_style(hx,hy,C["skin"],st))
    nl=C["neck"]
    o.append(stick_neck(x,sh_y-nl,34,nl+12) if not C.get("neck_col") else f'<rect x="{x-17}" y="{sh_y-nl}" width="34" height="{nl+12}" rx="8" fill="{C["neck_col"]}" stroke="{K}" stroke-width="9"/>')
    return "".join(o),hands

# ---- cabeça de costas ----------------------------------------------------------------
def back_head(c,hx,hy,expr="neutral",uid="b"):
    C=CHARS[c]; o=[]
    if c=="matchy": o.append(rig._flame(hx,hy,expr))
    if c=="lexi": o.append(rig._f_influ(hx,hy,expr,False))
    if c=="stickbot": o.append(rig._robot_face(hx,hy,expr,0))
    o.append(head(hx,hy,C["rx"],C["ry"],C["base"],C["shade"],f"hb{uid}"))
    if c=="matchy": o.append(f'<ellipse cx="{hx}" cy="{hy-110}" rx="44" ry="14" fill="#3A1A16" opacity=".55"/>')
    if c=="olive": o.append(f'<ellipse cx="{hx}" cy="{hy-122}" rx="52" ry="20" fill="#D9342B" stroke="{K}" stroke-width="7"/>')
    if c=="grandpa":
        o.append(f'<path d="M{hx-147},{hy-10} q-14,-40 18,-60 q-6,30 10,40z M{hx+147},{hy-10} q14,-40 -18,-60 q6,30 -10,40z" fill="#F5F5F5" stroke="{K}" stroke-width="6"/>')
        o.append(f'<path d="M{hx-60},{hy+20} q20,14 40,0 M{hx+20},{hy+28} q20,14 40,0" stroke="#D9B486" stroke-width="6" fill="none" stroke-linecap="round"/>')
        o.append(f'<path d="M{hx-152},{hy-40} Q{hx-150},{hy-162} {hx},{hy-166} Q{hx+150},{hy-162} {hx+152},{hy-40} Q{hx},{hy-70} {hx-152},{hy-40}Z" fill="#6E6A5E" stroke="{K}" stroke-width="9"/>')
    if c=="lagzilla":
        o.append(f'<path d="M{hx-140},{hy-20} Q{hx-150},{hy-150} {hx},{hy-152} Q{hx+150},{hy-150} {hx+140},{hy-20} Q{hx},{hy+10} {hx-140},{hy-20}Z" fill="#2A1B12" stroke="{K}" stroke-width="7"/>')
        o.append(f'<path d="M{hx-150},{hy} Q{hx-150},{hy-175} {hx},{hy-175} Q{hx+150},{hy-175} {hx+150},{hy}" stroke="{K}" stroke-width="22" fill="none"/>')
        o.append(f'<rect x="{hx-182}" y="{hy-45}" width="52" height="90" rx="20" fill="#39FF7A" stroke="{K}" stroke-width="8"/><rect x="{hx+130}" y="{hy-45}" width="52" height="90" rx="20" fill="#39FF7A" stroke="{K}" stroke-width="8"/>')
    if c=="lexi":
        o.append(f'<path d="M{hx-150},{hy+40} Q{hx-160},{hy-160} {hx},{hy-162} Q{hx+160},{hy-160} {hx+150},{hy+40} Q{hx+80},{hy+70} {hx},{hy+60} Q{hx-80},{hy+70} {hx-150},{hy+40}Z" fill="#F4C84A" stroke="{K}" stroke-width="9"/>')
        o.append(f'<path d="M{hx-60},{hy-130} q30,60 0,150 M{hx+40},{hy-135} q-20,70 10,150" stroke="#D9A92E" stroke-width="7" fill="none"/>')
    if c=="stickbot":
        o.append(f'<rect x="{hx-70}" y="{hy-40}" width="140" height="80" rx="16" fill="#AEB8C6" stroke="{K}" stroke-width="7"/>'+"".join(f'<circle cx="{hx+dx}" cy="{hy+dy}" r="6" fill="{K}"/>' for dx,dy in((-55,-25),(55,-25),(-55,25),(55,25))))
        o.append(f'<path d="M{hx-40},{hy-10} h80 M{hx-40},{hy+10} h80" stroke="{K}" stroke-width="5"/>')
    if c in("grandpa","gus","olive","matchy"):  # orelhas/tufo discretos
        pass
    return "".join(o)

# ---- vista de lado (perfil): membros por ângulos --------------------------------------
def _limb(x0,y0,a1,bend,L1,L2):
    """a1: ângulo do segmento 1 (graus, 0 = para baixo, + = para a frente); bend: dobra no joelho/cotovelo."""
    r=math.radians
    x1=x0+L1*math.sin(r(a1)); y1=y0+L1*math.cos(r(a1))
    a2=a1+bend; x2=x1+L2*math.sin(r(a2)); y2=y1+L2*math.cos(r(a2))
    return [(x0,y0),(x1,y1),(x2,y2)]
def side_head(c,expr,hx,hy,m,uid,blink):
    C=CHARS[c]; rx=C["rx"]
    # cabeça redonda vista de lado: cara de frente "rodada" para a direção do movimento (3/4)
    f=face(c,expr,hx,hy,m,uid,back=True,blink=blink)
    return f'<g transform="translate({hx+rx*0.16},0) scale(0.8,1) translate({-hx},0)">{f}</g>'

SIDE={ # pernas (trás, frente) e braços (trás, frente): (ângulo, dobra) ; lean = inclinação do tronco
 "side":dict(legs=((-4,0),(4,0)),arms=((-6,-8),(8,-10)),lean=0),
 "sit": dict(legs=((88,-88),(92,-92)),arms=((30,-40),(40,-50)),lean=0,sit=True),
 "point_side":dict(legs=((-4,0),(4,0)),arms=((-6,-8),(88,0)),lean=0),
 "wave_side":dict(legs=((-4,0),(4,0)),arms=((-6,-8),(150,30)),lean=0),
}
def walk_params(ph,run=False):
    s=math.sin(ph*2*math.pi); A=46 if run else 24
    legs=((-A*s, -(10+ (50 if run else 25)*max(0,s))), (A*s, -(10+(50 if run else 25)*max(0,-s))))
    arms=((A*1.1*s, -(70 if run else 20)), (-A*1.1*s, -(70 if run else 20)))
    return dict(legs=legs,arms=arms,lean=(12 if run else 3),bob=abs(math.cos(ph*2*math.pi))*(14 if run else 6))
def body_side(c,x,top,spec):
    C=CHARS[c]; o=[]; sh_y=top; hip_y=top+125; lean=spec.get("lean",0)
    hipx=x; shx=x+math.tan(math.radians(lean))*125
    darker=C["shirt_sh"]; pants_d="#2A2A2A"
    def leg(a,b,col):
        pts=_limb(hipx,hip_y-5,a,b,44,44); o.append(_tube(pts,col,22))
        fx,fy=pts[-1]; o.append(f'<ellipse cx="{fx+14}" cy="{fy+6}" rx="30" ry="13" fill="#2A2A2A" stroke="{K}" stroke-width="6" transform="rotate({max(-40,min(40,-(a+b)*0.3))} {fx} {fy})"/>')
    def arm(a,b,col):
        pts=_limb(shx,sh_y+24,a,b,56,54); o.append(_tube(pts,col,26)); return pts[-1]
    (la,lb),(fa,fb)=spec["legs"]; (aa,ab),(ba,bb)=spec["arms"]
    if C.get("clouds"): o.append(f'<g opacity=".85"><circle cx="{x-120}" cy="{top+160}" r="32" fill="#B9D77A" stroke="#6E8C2E" stroke-width="5"/><circle cx="{x-150}" cy="{top+120}" r="20" fill="#B9D77A" stroke="#6E8C2E" stroke-width="5"/></g>')
    h_back=arm(aa,ab,darker)
    leg(la,lb,C["pants"]);
    o.append(f'<path d="M{shx-52},{sh_y+16} Q{shx},{sh_y-10} {shx+52},{sh_y+16} L{hipx+56},{hip_y} Q{hipx},{hip_y+16} {hipx-56},{hip_y}Z" fill="{C["shirt"]}" stroke="{K}" stroke-width="{OW}" stroke-linejoin="round"/>')
    o.append(f'<path d="M{shx-48},{sh_y+24} L{hipx-52},{hip_y-4} Q{hipx-36},{hip_y+6} {hipx-22},{hip_y+8} Q{hipx-40},{sh_y+80} {shx-28},{sh_y+8}Z" fill="{C["shirt_sh"]}"/>')
    if C.get("stripes"): o.append("".join(f'<path d="M{shx-54},{top+8+i*26} H{shx+54}" stroke="{C["stripes"]}" stroke-width="9" opacity=".85"/>' for i in range(4)))
    leg(fa,fb,C["pants"])
    h_front=arm(ba,bb,C["shirt"])
    o.append(_hand(*h_back,C["skin"])); o.append(_hand(*h_front,C["skin"]))
    nl=C["neck"]
    o.append(stick_neck(shx,sh_y-nl,34,nl+12) if not C.get("neck_col") else f'<rect x="{shx-17}" y="{sh_y-nl}" width="34" height="{nl+12}" rx="8" fill="{C["neck_col"]}" stroke="{K}" stroke-width="9"/>')
    return "".join(o),shx

# ---- lista de poses v2 ---------------------------------------------------------------
# tipo: front/back/side ; braços (esq, dir) ; pernas ; expressão sugerida ; extra
POSES2={
 "lado":       dict(view="side",spec="side",expr="neutral"),
 "costas":     dict(view="back",arms=("down","down"),legs="stand"),
 "deitado":    dict(view="front",arms=("down","down"),legs="stand",expr="sleep",rot=-90),
 "sentado":    dict(view="side",spec="sit",expr="happy"),
 "a andar":    dict(view="side",walk=0.15,expr="happy"),
 "a correr":   dict(view="side",run=0.2,expr="scared"),
 "mãos ao ar": dict(view="front",arms=("surrender","surrender"),legs="stand",expr="scared"),
 "mãos na cabeça":dict(view="front",arms=("head","head"),legs="wide",expr="scared"),
 "polegar":    dict(view="front",arms=("down","thumb"),legs="stand",expr="happy"),
 "braços abertos":dict(view="front",arms=("open","open"),legs="wide",expr="laugh"),
 "pontapé":    dict(view="front",arms=("flail_b","flail_a"),legs="kick",expr="angry"),
 "agachado":   dict(view="front",arms=("front","front"),legs="crouch",expr="scared"),
 "ao telefone":dict(view="front",arms=("down","phone"),legs="cross_legs",expr="suspicious"),
 "salto em estrela":dict(view="front",arms=("stretch","stretch"),legs="star",expr="laugh"),
 "a cair":     dict(view="front",arms=("flail_a","flail_b"),legs="kick",expr="scared",rot=28),
 "a espreguiçar":dict(view="front",arms=("stretch","stretch"),legs="tiptoe",expr="sleep"),
}
def pose2(c,pose,expr=None,cx=0,top=0,m=0.0,uid=None,phase=None,flip=False,blink=False):
    C=CHARS[c]; P=POSES2[pose]; ex=expr or P.get("expr","neutral")
    if c=="gus" and ex=="neutral": ex="sick"
    uid=uid or f"{c}{pose}".replace(" ","").replace("ã","a").replace("ç","c")
    hx,hy=cx,top+C["hyo"]
    if P["view"]=="side":
        if "walk" in P or "run" in P:
            ph=phase if phase is not None else P.get("walk",P.get("run")); spec=walk_params(ph,"run" in P)
        else: spec=SIDE[P["spec"]]
        dy=0
        if spec is SIDE.get("sit"): dy=40
        b,shx=body_side(c,cx,top+322,spec)
        bob=-spec.get("bob",0)
        out=b+side_head(c,ex,shx+ (8 if spec.get("lean") else 0),hy,m,uid,blink)
        extra=""
        if P.get("spec")=="sit":  # banco
            extra=f'<rect x="{cx-70}" y="{top+322+125+8}" width="140" height="22" rx="8" fill="#9C6B43" stroke="{K}" stroke-width="7"/><path d="M{cx-55},{top+322+150} v{58} M{cx+55},{top+322+150} v{58}" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
        if "run" in P: extra=f'<path d="M{cx-150},{top+380} h-70 M{cx-160},{top+430} h-90 M{cx-140},{top+480} h-60" stroke="#00000055" stroke-width="10" stroke-linecap="round"/>'
        g=f'<g transform="translate(0,{dy+bob})">{extra if P.get("spec")=="sit" else ""}{out}</g>'+("" if P.get("spec")=="sit" else extra)
        if flip: g=f'<g transform="translate({2*cx},0) scale(-1,1)">{g}</g>'
        return g
    arms=P["arms"]; legs=P.get("legs","stand"); jy=LEG_DY.get(legs,0)
    if P["view"]=="back":
        b,hands=body_fb(c,cx,top+322,arms,legs,"back")
        out=b+back_head(c,hx,hy,ex,uid)
    else:
        b,hands=body_fb(c,cx,top+322,arms,legs,"front")
        behind=C["acc"](hx,hy,ex,False) if C["acc"] else ""
        fex=ex
        if P.get("rot")==-90 and ex=="sleep":   # Zzz desenhado direito, fora da rotação
            E["sleep_nz"]=dict(E["sleep"],fx=[]); fex="sleep_nz"
        over=""
        for (hx2,hy2),k in zip(hands,arms):
            if k=="phone": over+=_hand_style(hx2,hy2,C["skin"],"phone")
        out=behind+b+props(c,hands,arms,top+322,cx)+face(c,fex,hx,hy,m,uid,back=False,blink=blink)+over
    g=f'<g transform="translate(0,{jy})">{out}</g>'
    if P.get("rot"):
        pivot_y=top+430
        if P["rot"]==-90:   # deitado no chão: corpo na horizontal, cabeça à esquerda
            g=f'<g transform="translate({cx+130},{top+437}) rotate(-90) translate({-cx},{-pivot_y})">{g}</g>'
            if ex=="sleep": g+=f'<g font-family="Archivo Black" fill="#5A7BD6" stroke="{K}" stroke-width="3"><text x="{cx-150}" y="{top+250}" font-size="48">Z</text><text x="{cx-110}" y="{top+200}" font-size="36">z</text><text x="{cx-80}" y="{top+160}" font-size="26">z</text></g>'
        else:
            g=f'<g transform="rotate({P["rot"]} {cx} {pivot_y})">{g}</g>'
    return g

POSES2_LIST=list(POSES2.keys())
