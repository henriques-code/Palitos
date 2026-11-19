import math
from premium import defs, head, stick_neck, K, OW, WOOD, WOODSH
from anim2 import eye
SK=WOOD
def tube(pts,col,w=18):
    d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    return (f'<path d="{d}" stroke="{K}" stroke-width="{w+12}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
def hand(x,y,col=SK,r=15): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{K}" stroke-width="6"/>'
def body(x,top,shirt,shade,pants="#3B3B4F",skin=SK,arms=("down","down"),neck_len=66,neck_col=None,extra_back="",extra_front=""):
    o=[extra_back]
    sh_y=top; hip=top+125; feet=hip+80
    # legs
    for dx in (-30,30):
        o.append(tube([(x+dx,hip-5),(x+dx*1.1,feet-14)],pants,22))
        o.append(f'<ellipse cx="{x+dx*1.1+(10 if dx>0 else -10)}" cy="{feet-8}" rx="28" ry="14" fill="#2A2A2A" stroke="{K}" stroke-width="6"/>')
    # arms
    A={"down":[(0,0),(-14,55),(-8,110)],"hip":[(0,0),(-45,50),(-10,85)],"up":[(0,0),(-30,-50),(-40,-110)],
       "front":[(0,0),(-10,60),(35,95)],"belly":[(0,0),(-5,60),(45,80)],"selfie":[(0,0),(-50,-20),(-95,-80)],"cane":[(0,0),(-20,55),(-40,105)]}
    hands=[]
    for side,key in zip((-1,1),arms):
        sx,sy=x+side*70,sh_y+22; pts=[(sx+side*-px*-1 if False else sx+side*abs(px)*(1 if px<=0 else -1)*-1,sy+py) for px,py in A[key]]
        pts=[(sx+(-px if side<0 else px)*-1,sy+py) for px,py in A[key]]
        o.append(tube(pts,shirt,26)); hands.append(pts[-1])
    # torso
    o.append(f'<path d="M{x-78},{sh_y+18} Q{x},{sh_y-14} {x+78},{sh_y+18} L{x+88},{hip} Q{x},{hip+18} {x-88},{hip}Z" fill="{shirt}" stroke="{K}" stroke-width="{OW}" stroke-linejoin="round"/>')
    o.append(f'<path d="M{x-74},{sh_y+26} L{x-84},{hip-4} Q{x-60},{hip+6} {x-40},{hip+8} Q{x-60},{sh_y+80} {x-44},{sh_y+8}Z" fill="{shade}"/>')
    # re-draw arms over torso edges only for front poses
    for side,key in zip((-1,1),arms):
        if key in("front","belly","selfie"):
            sx,sy=x+side*70,sh_y+22; pts=[(sx+(-px if side<0 else px)*-1,sy+py) for px,py in A[key]]
            o.append(tube(pts,shirt,26))
    for hx,hy in hands: o.append(hand(hx,hy,skin))
    o.append(stick_neck(x,sh_y-neck_len,34,neck_len+12) if neck_col is None else
             f'<rect x="{x-17}" y="{sh_y-neck_len}" width="34" height="{neck_len+12}" rx="8" fill="{neck_col}" stroke="{K}" stroke-width="9"/>')
    o.append(extra_front)
    return "".join(o), hands
def brows(x,y,s,kind):
    d={"grumpy":f"M{x-100*s},{y-62*s} L{x-30*s},{y-38*s} M{x+100*s},{y-62*s} L{x+30*s},{y-38*s}",
       "calm":f"M{x-95*s},{y-60*s} Q{x-62*s},{y-80*s} {x-28*s},{y-62*s} M{x+28*s},{y-62*s} Q{x+62*s},{y-80*s} {x+95*s},{y-60*s}",
       "sly":f"M{x-95*s},{y-58*s} Q{x-62*s},{y-72*s} {x-28*s},{y-58*s} M{x+28*s},{y-74*s} Q{x+62*s},{y-92*s} {x+95*s},{y-70*s}",
       "sick":f"M{x-95*s},{y-52*s} Q{x-62*s},{y-74*s} {x-28*s},{y-72*s} M{x+28*s},{y-72*s} Q{x+62*s},{y-74*s} {x+95*s},{y-52*s}",
       "tired":f"M{x-95*s},{y-64*s} Q{x-62*s},{y-74*s} {x-28*s},{y-58*s} M{x+28*s},{y-58*s} L{x+50*s},{y-74*s} L{x+66*s},{y-62*s} L{x+95*s},{y-70*s}"}[kind]
    return f'<path d="{d}" stroke="{K}" stroke-width="{11*s}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'

def card_fosforo(cx,top):
    o=[]; hx,hy=cx,top+150
    b,_=body(cx,top+322,"#2B2B2E","#18181A",arms=("hip","hip"),neck_len=80); o.append(b)
    # flame
    o.append(f'<path d="M{hx},{hy-118} q-34,-38 -8,-82 q4,30 19,22 q-4,-30 19,-45 q30,52 0,105z" fill="#FFB52E" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><path d="M{hx+3},{hy-118} q-14,-21 -2,-45 q14,22 2,45z" fill="#FFE27A"/>')
    o.append(head(hx,hy,118,125,"#E3402F","#B32A1F","hf"))
    o.append(f'<ellipse cx="{hx-50}" cy="{hy-75}" rx="30" ry="18" fill="#FF8A73" opacity=".8" transform="rotate(-25 {hx-50} {hy-75})"/>')
    o.append(f'<ellipse cx="{hx}" cy="{hy-110}" rx="44" ry="14" fill="#3A1A16" opacity=".55"/>')
    o.append(eye(hx-44,hy-5,36,0.8,0.35,(0,4),1,"fe1")+eye(hx+44,hy-5,36,0.8,0.35,(0,4),1,"fe2"))
    o.append(brows(hx,hy,1,"grumpy"))
    o.append(f'<path d="M{hx-36},{hy+72} q36,-26 72,0" stroke="{K}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return "".join(o)
def card_azeitona(cx,top):
    o=[]; hx,hy=cx,top+170
    b,_=body(cx,top+322,"#F4F1E8","#D9D3C2",pants="#2D4B7A",arms=("down","down"),neck_len=62)
    stripes="".join(f'<path d="M{cx-86},{top+330+i*26} H{cx+86}" stroke="#2D4B7A" stroke-width="9" opacity=".85"/>' for i in range(4))
    o.append(b+stripes)
    o.append(head(hx,hy,150,130,"#7FA03A","#58772A","ha"))
    o.append(f'<ellipse cx="{hx}" cy="{hy-122}" rx="52" ry="20" fill="#D9342B" stroke="{K}" stroke-width="7"/>')
    o.append(f'<ellipse cx="{hx-60}" cy="{hy-62}" rx="38" ry="16" fill="#C8DE8A" opacity=".8" transform="rotate(-20 {hx-60} {hy-62})"/>')
    o.append(eye(hx-50,hy,40,1,0,(6,0),1,"ae1")+eye(hx+50,hy,40,1,0,(6,0),1,"ae2"))
    o.append(brows(hx,hy+5,1,"sly"))
    o.append(f'<path d="M{hx-45},{hy+65} q50,30 90,-10" stroke="{K}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return "".join(o)
def card_avo(cx,top):
    o=[]; hx,hy=cx,top+160
    b,hands=body(cx,top+322,"#8A5A3C","#6B4229",pants="#55524B",arms=("down","cane"),neck_len=62)
    o.append(b)
    hx2,hy2=hands[1]; o.append(f'<path d="M{hx2},{hy2-10} v{95} M{hx2},{hy2-10} q0,-26 -26,-26" stroke="#4A2C14" stroke-width="13" fill="none" stroke-linecap="round"/>'+hand(hx2,hy2,"#F3D9B5"))
    for i in range(3): o.append(f'<circle cx="{cx}" cy="{top+345+i*32}" r="7" fill="#E8D3A8" stroke="{K}" stroke-width="3"/>')
    o.append(head(hx,hy,145,130,"#F3D9B5","#D9B486","hv"))
    o.append(f'<path d="M{hx-147},{hy-10} q-14,-40 18,-60 q-6,30 10,40z M{hx+147},{hy-10} q14,-40 -18,-60 q6,30 -10,40z" fill="#F5F5F5" stroke="{K}" stroke-width="6"/>')
    o.append(f'<path d="M{hx-150},{hy-55} Q{hx-140},{hy-160} {hx},{hy-165} Q{hx+160},{hy-160} {hx+170},{hy-70} Q{hx+60},{hy-95} {hx-150},{hy-55}Z" fill="#6E6A5E" stroke="{K}" stroke-width="9"/><path d="M{hx-150},{hy-55} Q{hx},{hy-80} {hx+175},{hy-68}" stroke="{K}" stroke-width="7" fill="none"/>')
    o.append(f'<path d="M{hx-100},{hy-40} q35,-30 70,-6 M{hx+30},{hy-46} q35,-24 70,6" stroke="#F5F5F5" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M{hx-100},{hy-40} q35,-30 70,-6 M{hx+30},{hy-46} q35,-24 70,6" stroke="{K}" stroke-width="3" fill="none" opacity=".4"/>')
    o.append(f'<g fill="none" stroke="{K}" stroke-width="7"><circle cx="{hx-50}" cy="{hy+5}" r="34"/><circle cx="{hx+50}" cy="{hy+5}" r="34"/><path d="M{hx-16},{hy+5} h32"/></g>')
    o.append(f'<path d="M{hx-62},{hy+10} q12,-12 24,0 M{hx+38},{hy+10} q12,-12 24,0" stroke="{K}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M{hx-90},{hy+70} Q{hx-50},{hy+40} {hx},{hy+62} Q{hx+50},{hy+40} {hx+90},{hy+70} Q{hx+60},{hy+105} {hx},{hy+85} Q{hx-60},{hy+105} {hx-90},{hy+70}Z" fill="#F5F5F5" stroke="{K}" stroke-width="8"/>')
    return "".join(o)
def card_bufas(cx,top):
    o=[]; hx,hy=cx,top+160
    clouds="".join(f'<g opacity=".85"><circle cx="{cx+dx}" cy="{top+dy}" r="{r}" fill="#B9D77A" stroke="#6E8C2E" stroke-width="5"/><circle cx="{cx+dx+r*.8}" cy="{top+dy+8}" r="{r*.8}" fill="#B9D77A" stroke="#6E8C2E" stroke-width="5"/></g>' for dx,dy,r in ((-150,470,38),(120,500,32),(-170,390,24)))
    b,hands=body(cx,top+322,"#7E8B4A","#61703A",pants="#5A4A3A",arms=("belly","down"),neck_len=62,extra_back=clouds)
    o.append(b)
    o.append(f'<path d="M{cx+140},{top+430} q14,-20 0,-40 M{cx+165},{top+440} q14,-20 0,-40 M{cx-140},{top+340} q-14,-20 0,-40" stroke="#6E8C2E" stroke-width="7" fill="none" stroke-linecap="round"/>')
    o.append(head(hx,hy,145,130,"#E4D79A","#C2B66E","hb"))
    o.append(f'<ellipse cx="{hx}" cy="{hy+45}" rx="120" ry="60" fill="#A8C46A" opacity=".55"/>')
    o.append(eye(hx-50,hy-8,40,0.55,0.6,(0,8),1,"be1")+eye(hx+50,hy-8,40,0.55,0.6,(0,8),1,"be2"))
    o.append(brows(hx,hy-5,1,"sick"))
    o.append(f'<path d="M{hx-55},{hy+70} q14,-16 28,0 q14,16 28,0 q14,-16 28,0 q14,16 28,0" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{hx-100}" cy="{hy+50}" rx="26" ry="20" fill="#9FBF5A" stroke="{K}" stroke-width="5"/><ellipse cx="{hx+100}" cy="{hy+50}" rx="26" ry="20" fill="#9FBF5A" stroke="{K}" stroke-width="5"/>')
    o.append(f'<path d="M{hx+150},{hy-60} q16,-28 4,-56 q22,28 8,58Z" fill="#9FD8FF" stroke="{K}" stroke-width="5"/>')
    return "".join(o)
def card_ia(cx,top):
    o=[]; hx,hy=cx,top+160
    b,_=body(cx,top+322,"#E8ECF2","#C3CAD6",pants="#3E4A5C",skin="#B9C3D0",arms=("down","hip"),neck_len=66,neck_col="#9AA6B5")
    o.append(b+f'<path d="M{cx-40},{top+350} h30 v30 h40 M{cx+10},{top+400} h30" stroke="#34C6FF" stroke-width="6" fill="none"/><circle cx="{cx+45}" cy="{top+400}" r="7" fill="#34C6FF"/>')
    o.append(f'<path d="M{hx},{hy-130} v-70" stroke="{K}" stroke-width="10"/><circle cx="{hx}" cy="{hy-210}" r="20" fill="#FF4F5E" stroke="{K}" stroke-width="7"/>')
    o.append(head(hx,hy,150,135,"#C9D2DD","#9AA6B5","hi"))
    o.append(f'<rect x="{hx-110}" y="{hy-55}" width="220" height="120" rx="45" fill="#14202E" stroke="{K}" stroke-width="8"/>')
    o.append(f'<rect x="{hx-70}" y="{hy-25}" width="40" height="40" rx="10" fill="#34E7FF"/><rect x="{hx+30}" y="{hy-25}" width="40" height="40" rx="10" fill="#34E7FF"/><path d="M{hx-30},{hy+38} q30,18 60,0" stroke="#34E7FF" stroke-width="8" fill="none" stroke-linecap="round"/>')
    o.append(f'<circle cx="{hx-150}" cy="{hy}" r="20" fill="#9AA6B5" stroke="{K}" stroke-width="7"/><circle cx="{hx+150}" cy="{hy}" r="20" fill="#9AA6B5" stroke="{K}" stroke-width="7"/>')
    o.append(f'<path d="M{hx-80},{hy-100} q-14,-6 -20,8" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/>')
    return "".join(o)
def card_gamer(cx,top):
    o=[]; hx,hy=cx,top+160
    b,hands=body(cx,top+322,"#4B2E83","#35205E",pants="#2C2C36",arms=("front","front"),neck_len=62)
    o.append(b)
    o.append(f'<path d="M{cx-60},{top+300} q60,50 120,0" stroke="{K}" stroke-width="7" fill="#3A2368"/>')
    o.append(f'<rect x="{cx-60}" y="{top+378}" width="120" height="52" rx="26" fill="#2B2B2B" stroke="{K}" stroke-width="7"/><circle cx="{cx+30}" cy="{top+398}" r="7" fill="#FF4F5E"/><circle cx="{cx+42}" cy="{top+412}" r="7" fill="#4CD964"/><path d="M{cx-38},{top+404} h22 M{cx-27},{top+393} v22" stroke="#ddd" stroke-width="6"/>')
    o.append(f'<rect x="{cx+105}" y="{top+380}" width="38" height="70" rx="8" fill="#39FF7A" stroke="{K}" stroke-width="6"/><path d="M{cx+110},{top+400} h28" stroke="{K}" stroke-width="5"/>')
    o.append(head(hx,hy,145,130,"#F1D2A2","#D4AD73","hg"))
    o.append(f'<path d="M{hx-80},{hy-110} q40,-50 110,-40 q-20,20 -10,30 q40,-30 70,-10" fill="#2A1B12" stroke="{K}" stroke-width="7"/>')
    o.append(f'<path d="M{hx-150},{hy} Q{hx-150},{hy-175} {hx},{hy-175} Q{hx+150},{hy-175} {hx+150},{hy}" stroke="{K}" stroke-width="22" fill="none"/>')
    o.append(f'<rect x="{hx-182}" y="{hy-45}" width="52" height="90" rx="20" fill="#39FF7A" stroke="{K}" stroke-width="8"/><rect x="{hx+130}" y="{hy-45}" width="52" height="90" rx="20" fill="#39FF7A" stroke="{K}" stroke-width="8"/>')
    o.append(f'<path d="M{hx-150},{hy+30} q10,60 70,58" stroke="{K}" stroke-width="8" fill="none"/><circle cx="{hx-78}" cy="{hy+88}" r="10" fill="{K}"/>')
    o.append(eye(hx-48,hy,42,1,0,(0,0),0.7,"ge1")+eye(hx+48,hy,42,1,0,(0,0),0.7,"ge2"))
    o.append(f'<path d="M{hx-75},{hy-6} l14,4 M{hx-70},{hy+14} l12,-2 M{hx+75},{hy-6} l-14,4 M{hx+70},{hy+14} l-12,-2" stroke="#E2483E" stroke-width="4"/>')
    o.append(f'<path d="M{hx-85},{hy+45} q35,14 70,0 M{hx+15},{hy+45} q35,14 70,0" stroke="{WOODSH}" stroke-width="6" fill="none"/>')
    o.append(brows(hx,hy,1,"tired"))
    o.append(f'<path d="M{hx-30},{hy+75} h60" stroke="{K}" stroke-width="10" stroke-linecap="round"/>')
    return "".join(o)
def card_influ(cx,top):
    o=[]; hx,hy=cx,top+160; ring=[]
    ring.append(f'<circle cx="{hx}" cy="{hy-10}" r="188" fill="none" stroke="#FFF6D8" stroke-width="44" opacity=".55"/><circle cx="{hx}" cy="{hy-10}" r="188" fill="none" stroke="#FFFFFF" stroke-width="26" filter="url(#ringglow)"/><circle cx="{hx}" cy="{hy-10}" r="188" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="2 0" opacity=".25"/>')
    ring.append(f'<path d="M{hx},{hy+178} v{120}" stroke="#555" stroke-width="10"/>')
    o.append("".join(ring))
    b,hands=body(cx,top+322,"#FF7EB6","#E35A98",pants="#F4F1E8",arms=("down","selfie"),neck_len=62)
    o.append(b)
    px,py=hands[1]; o.append(f'<rect x="{px-26}" y="{py-80}" width="52" height="92" rx="10" fill="#222" stroke="{K}" stroke-width="7"/><circle cx="{px}" cy="{py-66}" r="6" fill="#4af"/>'+hand(px,py))
    o.append(f'<path d="M{cx-78},{top+318} l40,40 l38,-48" stroke="#fff" stroke-width="7" fill="none"/>')
    o.append(head(hx,hy,145,130,"#F2CE98","#D6A867","hn"))
    o.append(f'<path d="M{hx-148},{hy-30} Q{hx-150},{hy-150} {hx-20},{hy-160} Q{hx+120},{hy-175} {hx+170},{hy-90} Q{hx+80},{hy-130} {hx+10},{hy-95} Q{hx-60},{hy-70} {hx-148},{hy-30}Z" fill="#F4C84A" stroke="{K}" stroke-width="9"/>')
    o.append(f'<path d="M{hx+60},{hy-140} q50,-10 90,30" stroke="#FFF2B0" stroke-width="10" fill="none" stroke-linecap="round"/>')
    o.append(f'<g stroke="{K}" stroke-width="7"><rect x="{hx-110}" y="{hy-28}" width="96" height="62" rx="24" fill="#111"/><rect x="{hx+14}" y="{hy-28}" width="96" height="62" rx="24" fill="#111"/><path d="M{hx-14},{hy-6} h28" fill="none"/></g>')
    o.append(f'<path d="M{hx-90},{hy-14} l22,-8" stroke="#fff" stroke-width="7" opacity=".7" stroke-linecap="round"/>')
    o.append(f'<path d="M{hx-30},{hy+72} q30,-26 60,0 q-30,24 -60,0z" fill="#E0445E" stroke="{K}" stroke-width="7"/>')
    bx,by=hx+118,hy-105
    star="".join(f"{bx+math.cos(i*math.pi/8-math.pi/2)*(34 if i%2==0 else 27):.1f},{by+math.sin(i*math.pi/8-math.pi/2)*(34 if i%2==0 else 27):.1f} " for i in range(16))
    o.append(f'<polygon points="{star}" fill="#1D9BF0" stroke="{K}" stroke-width="6" stroke-linejoin="round"/><path d="M{bx-13},{by+1} l9,10 l18,-20" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(o)

CH=[("FÓSFORO",card_fosforo,"#FFE9D6"),("AZEITONA",card_azeitona,"#EEF3DC"),("AVÔ",card_avo,"#F3EADB"),("O BUFAS",card_bufas,"#EEF0D6"),
    ("PALITO IA",card_ia,"#E3EEF8"),("GAMER",card_gamer,"#EAE2F7"),("INFLUENCER",card_influ,"#FCE4EF")]
Wd,Hd=2400,1520
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Hd}" viewBox="0 0 {Wd} {Hd}">',defs(),'<defs><filter id="ringglow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',f'<rect width="{Wd}" height="{Hd}" fill="#F6F1E9"/>']
o.append(f'<text x="{Wd/2}" y="80" text-anchor="middle" font-family="Archivo Black" font-size="56" fill="{K}">PALITOONS — PERSONAGENS</text>')
for i,(n,fn,bg) in enumerate(CH):
    if i<4: x0=40+i*590; y0=120
    else: x0=40+295+(i-4)*590; y0=820
    o.append(f'<rect x="{x0}" y="{y0}" width="560" height="670" rx="30" fill="{bg}" stroke="#E2D8C8" stroke-width="4"/>')
    o.append(f'<ellipse cx="{x0+280}" cy="{y0+603}" rx="120" ry="16" fill="#000" opacity=".08"/>')
    o.append(fn(x0+280,y0+80))
    o.append(f'<text x="{x0+280}" y="{y0+652}" text-anchor="middle" font-family="Archivo Black" font-size="40" fill="{K}">{n}</text>')
o.append('</svg>'); open("chars.svg","w").write("\n".join(o))
