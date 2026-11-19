import math, os, sys, subprocess, random
from premium import defs, head, stick_neck, hatch, K, OW, WOOD, WOODSH
FPS=30; DUR=13.0; W,H=1080,1920
def cl(v,a=0,b=1): return max(a,min(b,v))
def sm(a,b,t): k=cl((t-a)/(b-a)); return k*k*(3-2*k)
def lerp(a,b,k): return a+(b-a)*k

def eye(x,y,r,open_=1,lid=0,pup=(0,0),ps=1,cid="e"):
    o=[]; ry=r*.85*max(open_,0.0)
    if open_<0.12:
        return f'<path d="M{x-r},{y} q{r},{r*.25} {2*r},0" stroke="{K}" stroke-width="{OW*.75}" fill="none" stroke-linecap="round"/>'
    o.append(f'<clipPath id="{cid}"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry}"/></clipPath>')
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry}" fill="#fff"/>')
    o.append(f'<g clip-path="url(#{cid})"><rect x="{x-6+pup[0]}" y="{y-r*.22*ps+pup[1]}" width="{11*ps}" height="{r*.45*ps}" rx="5" fill="{K}"/>')
    if lid>0: o.append(f'<rect x="{x-r}" y="{y-ry}" width="{2*r}" height="{2*ry*lid*.55}" fill="#C9C1BB"/><path d="M{x-r},{y-ry+2*ry*lid*.55} h{2*r}" stroke="{K}" stroke-width="5"/>')
    o.append('</g>')
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry}" fill="none" stroke="{K}" stroke-width="{OW*.7}"/>')
    return "".join(o)

