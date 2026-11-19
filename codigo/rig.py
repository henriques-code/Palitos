# Palitoons — rig das personagens: expressões + poses + boca para falar.
# Uso: character(nome, expr, pose, cx, top, mouth=0.0, s=1.0)  -> SVG (string)
#      nome  in CHARS ; expr in EXPRS ; pose in POSES ; mouth 0..1 (abertura ao falar)
import math
from premium import head, stick_neck, K, OW, WOOD, WOODSH

EXPRS=["neutral","happy","laugh","angry","sad","surprised","scared","embarrassed","suspicious","sick"]
EXPR_PT={"neutral":"neutro","happy":"feliz","laugh":"a rir","angry":"zangado","sad":"triste","surprised":"surpreendido",
         "scared":"assustado","embarrassed":"envergonhado","suspicious":"desconfiado","sick":"enjoado"}
POSES=["idle","talk","wave","point","shrug","facepalm","celebrate","crossed"]
POSE_PT={"idle":"parado","talk":"a falar","wave":"a acenar","point":"a apontar","shrug":"encolher ombros",
         "facepalm":"mão na cara","celebrate":"festejar","crossed":"braços cruzados"}
# pose -> (braço esq, braço dir, pernas, expressão sugerida)
POSE_DEF={"idle":(None,None,"stand",None),"talk":("down","talk","stand","happy"),"wave":("down","wave","stand","happy"),
          "point":("down","point","stand","surprised"),"shrug":("shrug","shrug","stand","embarrassed"),
          "facepalm":("down","facepalm","stand","embarrassed"),"celebrate":("fist_up","fist_up","jump","laugh"),
          "crossed":("cross","cross","stand","angry")}

# --- parâmetros de expressão --------------------------------------------------
# open: abertura do olho ; lid: pálpebra de cima (0..1) ; pup: (dx,dy) ; ps: escala da pupila
# brow: (dy interior, dy exterior) negativo = sobe ; mouth: forma ; fx: extras
E={
 "neutral":   dict(open=1.0, lid=0.0, pup=(0,0),  ps=1.0, brow=(0,0),     mouth="smile_s", fx=[]),
 "happy":     dict(open=0.95,lid=0.0, pup=(0,0),  ps=1.05,brow=(-8,-6),   mouth="smile",   fx=["blush"]),
 "laugh":     dict(open=0.0, lid=0.0, pup=(0,0),  ps=1.0, brow=(-12,-8),  mouth="laugh",   fx=["tears_joy"], closed="happy"),
 "angry":     dict(open=0.85,lid=0.35,pup=(0,2),  ps=0.9, brow=(20,-10),  mouth="grit",    fx=["vein"]),
 "sad":       dict(open=0.8, lid=0.3, pup=(0,6),  ps=1.0, brow=(-16,8),   mouth="frown",   fx=["tear"]),
 "surprised": dict(open=1.18,lid=0.0, pup=(0,0),  ps=0.7, brow=(-24,-22), mouth="o",       fx=[]),
 "scared":    dict(open=1.12,lid=0.0, pup=(0,-2), ps=0.6, brow=(-22,2),   mouth="scream",  fx=["sweat","shake"]),
 "embarrassed":dict(open=0.75,lid=0.3,pup=(9,5),  ps=1.0, brow=(-12,6),   mouth="wavy",    fx=["blush_big","sweat"]),
 "suspicious":dict(open=0.55,lid=0.55,pup=(10,0), ps=1.0, brow=(14,-4),   mouth="smirk",   fx=[], asym=True),
 "sick":      dict(open=0.55,lid=0.6, pup=(0,8),  ps=1.0, brow=(-14,6),   mouth="wavy",    fx=["green","sweat"]),
}

def _eye(x,y,r,e,lidcol,cid,side):
    o=[]
    if e.get("closed")=="happy" or e["open"]<0.12:
        return f'<path d="M{x-r*.85},{y+r*.15} Q{x},{y-r*.75} {x+r*.85},{y+r*.15}" stroke="{K}" stroke-width="{OW*.8}" fill="none" stroke-linecap="round"/>'
    ry=r*.85*e["open"]; lid=e["lid"]
    if e.get("asym") and side>0: lid=max(0,lid-0.35)
    px,py=e["pup"]; ps=e["ps"]
    o.append(f'<clipPath id="{cid}"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry}"/></clipPath>')
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry}" fill="#fff"/>')
    o.append(f'<g clip-path="url(#{cid})"><ellipse cx="{x+px}" cy="{y+py}" rx="{r*.3*ps}" ry="{r*.42*ps}" fill="{K}"/><circle cx="{x+px+r*.1}" cy="{y+py-r*.18}" r="{r*.1*ps}" fill="#fff"/>')
    if lid>0: o.append(f'<rect x="{x-r}" y="{y-ry-2}" width="{2*r}" height="{2*ry*lid*.55+2}" fill="{lidcol}"/><path d="M{x-r},{y-ry+2*ry*lid*.55} h{2*r}" stroke="{K}" stroke-width="6"/>')
    o.append('</g>')
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry}" fill="none" stroke="{K}" stroke-width="{OW*.7}"/>')
    return "".join(o)