def pal_face(cx,cy,s,p,tag):
    """p: open, lid, pup, ps, brow_lift, brow_angry, twitch, mouth, mopen, bags, sweat(0-1), blush"""
    o=[]; E=[(-140,-30),(150,-40)]; r=82*s
    for i,(dx,dy) in enumerate(E):
        ex,ey=cx+dx*s,cy+dy*s
        op=p.get("open",1)*(p.get("twitch_eye",1) if i==0 else 1)
        o.append(eye(ex,ey,r,op,p.get("lid",0),(p.get("pup",(0,0))[0]*s,p.get("pup",(0,0))[1]*s),p.get("ps",1),f"{tag}e{i}"))
        if p.get("bags",0)>0:
            o.append(f'<path d="M{ex-r*.75},{ey+r*1.05} q{r*.75},{r*.35} {r*1.5},0 M{ex-r*.55},{ey+r*1.25} q{r*.55},{r*.25} {r*1.1},0" stroke="{WOODSH}" stroke-width="{4*s}" fill="none" stroke-linecap="round" opacity="{p["bags"]}"/>')
        # brow
        lift=p.get("brow_lift",0)*s; ang=p.get("brow_angry",0); sgn=1 if i==0 else -1
        bx0,bx1=ex-95*s,ex+75*s
        if i==1: bx0,bx1=ex-75*s,ex+95*s
        by=ey-115*s-lift
        inner_y=by+ang*55*s; outer_y=by-ang*15*s
        y0,y1=(outer_y,inner_y) if i==0 else (inner_y,outer_y)
        tw=p.get("twitch",0)*(1 if i==1 else 0)
        mx=(bx0+bx1)/2; my=(y0+y1)/2-18*s*(1-ang)
        if tw>0:
            j=random.Random(int(p.get("t",0)*30)).uniform(-1,1)*tw
            o.append(f'<path d="M{bx0},{y0} L{mx-20*s},{my} L{mx},{my-25*s+j*20*s} L{mx+15*s},{my+5*s} L{bx1},{y1}" stroke="{K}" stroke-width="{10*s}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            o.append(f'<path d="M{bx0},{y0} Q{mx},{my} {bx1},{y1}" stroke="{K}" stroke-width="{10*s}" fill="none" stroke-linecap="round"/>')
    # nose
    o.append(f'<path d="M{cx-20*s},{cy+80*s} l{-18*s},{70*s} l{40*s},{-5*s}" stroke="{K}" stroke-width="{8*s}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
    m=p.get("mouth","flat"); mo=p.get("mopen",0); mx,my=cx,cy+205*s
    if m=="flat": o.append(f'<path d="M{mx-60*s},{my} q{60*s},{-20*s} {120*s},0" stroke="{K}" stroke-width="{9*s}" fill="none" stroke-linecap="round"/>')
    elif m=="smile": o.append(f'<path d="M{mx-70*s},{my-10*s} q{70*s},{45*s} {140*s},0" stroke="{K}" stroke-width="{9*s}" fill="none" stroke-linecap="round"/>')
    elif m=="frown": o.append(f'<path d="M{mx-60*s},{my+10*s} q{60*s},{-40*s} {120*s},0" stroke="{K}" stroke-width="{9*s}" fill="none" stroke-linecap="round"/>')
    elif m=="scream":
        w_=(70+60*mo)*s; h_=(30+110*mo)*s
        o.append(f'<ellipse cx="{mx}" cy="{my+h_*.3}" rx="{w_}" ry="{h_}" fill="#5A1E1E" stroke="{K}" stroke-width="{9*s}"/>')
        o.append(f'<ellipse cx="{mx}" cy="{my+h_*.85}" rx="{w_*.6}" ry="{h_*.35}" fill="#E2483E"/>')
        o.append(f'<path d="M{mx-w_*.7},{my-h_*.45} h{w_*1.4}" stroke="#fff" stroke-width="{14*s}" stroke-linecap="round" opacity=".9"/>')
    sw=p.get("sweat",0)
    if sw>0:
        sx,sy=cx+265*s,cy-200*s+sw*120*s
        o.append(f'<path d="M{sx},{sy} q{16*s},{-30*s} {4*s},{-62*s} q{24*s},{32*s} {8*s},{64*s}Z" fill="#9FD8FF" stroke="{K}" stroke-width="{5*s}"/>')
    if p.get("anger_marks",0):
        o.append(f'<path d="M{cx+300*s},{cy-210*s} l{40*s},{-26*s} M{cx+315*s},{cy-160*s} l{48*s},{-8*s} M{cx-300*s},{cy-210*s} l{-40*s},{-26*s}" stroke="{K}" stroke-width="{8*s}" stroke-linecap="round"/>')
    return "".join(o)

def spinner(cx,cy,r,t,col="#fff",w=10):
    rot=int(t*12)%8
    return f'<g transform="rotate({rot*45} {cx} {cy})">'+"".join(f'<path d="M{cx+math.cos(i*math.pi/4)*r*.55:.1f},{cy+math.sin(i*math.pi/4)*r*.55:.1f} L{cx+math.cos(i*math.pi/4)*r:.1f},{cy+math.sin(i*math.pi/4)*r:.1f}" stroke="{col}" stroke-opacity="{0.15+0.85*i/7:.2f}" stroke-width="{w}" stroke-linecap="round"/>' for i in range(8))+'</g>'

def caption(l1,l2,alpha=1):
    return (f'<g opacity="{alpha}"><rect x="80" y="110" width="920" height="170" rx="28" fill="#fff" stroke="{K}" stroke-width="7"/>'
            f'<text x="540" y="182" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="50" fill="{K}">{l1}</text>'
            f'<text x="540" y="245" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="50" fill="{K}">{l2}</text></g>')

def sceneA(t):
    o=[]
    # params timeline
    breathe=math.sin(t*2.2)*6
    blink=1-(0.95 if (0.95<t<1.07 or 5.0<t<5.1) else 0)
    p=dict(t=t,open=blink,lid=lerp(0.35,0.55,sm(1.5,2.5,t)),pup=(0,lerp(0,22,sm(1.5,2.3,t))),bags=1,mouth="flat",brow_lift=0,brow_angry=0)
    if 2.5<t<3.6:
        p["twitch"]=1; p["twitch_eye"]=1-0.45*abs(math.sin(t*40)); p["sweat"]=sm(2.6,3.5,t); p["mouth"]="frown"
    shock=sm(3.6,3.75,t)
    if t>=3.6:
        p.update(lid=lerp(p["lid"],0,shock),ps=lerp(1,0.55,shock),brow_lift=lerp(0,45,shock),pup=(0,0),mouth="frown",sweat=1)
    if t>=4.6:
        k=sm(4.6,4.8,t); p.update(brow_lift=lerp(45,-10,k),brow_angry=k,mouth="scream",mopen=k*(0.85+0.15*math.sin(t*30)),ps=0.6,anger_marks=1,sweat=0)
        if t>5.0 and t<5.1: p["open"]=0.05
    # camera
    zoom=lerp(1.0,1.12,sm(0,3.6,t)); zoom=lerp(zoom,1.22,sm(3.6,3.7,t))
    sx=sy=0
    if t>4.6: sx=random.Random(int(t*30)).uniform(-14,14); sy=random.Random(int(t*30)+9).uniform(-14,14)
    fx,fy=480,900
    o.append(f'<g transform="translate({fx+sx},{fy+sy}) scale({zoom}) translate({-fx},{-fy})">')
    o.append(f'<rect x="-200" y="-200" width="{W+400}" height="{H+400}" fill="url(#wall)"/>')
    o.append(f'<rect x="700" y="420" width="250" height="180" rx="6" fill="#E9B98F" stroke="{K}" stroke-width="7"/><path d="M730,560 l50,-70 l40,45 l30,-30 l70,55" stroke="#C98A5E" stroke-width="10" fill="none" stroke-linejoin="round"/><circle cx="890" cy="470" r="18" fill="#F7DFA5"/>')
    o.append(hatch(150,300)+hatch(860,700)+hatch(300,820,2))
    o.append(f'<rect x="760" y="980" width="320" height="700" fill="#8C4A33" stroke="{K}" stroke-width="8"/>')
    for i in range(4): o.append(f'<path d="M760,{1150+i*170} H1080" stroke="{K}" stroke-width="6"/><circle cx="930" cy="{1065+i*170}" r="16" fill="#E8B84A" stroke="{K}" stroke-width="5"/>')
    o.append(f'<path d="M-40,880 Q60,760 340,800 L360,2100 L-40,2100Z" fill="#3B2F3C" stroke="{K}" stroke-width="9"/>')
    o.append(f'<g transform="translate(0,{breathe*.5})"><path d="M120,2100 Q110,1500 330,1400 Q520,1330 700,1400 Q840,1470 850,2100Z" fill="#F2B33D" stroke="{K}" stroke-width="{OW}"/><path d="M150,2100 Q150,1560 300,1460 Q240,1600 260,2100Z" fill="#D99422"/>')
    o.append(stick_neck(470,1250,70,170))
    arm_y=0 if t<4.6 else math.sin(t*50)*25
    o.append(f'<path d="M260,1620 Q300,1780 520,{1760+arm_y}" stroke="{K}" stroke-width="{OW}" fill="none" stroke-linecap="round"/></g>')
    hx,hy=480,880+breathe; tilt=0 if t<4.6 else math.sin(t*28)*3
    o.append(f'<g transform="rotate({tilt} {hx} {hy+300})">')
    o.append(f'<path d="M{hx-60},{hy-348} q-30,-120 70,-150 q-30,60 30,145Z" fill="#7A4A22" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>')
    o.append(head(hx,hy,400,360,cid="hA")); o.append(pal_face(hx,hy,1,p,"A")); o.append('</g>')
    # laptop + status bubble
    glow=0.75+0.25*math.sin(t*6)
    o.append(f'<ellipse cx="760" cy="1450" rx="380" ry="260" fill="url(#glow)" opacity="{glow}"/>')
    o.append(f'<path d="M500,1360 L1060,1360 L1000,2100 L420,2100Z" fill="#3F3A4D" stroke="{K}" stroke-width="{OW}" stroke-linejoin="round"/><path d="M520,1380 L1040,1380" stroke="#5E5872" stroke-width="10"/>')
    o.append('</g>')
    # status pill (screen-space)
    if t<3.6: status=("#333","",True)
    elif t<4.1: status=("#333","99%",False)
    elif t<4.6: status=("#333","98%",False)
    else: status=("#D93B30","ERROR",False)
    bx,by=760,1250
    o.append(f'<rect x="{bx-120}" y="{by-55}" width="240" height="110" rx="55" fill="{status[0]}" stroke="{K}" stroke-width="7"/>')
    if status[2]: o.append(spinner(bx,by,38,t))
    else: o.append(f'<text x="{bx}" y="{by+18}" text-anchor="middle" font-family="Archivo Black" font-size="50" fill="#fff">{status[1]}</text>')
    if t<4.6: o.append(caption("Loading my homework","for 3 hours straight…"))
    else: o.append(caption("…and it just went","BACKWARDS."))
    return "".join(o)

def sceneB(t):
    u=t-6.3; o=[]
    shake=(random.Random(int(t*30)).uniform(-12,12),random.Random(int(t*30)+5).uniform(-12,12)) if u>4.2 and u<5.8 else (0,0)
    zoom=lerp(1.0,1.08,sm(4.0,4.3,u))
    o.append(f'<g transform="translate({790+shake[0]},{950+shake[1]}) scale({zoom}) translate(-790,-950)">')
    o.append(f'<rect x="-100" y="-100" width="{W+200}" height="{H+200}" fill="url(#wall2)"/>')
    for wx in (90,640):
        o.append(f'<rect x="{wx}" y="200" width="350" height="560" fill="#27304F" stroke="{K}" stroke-width="9"/><path d="M{wx+175},200 V760 M{wx},480 H{wx+350}" stroke="{K}" stroke-width="8"/><path d="M{wx+30},240 l60,90 M{wx+220},520 l50,80" stroke="#ffffff22" stroke-width="10"/>')
    o.append(f'<rect x="-100" y="1180" width="{W+200}" height="840" fill="#B8714E"/><path d="M-100,1180 H{W+100}" stroke="{K}" stroke-width="8"/>')
    for i in range(6): o.append(f'<path d="M{i*220-100},2000 L{i*220+60},1180" stroke="#9B5B3E" stroke-width="5"/>')
    # Avó bouncing laugh
    ax=300; bob=abs(math.sin(u*7))*-22
    o.append(f'<g transform="translate(0,{bob})">')
    o.append(f'<path d="M110,1500 Q120,1180 300,1150 Q480,1180 490,1500Z" fill="#9B59B6" stroke="{K}" stroke-width="{OW}"/><path d="M130,1500 Q140,1250 230,1180 Q190,1320 200,1500Z" fill="#7B3F98"/>')
    o.append(stick_neck(ax,1030,46,140)+f'<circle cx="{ax}" cy="660" r="70" fill="#DADADA" stroke="{K}" stroke-width="9"/>')
    o.append(head(ax,860,220,200,"#F7DDB8","#E2B985","hB1"))
    o.append(f'<path d="M{ax-215},830 Q{ax-200},650 {ax},652 Q{ax+200},650 {ax+215},830 Q{ax+120},740 {ax},745 Q{ax-120},740 {ax-215},830Z" fill="#E9E9E9" stroke="{K}" stroke-width="9"/>')
    for ex in (ax-80,ax+80): o.append(f'<circle cx="{ex}" cy="860" r="52" fill="#fff" stroke="{K}" stroke-width="8"/><path d="M{ex-25},862 q25,-28 50,0" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    mo=0.6+0.4*abs(math.sin(u*9))
    o.append(f'<path d="M{ax-28},860 h56" stroke="{K}" stroke-width="7"/><path d="M{ax-60},950 q60,{50+40*mo} 120,0 z" fill="#8E2F2F" stroke="{K}" stroke-width="8"/><ellipse cx="{ax-140}" cy="940" rx="28" ry="15" fill="#F29A8E" opacity=".7"/><ellipse cx="{ax+140}" cy="940" rx="28" ry="15" fill="#F29A8E" opacity=".7"/>')
    if int(u*4)%2==0: o.append(f'<text x="{ax+150}" y="700" font-family="Archivo Black" font-size="50" fill="#FFD27A" transform="rotate(12 {ax+150} 700)">HA!</text>')
    o.append('</g>')
    # Pal
    px,py=790,930
    p=dict(t=t,open=1,lid=0.1,pup=(0,30),mouth="smile",bags=0.5)
    if 1.0<u<1.1 or 3.3<u<3.4: p["open"]=0.05
    if u>2.2: k=sm(2.2,2.6,u); p.update(pup=(lerp(0,-55,k),lerp(30,10,k)),mouth="flat",brow_angry=k*0.5,lid=lerp(0.1,0.45,k))
    if u>4.2: k=sm(4.2,4.35,u); p.update(open=0.05,brow_angry=1,brow_lift=-10,mouth="scream",mopen=0.8+0.2*math.sin(u*35),anger_marks=1,lid=0)
    ps_=0.6; headshake=math.sin(u*45)*6 if u>4.2 else 0
    o.append(f'<path d="M600,1560 Q610,1260 790,1230 Q970,1260 990,1560Z" fill="#F2B33D" stroke="{K}" stroke-width="{OW}"/><path d="M620,1560 Q630,1330 720,1260 Q680,1400 690,1560Z" fill="#D99422"/>')
    o.append(stick_neck(px,1110,46,140))
    o.append(f'<g transform="rotate({headshake} {px} {py+200})">')
    o.append(f'<path d="M{px-40},720 q-24,-90 54,-112 q-24,46 22,108Z" fill="#7A4A22" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(head(px,py,240,215,cid="hB2")); o.append(pal_face(px,py,0.6,p,"B")); o.append('</g>')
    # table
    o.append(f'<ellipse cx="540" cy="1430" rx="470" ry="90" fill="#5B1F33" stroke="{K}" stroke-width="{OW}"/><path d="M70,1430 L120,2000 L960,2000 L1010,1430" fill="#4A1829" stroke="{K}" stroke-width="{OW}"/>')
    fl=1+0.08*math.sin(u*13)
    o.append(f'<ellipse cx="540" cy="1300" rx="{160*fl}" ry="{120*fl}" fill="url(#candle)"/><rect x="510" y="1300" width="60" height="110" rx="8" fill="#F2B56B" stroke="{K}" stroke-width="7"/><path d="M540,1300 q{-22*fl},-40 0,{-75*fl} q{22*fl},35 0,{75*fl}Z" fill="#FFC93C" stroke="{K}" stroke-width="5"/>')
    leds="".join(f'<circle cx="{235+i*27}" cy="1390" r="7" fill="{"#4CD964" if (int(u*8)+i)%2 else "#2a7a3a"}"/>' for i in range(4))
    o.append(f'<rect x="200" y="1360" width="180" height="60" rx="12" fill="#ECECEC" stroke="{K}" stroke-width="7"/><path d="M240,1360 v-60 M340,1360 v-60" stroke="{K}" stroke-width="7" stroke-linecap="round"/>{leds}')
    o.append(f'<rect x="690" y="1340" width="110" height="75" rx="10" fill="#333" stroke="{K}" stroke-width="7"/>'+spinner(745,1377,26,t,"#fff",6))
    o.append('</g>')
    if u<2.6: o.append(caption("Grandma got 5G.",""))
    else: o.append(caption("Grandma got 5G.","I got… whatever this is."))
    return "".join(o)

def frame(f):
    t=f/FPS
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs()]
    o.append(sceneA(t) if t<6.3 else sceneB(t))
    if 6.15<t<6.5: o.append(f'<rect width="{W}" height="{H}" fill="#fff" opacity="{1-abs(t-6.3)/0.2:.2f}"/>')
    if t>12.0:
        a=sm(12.0,12.4,t)
        o.append(f'<rect width="{W}" height="{H}" fill="#FFC93C" opacity="{a}"/><g opacity="{a}"><text x="540" y="930" text-anchor="middle" font-family="Archivo Black" font-size="130" fill="{K}">PALITOONS</text>'
                 f'<rect x="330" y="1010" width="420" height="100" rx="50" fill="#E2483E" stroke="{K}" stroke-width="6"/><text x="540" y="1078" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="46" fill="#fff">SUBSCRIBE</text></g>')
    o.append('</svg>'); return "\n".join(o)

if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2]); os.makedirs("frames2",exist_ok=True)
    for f in range(a,b):
        open(f"frames2/f{f:04d}.svg","w").write(frame(f))
        subprocess.run(["rsvg-convert",f"frames2/f{f:04d}.svg","-o",f"frames2/f{f:04d}.png"],check=True); os.remove(f"frames2/f{f:04d}.svg")