def _brows(hx,ey,ex,r,e,col=K,w=11):
    o=[]; di,do=e["brow"]
    for side in (-1,1):
        dii,doo=di,do
        if e.get("asym") and side>0: dii,doo=-14,-10
        xo=hx+side*(ex+r*1.05); xi=hx+side*(ex-r*0.75); yb=ey-r*1.25
        o.append(f'<path d="M{xo},{yb+doo} Q{(xo+xi)/2},{yb-12+(doo+dii)/2} {xi},{yb+dii}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')
    return "".join(o)

def _mouth(mx,my,kind,m=0.0,sc=1.0,inner="#3A1A16"):
    s=sc; o=[]
    if m>0.12:  # a falar: boca aberta proporcional
        rx=(24+m*10)*s; ry=(6+m*24)*s
        o.append(f'<ellipse cx="{mx}" cy="{my+ry*.3}" rx="{rx}" ry="{ry}" fill="{inner}" stroke="{K}" stroke-width="8"/>')
        if ry>14*s: o.append(f'<ellipse cx="{mx}" cy="{my+ry*.85}" rx="{rx*.55}" ry="{ry*.3}" fill="#E0566A"/>')
        return "".join(o)
    if kind=="smile_s": o.append(f'<path d="M{mx-30*s},{my} q{30*s},{14*s} {60*s},0" stroke="{K}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    elif kind=="smile": o.append(f'<path d="M{mx-42*s},{my-6*s} q{42*s},{34*s} {84*s},0" stroke="{K}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    elif kind=="laugh": o.append(f'<path d="M{mx-46*s},{my-10*s} Q{mx},{my-14*s} {mx+46*s},{my-10*s} Q{mx+40*s},{my+50*s} {mx},{my+52*s} Q{mx-40*s},{my+50*s} {mx-46*s},{my-10*s}Z" fill="{inner}" stroke="{K}" stroke-width="8" stroke-linejoin="round"/><path d="M{mx-38*s},{my-8*s} h{76*s} v{10*s} h{-76*s}Z" fill="#fff"/><ellipse cx="{mx}" cy="{my+38*s}" rx="{20*s}" ry="{9*s}" fill="#E0566A"/>')
    elif kind=="grit": o.append(f'<rect x="{mx-38*s}" y="{my-10*s}" width="{76*s}" height="{26*s}" rx="{8*s}" fill="#fff" stroke="{K}" stroke-width="8"/><path d="M{mx-38*s},{my+3*s} h{76*s} M{mx-13*s},{my-10*s} v{26*s} M{mx+13*s},{my-10*s} v{26*s}" stroke="{K}" stroke-width="4"/>')
    elif kind=="frown": o.append(f'<path d="M{mx-34*s},{my+12*s} q{34*s},{-24*s} {68*s},0" stroke="{K}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    elif kind=="o": o.append(f'<ellipse cx="{mx}" cy="{my+8*s}" rx="{17*s}" ry="{24*s}" fill="{inner}" stroke="{K}" stroke-width="8"/>')
    elif kind=="scream": o.append(f'<path d="M{mx-30*s},{my-8*s} Q{mx},{my-18*s} {mx+30*s},{my-8*s} Q{mx+36*s},{my+50*s} {mx},{my+56*s} Q{mx-36*s},{my+50*s} {mx-30*s},{my-8*s}Z" fill="{inner}" stroke="{K}" stroke-width="8"/><path d="M{mx-24*s},{my-6*s} h{48*s}" stroke="#fff" stroke-width="{8*s}"/>')
    elif kind=="wavy": o.append(f'<path d="M{mx-44*s},{my} q{11*s},{-12*s} {22*s},0 q{11*s},{12*s} {22*s},0 q{11*s},{-12*s} {22*s},0 q{11*s},{12*s} {22*s},0" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    elif kind=="smirk": o.append(f'<path d="M{mx-30*s},{my+6*s} q{38*s},{6*s} {60*s},{-16*s}" stroke="{K}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return "".join(o)

def _fx(hx,hy,rx,ry,e,ex,ey,er):
    o=[]; fx=e["fx"]
    if "green" in fx:  # bochechas verdes inchadas (funciona em qualquer cor de cabeça)
        for sd in (-1,1): o.append(f'<ellipse cx="{hx+sd*rx*.62}" cy="{hy+ry*.38}" rx="{rx*.2}" ry="{ry*.16}" fill="#9FCB4E" stroke="{K}" stroke-width="5"/>')
    if "blush" in fx or "blush_big" in fx:
        a=".85" if "blush_big" in fx else ".55"; rr=1.4 if "blush_big" in fx else 1
        for sd in (-1,1): o.append(f'<ellipse cx="{hx+sd*(ex+er*.4)}" cy="{ey+er*1.25}" rx="{26*rr}" ry="{13*rr}" fill="#FF6F7D" opacity="{a}"/>')
    if "sweat" in fx: o.append(f'<path d="M{hx+rx*.9},{hy-ry*.55} q16,-28 4,-56 q22,28 8,58Z" fill="#9FD8FF" stroke="{K}" stroke-width="5"/>')
    if "tear" in fx: o.append(f'<path d="M{hx-ex},{ey+er*.8} q-8,22 0,34 q8,-12 0,-34Z" fill="#7CC8FF" stroke="{K}" stroke-width="4"/>')
    if "tears_joy" in fx:
        for sd in (-1,1): o.append(f'<path d="M{hx+sd*(ex+er*.9)},{ey} q{sd*22},6 {sd*30},26" stroke="#7CC8FF" stroke-width="9" fill="none" stroke-linecap="round"/>')
    if "vein" in fx:
        vx,vy=hx+rx*.55,hy-ry*.6
        o.append(f'<path d="M{vx-14},{vy-4} q8,6 0,14 M{vx+14},{vy-4} q-8,6 0,14 M{vx-4},{vy-16} q6,8 14,0 M{vx-4},{vy+18} q6,-8 14,0" stroke="#E2232E" stroke-width="7" fill="none" stroke-linecap="round"/>')
    return "".join(o)

# --- definição das personagens ---------------------------------------------------
# Cada personagem: cabeça (base, sombra, rx, ry, offset y da cabeça), olhos (dx, dy, r), boca dy,
# camisola, sombra, calças, pele das mãos, pescoço, acessórios atrás/à frente da cara.
def _flame(hx,hy,e):
    big={"angry":1.9,"laugh":1.2,"happy":1.1,"surprised":1.35,"scared":0.6,"sad":0.55,"sick":0.5,"suspicious":0.9,"embarrassed":0}.get(e,1.0)
    if big==0:  # envergonhado: chama apagada, só fumo
        return (f'<path d="M{hx-6},{hy-122} q-20,-30 6,-52 q22,-24 0,-56" stroke="#9A9A9A" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/>'
                f'<path d="M{hx+14},{hy-120} q18,-26 -4,-48" stroke="#BDBDBD" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/>')
    col="#FF6A2E" if e=="angry" else "#FFB52E"
    return (f'<g transform="translate({hx},{hy-118}) scale({big}) translate({-hx},{-(hy-118)})">'
            f'<path d="M{hx},{hy-118} q-34,-38 -8,-82 q4,30 19,22 q-4,-30 19,-45 q30,52 0,105z" fill="{col}" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{hx+3},{hy-118} q-14,-21 -2,-45 q14,22 2,45z" fill="#FFE27A"/></g>')

def _f_fosforo(hx,hy,e,front):
    if not front: return _flame(hx,hy,e)
    return (f'<ellipse cx="{hx-50}" cy="{hy-75}" rx="30" ry="18" fill="#FF8A73" opacity=".8" transform="rotate(-25 {hx-50} {hy-75})"/>'
            f'<ellipse cx="{hx}" cy="{hy-110}" rx="44" ry="14" fill="#3A1A16" opacity=".55"/>')
def _f_azeitona(hx,hy,e,front):
    if not front: return ""
    return (f'<ellipse cx="{hx}" cy="{hy-122}" rx="52" ry="20" fill="#D9342B" stroke="{K}" stroke-width="7"/>'
            f'<ellipse cx="{hx-60}" cy="{hy-62}" rx="38" ry="16" fill="#C8DE8A" opacity=".8" transform="rotate(-20 {hx-60} {hy-62})"/>')
def _f_avo(hx,hy,e,front):
    if not front: return f'<path d="M{hx-147},{hy-10} q-14,-40 18,-60 q-6,30 10,40z M{hx+147},{hy-10} q14,-40 -18,-60 q6,30 -10,40z" fill="#F5F5F5" stroke="{K}" stroke-width="6"/>'
    return (f'<path d="M{hx-150},{hy-55} Q{hx-140},{hy-160} {hx},{hy-165} Q{hx+160},{hy-160} {hx+170},{hy-70} Q{hx+60},{hy-95} {hx-150},{hy-55}Z" fill="#6E6A5E" stroke="{K}" stroke-width="9"/><path d="M{hx-150},{hy-55} Q{hx},{hy-80} {hx+175},{hy-68}" stroke="{K}" stroke-width="7" fill="none"/>'
            f'<g fill="none" stroke="{K}" stroke-width="7"><circle cx="{hx-50}" cy="{hy+5}" r="36"/><circle cx="{hx+50}" cy="{hy+5}" r="36"/><path d="M{hx-14},{hy+5} h28"/></g>'
            f'<path d="M{hx-90},{hy+62} Q{hx-50},{hy+34} {hx},{hy+54} Q{hx+50},{hy+34} {hx+90},{hy+62} Q{hx+60},{hy+95} {hx},{hy+77} Q{hx-60},{hy+95} {hx-90},{hy+62}Z" fill="#F5F5F5" stroke="{K}" stroke-width="8"/>')
def _f_bufas(hx,hy,e,front):
    if not front: return ""
    return (f'<ellipse cx="{hx-100}" cy="{hy+50}" rx="26" ry="20" fill="#9FBF5A" stroke="{K}" stroke-width="5"/><ellipse cx="{hx+100}" cy="{hy+50}" rx="26" ry="20" fill="#9FBF5A" stroke="{K}" stroke-width="5"/>')
def _f_gamer(hx,hy,e,front):
    if not front: return ""
    return (f'<path d="M{hx-80},{hy-110} q40,-50 110,-40 q-20,20 -10,30 q40,-30 70,-10" fill="#2A1B12" stroke="{K}" stroke-width="7"/>'
            f'<path d="M{hx-150},{hy} Q{hx-150},{hy-175} {hx},{hy-175} Q{hx+150},{hy-175} {hx+150},{hy}" stroke="{K}" stroke-width="22" fill="none"/>'
            f'<rect x="{hx-182}" y="{hy-45}" width="52" height="90" rx="20" fill="#39FF7A" stroke="{K}" stroke-width="8"/><rect x="{hx+130}" y="{hy-45}" width="52" height="90" rx="20" fill="#39FF7A" stroke="{K}" stroke-width="8"/>'
            f'<path d="M{hx-150},{hy+30} q10,60 70,58" stroke="{K}" stroke-width="8" fill="none"/><circle cx="{hx-78}" cy="{hy+88}" r="10" fill="{K}"/>'
            f'<path d="M{hx-85},{hy+45} q35,14 70,0 M{hx+15},{hy+45} q35,14 70,0" stroke="{WOODSH}" stroke-width="6" fill="none"/>')
def _f_influ(hx,hy,e,front):
    if not front:
        return (f'<circle cx="{hx}" cy="{hy-10}" r="188" fill="none" stroke="#FFF6D8" stroke-width="44" opacity=".55"/>'
                f'<circle cx="{hx}" cy="{hy-10}" r="188" fill="none" stroke="#FFFFFF" stroke-width="26" filter="url(#ringglow)"/>')
    bx,by=hx+118,hy-105
    star="".join(f"{bx+math.cos(i*math.pi/8-math.pi/2)*(34 if i%2==0 else 27):.1f},{by+math.sin(i*math.pi/8-math.pi/2)*(34 if i%2==0 else 27):.1f} " for i in range(16))
    o=[f'<path d="M{hx-148},{hy-30} Q{hx-150},{hy-150} {hx-20},{hy-160} Q{hx+120},{hy-175} {hx+170},{hy-90} Q{hx+80},{hy-130} {hx+10},{hy-95} Q{hx-60},{hy-70} {hx-148},{hy-30}Z" fill="#F4C84A" stroke="{K}" stroke-width="9"/>',
       f'<path d="M{hx+60},{hy-140} q50,-10 90,30" stroke="#FFF2B0" stroke-width="10" fill="none" stroke-linecap="round"/>']
    gy=hy-28+(26 if e in("surprised","scared") else 0)   # óculos descaem quando se assusta
    o.append(f'<g stroke="{K}" stroke-width="7"><rect x="{hx-110}" y="{gy}" width="96" height="62" rx="24" fill="#111"/><rect x="{hx+14}" y="{gy}" width="96" height="62" rx="24" fill="#111"/><path d="M{hx-14},{gy+22} h28" fill="none"/></g>')
    o.append(f'<path d="M{hx-90},{gy+14} l22,-8" stroke="#fff" stroke-width="7" opacity=".7" stroke-linecap="round"/>')
    o.append(f'<polygon points="{star}" fill="#1D9BF0" stroke="{K}" stroke-width="6" stroke-linejoin="round"/><path d="M{bx-13},{by+1} l9,10 l18,-20" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(o)

CHARS={
 "matchy":  dict(name="MATCHY",pt="Fósforo",base="#E3402F",shade="#B32A1F",rx=118,ry=125,hyo=150,eye=(44,-5,36),mdy=64,
                 shirt="#2B2B2E",shirt_sh="#18181A",pants="#3B3B4F",skin=WOOD,neck=80,idle=("hip","hip"),acc=_f_fosforo,bg="#FFE9D6",base_expr="neutral",browfix=6),
 "olive":   dict(name="OLIVE",pt="Azeitona",base="#7FA03A",shade="#58772A",rx=150,ry=130,hyo=170,eye=(50,0,40),mdy=66,
                 shirt="#F4F1E8",shirt_sh="#D9D3C2",pants="#2D4B7A",skin=WOOD,neck=62,idle=("down","down"),acc=_f_azeitona,bg="#EEF3DC",stripes="#2D4B7A"),
 "grandpa": dict(name="GRANDPA STICK",pt="Avô",base="#F3D9B5",shade="#D9B486",rx=145,ry=130,hyo=160,eye=(50,5,24),mdy=96,
                 shirt="#8A5A3C",shirt_sh="#6B4229",pants="#55524B",skin="#F3D9B5",neck=62,idle=("down","cane"),acc=_f_avo,bg="#F3EADB",browcol="#F5F5F5",browin=True,buttons=True),
 "gus":     dict(name="GASSY GUS",pt="O Bufas",base="#E4D79A",shade="#C2B66E",rx=145,ry=130,hyo=160,eye=(50,-8,40),mdy=72,
                 shirt="#7E8B4A",shirt_sh="#61703A",pants="#5A4A3A",skin=WOOD,neck=62,idle=("belly","down"),acc=_f_bufas,bg="#EEF0D6",clouds=True,base_tint=True),
 "stickbot":dict(name="STICKBOT",pt="Palito IA",base="#C9D2DD",shade="#9AA6B5",rx=150,ry=135,hyo=160,eye=None,mdy=40,
                 shirt="#E8ECF2",shirt_sh="#C3CAD6",pants="#3E4A5C",skin="#B9C3D0",neck=66,neck_col="#9AA6B5",idle=("down","hip"),acc=None,bg="#E3EEF8",robot=True),
 "lagzilla":dict(name="LAGZILLA",pt="Gamer",base="#F1D2A2",shade="#D4AD73",rx=145,ry=130,hyo=160,eye=(48,0,42),mdy=78,
                 shirt="#4B2E83",shirt_sh="#35205E",pants="#2C2C36",skin=WOOD,neck=62,idle=("front","front"),acc=_f_gamer,bg="#EAE2F7",bloodshot=True,hood=True),
 "lexi":    dict(name="LEXI LIKES",pt="Influencer",base="#F2CE98",shade="#D6A867",rx=145,ry=130,hyo=160,eye=None,mdy=74,
                 shirt="#FF7EB6",shirt_sh="#E35A98",pants="#F4F1E8",skin=WOOD,neck=62,idle=("down","selfie"),acc=_f_influ,bg="#FCE4EF",glasses=True,collar=True),
}

def _robot_face(hx,hy,e,m):
    o=[f'<path d="M{hx},{hy-130} v-70" stroke="{K}" stroke-width="10"/>']
    ant={"angry":"#FF2030","happy":"#4CFF7A","laugh":"#4CFF7A","sad":"#5AA0FF","sick":"#B6FF4C"}.get(e,"#FF4F5E")
    o.append(f'<circle cx="{hx}" cy="{hy-210}" r="20" fill="{ant}" stroke="{K}" stroke-width="7"/>')
    return "".join(o)
def _robot_visor(hx,hy,e,m):
    C="#34E7FF"; o=[f'<rect x="{hx-110}" y="{hy-55}" width="220" height="120" rx="45" fill="#14202E" stroke="{K}" stroke-width="8"/>']
    for sd in (-1,1):
        x=hx+sd*50; y=hy-5
        if e in("happy","laugh"): o.append(f'<path d="M{x-20},{y+8} q20,-28 40,0" stroke="{C}" stroke-width="10" fill="none" stroke-linecap="round"/>')
        elif e=="angry": o.append(f'<path d="M{x-20},{y-12+(14 if sd<0 else 0)} L{x+20},{y-12+(0 if sd<0 else 14)} L{x+20},{y+14} L{x-20},{y+14}Z" fill="{C}"/>')
        elif e=="sad": o.append(f'<path d="M{x-20},{y-4+(0 if sd<0 else 12)} L{x+20},{y-4+(12 if sd<0 else 0)} L{x+20},{y+16} L{x-20},{y+16}Z" fill="{C}"/>')
        elif e=="surprised": o.append(f'<circle cx="{x}" cy="{y}" r="24" fill="none" stroke="{C}" stroke-width="9"/>')
        elif e=="scared": o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{C}"/>')
        elif e=="embarrassed": o.append(f'<path d="M{x-16+(0 if sd<0 else 32)},{y-16} l{16*(1 if sd<0 else -1)},16 l{-16*(1 if sd<0 else -1)},16" stroke="{C}" stroke-width="9" fill="none" stroke-linecap="round"/>')
        elif e=="suspicious": o.append(f'<rect x="{x-20}" y="{y}" width="40" height="14" rx="5" fill="{C}"/>')
        elif e=="sick": o.append(f'<path d="M{x-16},{y-16} l32,32 M{x+16},{y-16} l-32,32" stroke="{C}" stroke-width="9" stroke-linecap="round"/>')
        else: o.append(f'<rect x="{x-20}" y="{y-20}" width="40" height="40" rx="10" fill="{C}"/>')
    my=hy+38
    if m>0.12:
        for i,dx in enumerate((-30,-15,0,15,30)):
            h=6+m*30*(1-abs(dx)/45); o.append(f'<rect x="{hx+dx-5}" y="{my-h/2}" width="10" height="{h}" rx="4" fill="{C}"/>')
    elif e in("happy","laugh","neutral"): o.append(f'<path d="M{hx-30},{my-4} q30,{24 if e!="neutral" else 16} 60,0" stroke="{C}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    elif e in("sad","sick"): o.append(f'<path d="M{hx-26},{my+10} q26,-18 52,0" stroke="{C}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    elif e in("surprised","scared"): o.append(f'<ellipse cx="{hx}" cy="{my+4}" rx="12" ry="14" fill="none" stroke="{C}" stroke-width="7"/>')
    elif e=="angry": o.append(f'<path d="M{hx-30},{my} l10,-8 l10,8 l10,-8 l10,8 l10,-8 l10,8" stroke="{C}" stroke-width="7" fill="none" stroke-linejoin="round"/>')
    else: o.append(f'<path d="M{hx-26},{my+4} h52" stroke="{C}" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<circle cx="{hx-150}" cy="{hy}" r="20" fill="#9AA6B5" stroke="{K}" stroke-width="7"/><circle cx="{hx+150}" cy="{hy}" r="20" fill="#9AA6B5" stroke="{K}" stroke-width="7"/>')
    o.append(f'<path d="M{hx-80},{hy-100} q-14,-6 -20,8" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/>')
    if e=="embarrassed": o.append(f'<ellipse cx="{hx-112}" cy="{hy+50}" rx="22" ry="10" fill="#FF6F7D" opacity=".8"/><ellipse cx="{hx+112}" cy="{hy+50}" rx="22" ry="10" fill="#FF6F7D" opacity=".8"/>')
    if e in("scared","sick","embarrassed"): o.append(f'<path d="M{hx+150},{hy-60} q16,-28 4,-56 q22,28 8,58Z" fill="#9FD8FF" stroke="{K}" stroke-width="5"/>')
    if e=="angry": o.append(f'<path d="M{hx+70},{hy-140} q10,-30 -6,-50 M{hx+100},{hy-128} q10,-30 -6,-50" stroke="#B9B9B9" stroke-width="9" fill="none" stroke-linecap="round"/>')
    return "".join(o)

def face(c,expr,hx,hy,m=0.0,uid="x",back=True,blink=False):
    C=CHARS[c]; e=E[expr]; o=[]
    if blink and e["open"]>0.12 and not e.get("closed"): e=dict(e,open=0.05)
    if C.get("robot"):
        o.append(_robot_face(hx,hy,expr,m)); o.append(head(hx,hy,C["rx"],C["ry"],C["base"],C["shade"],f"h{uid}")); o.append(_robot_visor(hx,hy,expr,m)); return "".join(o)
    if C["acc"] and back: o.append(C["acc"](hx,hy,expr,False))
    o.append(C["custom_head"](hx,hy,uid) if C.get("custom_head") else head(hx,hy,C["rx"],C["ry"],C["base"],C["shade"],f"h{uid}"))
    if C.get("base_tint"): o.append(f'<ellipse cx="{hx}" cy="{hy+45}" rx="120" ry="60" fill="#A8C46A" opacity=".55"/>')
    if not C.get("base_tint"): o.append(_fx(hx,hy,C["rx"],C["ry"],dict(e,fx=[f for f in e["fx"] if f=="green"]),0,0,0))
    if C.get("glasses"):
        o.append(C["acc"](hx,hy,expr,True))
        if expr in("surprised","scared"):  # olhos espreitam por cima dos óculos
            for sd in (-1,1): o.append(_eye(hx+sd*62,hy-20,26,dict(e,open=1.0),C["base"],f"e{uid}{sd}",sd))
        ey,ex,er=hy-40,62,30
        o.append(_brows(hx,ey+10,ex,er,e))
    else:
        ex,edy,er=C["eye"]; ey=hy+edy
        for sd in (-1,1): o.append(_eye(hx+sd*ex,ey,er,e,C["base"],f"e{uid}{sd}",sd))
        if C.get("bloodshot") and e["open"]>0.12:
            o.append(f'<path d="M{hx-75},{ey-6} l14,4 M{hx-70},{ey+14} l12,-2 M{hx+75},{ey-6} l-14,4 M{hx+70},{ey+14} l-12,-2" stroke="#E2483E" stroke-width="4"/>')
        if C["acc"]: o.append(C["acc"](hx,hy,expr,True))
        if C.get("browcol"):
            eb=dict(e); o.append(_brows(hx,ey-6,ex,36,eb,C["browcol"],18)); o.append(_brows(hx,ey-6,ex,36,eb,K,3))
        else:
            eb=dict(e);
            if C.get("browfix") and expr=="neutral": eb["brow"]=(14,-6)
            o.append(_brows(hx,ey,ex,er,eb))
    my=hy+C["mdy"]
    if C["pt"]=="Avô":
        o.append(_mouth(hx,my+6,e["mouth"],m,0.7))   # boca pequena por baixo do bigode
    else:
        o.append(_mouth(hx,my,e["mouth"],m,1.0))
    ex_=C["eye"][0] if C["eye"] else 62; er_=C["eye"][2] if C["eye"] else 30; ey_=hy+(C["eye"][1] if C["eye"] else 20)
    o.append(_fx(hx,hy,C["rx"],C["ry"],dict(e,fx=[f for f in e["fx"] if f!="green"]),ex_,ey_,er_))
    return "".join(o)

# --- corpo e poses --------------------------------------------------------------
def _tube(pts,col,w=18):
    d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    return (f'<path d="{d}" stroke="{K}" stroke-width="{w+12}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
def _hand(x,y,col,r=15): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{K}" stroke-width="6"/>'
# pontos do braço: (dx para FORA do corpo, dy) a partir do ombro
ARMS={"down":[(0,0),(14,55),(8,110)],"hip":[(0,0),(45,50),(10,85)],"front":[(0,0),(10,60),(-35,95)],"belly":[(0,0),(5,60),(-45,80)],
      "selfie":[(0,0),(50,-20),(95,-80)],"cane":[(0,0),(20,55),(40,105)],"talk":[(0,0),(35,55),(75,25)],"wave":[(0,0),(45,-40),(60,-115)],
      "point":[(0,0),(60,8),(130,0)],"shrug":[(0,0),(48,38),(88,-4)],"facepalm":[(0,0),(30,-40),(-45,-190)],"fist_up":[(0,0),(32,-60),(22,-132)],
      "cross":[(0,0),(-25,52),(-112,44)]}
FRONT={"front","belly","selfie","facepalm","cross"}
LEGS={"stand":[((-30,0),(-33,80)),((30,0),(33,80))],"jump":[((-30,0),(-55,40),(-35,70)),((30,0),(55,40),(35,70))]}

def body(c,x,top,arms,legs="stand"):
    C=CHARS[c]; o=[]; sh_y=top; hip=top+125
    if C.get("clouds"):
        o.append("".join(f'<g opacity=".85"><circle cx="{x+dx}" cy="{top-322+dy}" r="{r}" fill="#B9D77A" stroke="#6E8C2E" stroke-width="5"/><circle cx="{x+dx+r*.8}" cy="{top-322+dy+8}" r="{r*.8}" fill="#B9D77A" stroke="#6E8C2E" stroke-width="5"/></g>' for dx,dy,r in ((-150,470,38),(120,500,32),(-170,390,24))))
    jy=-30 if legs=="jump" else 0
    if c=="lexi": o.append(f'<path d="M{x},{top-322+160+178} v120" stroke="#555" stroke-width="10"/>')
    for leg in LEGS[legs]:
        pts=[(x+a,hip-5+b) for a,b in leg]; o.append(_tube(pts,C["pants"],22))
        fx,fy=pts[-1]; o.append(f'<ellipse cx="{fx+(10 if fx>x else -10)}" cy="{fy+8}" rx="28" ry="14" fill="#2A2A2A" stroke="{K}" stroke-width="6"/>')
    hands=[]; armsvg={}
    for side,key in zip((-1,1),arms):
        sx,sy=x+side*70,sh_y+22; pts=[(sx+side*px,sy+py) for px,py in ARMS[key]]
        armsvg[side]=(_tube(pts,C["shirt"],26),pts[-1],key)
    for side in (-1,1):
        if armsvg[side][2] not in FRONT: o.append(armsvg[side][0])
    o.append(f'<path d="M{x-78},{sh_y+18} Q{x},{sh_y-14} {x+78},{sh_y+18} L{x+88},{hip} Q{x},{hip+18} {x-88},{hip}Z" fill="{C["shirt"]}" stroke="{K}" stroke-width="{OW}" stroke-linejoin="round"/>')
    o.append(f'<path d="M{x-74},{sh_y+26} L{x-84},{hip-4} Q{x-60},{hip+6} {x-40},{hip+8} Q{x-60},{sh_y+80} {x-44},{sh_y+8}Z" fill="{C["shirt_sh"]}"/>')
    if C.get("stripes"): o.append("".join(f'<path d="M{x-86},{top+8+i*26} H{x+86}" stroke="{C["stripes"]}" stroke-width="9" opacity=".85"/>' for i in range(4)))
    if C.get("buttons"): o.append("".join(f'<circle cx="{x}" cy="{top+23+i*32}" r="7" fill="#E8D3A8" stroke="{K}" stroke-width="3"/>' for i in range(3)))
    if C.get("robot"): o.append(f'<path d="M{x-40},{top+28} h30 v30 h40 M{x+10},{top+78} h30" stroke="#34C6FF" stroke-width="6" fill="none"/><circle cx="{x+45}" cy="{top+78}" r="7" fill="#34C6FF"/>')
    if C.get("hood"): o.append(f'<path d="M{x-60},{top-22} q60,50 120,0" stroke="{K}" stroke-width="7" fill="#3A2368"/>')
    if C.get("collar"): o.append(f'<path d="M{x-78},{top-4} l40,40 l38,-48" stroke="#fff" stroke-width="7" fill="none"/>')
    for side in (-1,1):
        if armsvg[side][2] in FRONT: o.append(armsvg[side][0])
    for side in (-1,1): hands.append(armsvg[side][1])
    for hx,hy in hands: o.append(_hand(hx,hy,C["skin"]))
    nl=C["neck"]
    o.append(stick_neck(x,sh_y-nl,34,nl+12) if not C.get("neck_col") else f'<rect x="{x-17}" y="{sh_y-nl}" width="34" height="{nl+12}" rx="8" fill="{C["neck_col"]}" stroke="{K}" stroke-width="9"/>')
    return "".join(o),hands,jy

def props(c,hands,arms,top,x):
    o=[]; C=CHARS[c]
    if c=="grandpa" and arms[1]=="cane":
        hx2,hy2=hands[1]; o.append(f'<path d="M{hx2},{hy2-10} v95 M{hx2},{hy2-10} q0,-26 -26,-26" stroke="#4A2C14" stroke-width="13" fill="none" stroke-linecap="round"/>'+_hand(hx2,hy2,C["skin"]))
    if c=="lagzilla" and arms==("front","front"):
        o.append(f'<rect x="{x-60}" y="{top+56}" width="120" height="52" rx="26" fill="#2B2B2B" stroke="{K}" stroke-width="7"/><circle cx="{x+30}" cy="{top+76}" r="7" fill="#FF4F5E"/><circle cx="{x+42}" cy="{top+90}" r="7" fill="#4CD964"/><path d="M{x-38},{top+82} h22 M{x-27},{top+71} v22" stroke="#ddd" stroke-width="6"/>')
        o.append(f'<rect x="{x+105}" y="{top+58}" width="38" height="70" rx="8" fill="#39FF7A" stroke="{K}" stroke-width="6"/><path d="M{x+110},{top+78} h28" stroke="{K}" stroke-width="5"/>')
    if c=="lexi" and arms[1] in("selfie","wave","talk","point"):
        px,py=hands[1]; o.append(f'<rect x="{px-26}" y="{py-80}" width="52" height="92" rx="10" fill="#222" stroke="{K}" stroke-width="7"/><circle cx="{px}" cy="{py-66}" r="6" fill="#4af"/>'+_hand(px,py,C["skin"]))
    return "".join(o)

def character(c,expr="neutral",pose="idle",cx=0,top=0,m=0.0,uid=None,blink=False):
    """Personagem completa. top = topo do 'cartão' original (cabeça em top+hyo, ombros em top+322)."""
    C=CHARS[c]; la,ra,legs,_=POSE_DEF[pose]
    arms=C["idle"] if pose=="idle" else (la,ra)
    uid=uid or f"{c}{expr}{pose}"
    b,hands,jy=body(c,cx,top+322,arms,legs)
    hx,hy=cx,top+C["hyo"]
    shake=3 if "shake" in E[expr]["fx"] else 0
    behind=C["acc"](hx,hy,expr,False) if C["acc"] else ""   # chama, anel de luz, orelhas: atrás de tudo
    f=face(c,expr,hx+shake,hy,m,uid,back=False,blink=blink)
    over=""
    if pose=="facepalm":  # mão por cima da cara
        hxp,hyp=hands[1]; over=_hand(hxp,hyp,C["skin"],22)
    return f'<g transform="translate(0,{jy})">{behind}{b}{props(c,hands,arms,top+322,cx)}{f}{over}</g>'

RINGGLOW='<defs><filter id="ringglow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
