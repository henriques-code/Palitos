import math
K="#1E1A18"; OW=11
WOOD="#F2C98E"; WOODSH="#D9A15F"; WOODHI="#FBE3BA"
def defs():
    return f'''<defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2C9A0"/><stop offset="1" stop-color="#E3A982"/></linearGradient>
<linearGradient id="wall2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7C3B33"/><stop offset="1" stop-color="#5A2A27"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#9BE7FF" stop-opacity=".55"/><stop offset="1" stop-color="#9BE7FF" stop-opacity="0"/></radialGradient>
<radialGradient id="candle" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFD27A" stop-opacity=".6"/><stop offset="1" stop-color="#FFD27A" stop-opacity="0"/></radialGradient>
<filter id="tex"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" result="n"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".06"/></feComponentTransfer><feBlend in="SourceGraphic" mode="multiply"/></filter>
</defs>'''
def hatch(x,y,n=3,l=18,col="#00000022"):
    return "".join(f'<path d="M{x+i*9},{y+i*5} l{l*.6},{-l*.4}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>' for i in range(n))

def stick_neck(x,y,w,h):
    return (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="{w*.3}" fill="{WOOD}" stroke="{K}" stroke-width="{OW*.8}"/>'
            f'<rect x="{x-w/2+OW*.4}" y="{y+4}" width="{w*.3}" height="{h-8}" fill="{WOODSH}" opacity=".7"/>'
            f'<path d="M{x+w*.1},{y+h*.2} v{h*.5}" stroke="#B9874E" stroke-width="3" opacity=".7"/>')

def head(cx,cy,rx,ry,base=WOOD,shade=WOODSH,cid="h"):
    o=[f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath>',
       f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{base}"/>',
       f'<g clip-path="url(#{cid})"><ellipse cx="{cx+rx*.28}" cy="{cy-ry*.12}" rx="{rx*.95}" ry="{ry*1.02}" fill="none" stroke="{shade}" stroke-width="{rx*.38}"/>'
       f'<path d="M{cx-rx*.5},{cy+ry*.55} q{rx*.4},{ry*.18} {rx*.9},{ry*.02}" stroke="{shade}" stroke-width="5" fill="none" opacity=".5"/></g>',
       f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{K}" stroke-width="{OW}"/>']
    return "".join(o)

def eye(x,y,r,mood="tired",look=(0,0)):
    o=[f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.85}" fill="#fff" stroke="{K}" stroke-width="{OW*.7}"/>']
    if mood in("tired","sad"):
        o.append(f'<path d="M{x-r+4},{y-r*.1} Q{x},{y-r*.95} {x+r-4},{y-r*.1} Q{x},{y-r*.55} {x-r+4},{y-r*.1}Z" fill="#C9C1BB"/>')
        o.append(f'<path d="M{x-r*.75},{y+r*1.05} q{r*.75},{r*.35} {r*1.5},0 M{x-r*.55},{y+r*1.25} q{r*.55},{r*.25} {r*1.1},0" stroke="{WOODSH}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    if mood=="angry":
        o.append(f'<path d="M{x-r},{y-r*.55} L{x+r},{y-r*.05} L{x+r},{y-r*.9} L{x-r},{y-r*.9}Z" fill="{WOOD}"/>')
    o.append(f'<rect x="{x-4+look[0]}" y="{y-r*.22+look[1]}" width="9" height="{r*.45}" rx="4.5" fill="{K}"/>')
    return "".join(o)

def pal_closeup():
    W,H=1080,1920
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs()]
    o.append(f'<g filter="url(#tex)"><rect width="{W}" height="{H}" fill="url(#wall)"/>')
    # wall details
    o.append(f'<rect x="700" y="420" width="250" height="180" rx="6" fill="#E9B98F" stroke="{K}" stroke-width="7"/><path d="M730,560 l50,-70 l40,45 l30,-30 l70,55" stroke="#C98A5E" stroke-width="10" fill="none" stroke-linejoin="round"/><circle cx="890" cy="470" r="18" fill="#F7DFA5"/>')
    o.append(hatch(150,300)+hatch(860,700)+hatch(300,820,2))
    # dresser right
    o.append(f'<rect x="760" y="980" width="320" height="700" fill="#8C4A33" stroke="{K}" stroke-width="8"/>')
    for i in range(4): o.append(f'<path d="M760,{1150+i*170} H1080" stroke="{K}" stroke-width="6"/><circle cx="930" cy="{1065+i*170}" r="16" fill="#E8B84A" stroke="{K}" stroke-width="5"/>')
    o.append(f'<rect x="760" y="980" width="40" height="700" fill="#6E3826"/>')
    # chair back
    o.append(f'<path d="M-40,880 Q60,760 340,800 L360,1920 L-40,1920Z" fill="#3B2F3C" stroke="{K}" stroke-width="9"/>')
    # body
    o.append(f'<path d="M120,1920 Q110,1500 330,1400 Q520,1330 700,1400 Q840,1470 850,1920Z" fill="#F2B33D" stroke="{K}" stroke-width="{OW}"/>')
    o.append(f'<path d="M150,1920 Q150,1560 300,1460 Q240,1600 260,1920Z" fill="#D99422"/>')
    o.append(stick_neck(470,1250,70,170))
    # arm to laptop
    o.append(f'<path d="M260,1620 Q300,1780 520,1760" stroke="{K}" stroke-width="{OW}" fill="none" stroke-linecap="round"/>')
    # head
    cx,cy,rx,ry=480,880,400,360
    o.append(f'<path d="M{cx-60},{cy-ry+12} q-30,-120 70,-150 q-30,60 30,145Z" fill="#7A4A22" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>')
    o.append(head(cx,cy,rx,ry))
    # face
    o.append(eye(cx-140,cy-30,82,"tired")+eye(cx+150,cy-40,82,"tired"))
    o.append(f'<path d="M{cx-250},{cy-150} q60,-35 130,-20 l10,-22 l10,24 M{cx+80},{cy-170} q80,-20 150,15" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<path d="M{cx-235},{cy-30} q-14,10 -6,26 M{cx-250},{cy-35} q-14,14 -4,32" stroke="{K}" stroke-width="5" fill="none"/>')
    o.append(f'<path d="M{cx-20},{cy+80} l-18,70 l40,-5" stroke="{K}" stroke-width="8" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
    o.append(f'<path d="M{cx-60},{cy+200} q60,-25 120,0" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M{cx+260},{cy-210} q14,-30 4,-60 q22,30 6,62Z" fill="#9FD8FF" stroke="{K}" stroke-width="5"/>')
    # laptop (back view) foreground
    o.append(f'<ellipse cx="760" cy="1450" rx="380" ry="260" fill="url(#glow)"/>')
    o.append(f'<path d="M500,1360 L1060,1360 L1000,1920 L420,1920Z" fill="#3F3A4D" stroke="{K}" stroke-width="{OW}" stroke-linejoin="round"/>')
    o.append(f'<path d="M520,1380 L1040,1380" stroke="#5E5872" stroke-width="10"/><rect x="690" y="1700" width="150" height="40" rx="8" fill="#2F2B3A"/>'+hatch(560,1500,3,22,"#ffffff22")+hatch(900,1600,2,22,"#ffffff22"))
    # caption
    o.append(f'<rect x="80" y="110" width="920" height="170" rx="28" fill="#fff" stroke="{K}" stroke-width="7"/>')
    o.append(f'<text x="540" y="182" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="50" fill="{K}">Loading my homework</text><text x="540" y="245" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="50" fill="{K}">for 3 hours straight…</text>')
    o.append('</g></svg>'); return "\n".join(o)

def cafe():
    W,H=1080,1920
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs()]
    o.append(f'<g filter="url(#tex)"><rect width="{W}" height="{H}" fill="url(#wall2)"/>')
    for wx in (90,640):
        o.append(f'<rect x="{wx}" y="200" width="350" height="560" fill="#27304F" stroke="{K}" stroke-width="9"/><path d="M{wx+175},200 V760 M{wx},{480} H{wx+350}" stroke="{K}" stroke-width="8"/><path d="M{wx+30},240 l60,90 M{wx+220},520 l50,80" stroke="#ffffff22" stroke-width="10"/>')
    o.append(f'<rect x="0" y="1180" width="{W}" height="740" fill="#B8714E"/><path d="M0,1180 H{W}" stroke="{K}" stroke-width="8"/>')
    for i in range(6): o.append(f'<path d="M{i*220-100},1920 L{i*220+60},1180" stroke="#9B5B3E" stroke-width="5"/>')
    # Avó (left) head+body
    ax=300
    o.append(f'<path d="M110,1500 Q120,1180 300,1150 Q480,1180 490,1500Z" fill="#9B59B6" stroke="{K}" stroke-width="{OW}"/><path d="M130,1500 Q140,1250 230,1180 Q190,1320 200,1500Z" fill="#7B3F98"/>')
    o.append(stick_neck(ax,1030,46,140))
    o.append(f'<circle cx="{ax}" cy="660" r="70" fill="#DADADA" stroke="{K}" stroke-width="9"/>')
    o.append(head(ax,860,220,200,"#F7DDB8","#E2B985","ha"))
    o.append(f'<path d="M{ax-215},{830} Q{ax-200},{650} {ax},{652} Q{ax+200},{650} {ax+215},{830} Q{ax+120},{740} {ax},{745} Q{ax-120},{740} {ax-215},{830}Z" fill="#E9E9E9" stroke="{K}" stroke-width="9"/>')
    for ex in (ax-80,ax+80):
        o.append(f'<circle cx="{ex}" cy="860" r="52" fill="#fff" stroke="{K}" stroke-width="8"/><path d="M{ex-25},862 q25,-28 50,0" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M{ax-28},860 h56" stroke="{K}" stroke-width="7"/><path d="M{ax-60},960 q60,55 120,0 z" fill="#8E2F2F" stroke="{K}" stroke-width="8"/><ellipse cx="{ax-140}" cy="940" rx="28" ry="15" fill="#F29A8E" opacity=".7"/><ellipse cx="{ax+140}" cy="940" rx="28" ry="15" fill="#F29A8E" opacity=".7"/>')
    # Pal (right) angry
    px=790
    o.append(f'<path d="M600,1560 Q610,1260 790,1230 Q970,1260 990,1560Z" fill="#F2B33D" stroke="{K}" stroke-width="{OW}"/><path d="M620,1560 Q630,1330 720,1260 Q680,1400 690,1560Z" fill="#D99422"/>')
    o.append(stick_neck(px,1110,46,140))
    o.append(f'<path d="M{px-40},{720} q-24,-90 54,-112 q-24,46 22,108Z" fill="#7A4A22" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(head(px,930,240,215,cid="hp"))
    o.append(f'<path d="M{px-140},880 q40,22 80,10 M{px+60},890 q40,10 80,-12" stroke="{K}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M{px-150},830 l90,30 M{px+150},830 l-90,30" stroke="{K}" stroke-width="12" stroke-linecap="round"/>')
    o.append(f'<path d="M{px-90},990 Q{px},950 {px+90},990 Q{px+70},1060 {px},1060 Q{px-70},1060 {px-90},990Z" fill="#5A1E1E" stroke="{K}" stroke-width="9"/><path d="M{px-50},1035 q50,-28 100,0 q-50,22 -100,0" fill="#E2483E"/>')
    o.append(f'<path d="M{px+230},800 l30,-20 M{px+240},840 l36,-6" stroke="{K}" stroke-width="7" stroke-linecap="round"/>')
    # table
    o.append(f'<ellipse cx="540" cy="1430" rx="470" ry="90" fill="#5B1F33" stroke="{K}" stroke-width="{OW}"/><path d="M70,1430 L120,1920 L960,1920 L1010,1430" fill="#4A1829" stroke="{K}" stroke-width="{OW}"/>')
    o.append(f'<ellipse cx="540" cy="1300" rx="160" ry="120" fill="url(#candle)"/><rect x="510" y="1300" width="60" height="110" rx="8" fill="#F2B56B" stroke="{K}" stroke-width="7"/><path d="M540,1300 q-22,-40 0,-75 q22,35 0,75Z" fill="#FFC93C" stroke="{K}" stroke-width="5"/>')
    # wifi router on table with spinner bubble
    o.append(f'<rect x="200" y="1360" width="180" height="60" rx="12" fill="#ECECEC" stroke="{K}" stroke-width="7"/><path d="M240,1360 v-60 M340,1360 v-60" stroke="{K}" stroke-width="7" stroke-linecap="round"/><circle cx="235" cy="1390" r="7" fill="#4CD964"/><circle cx="262" cy="1390" r="7" fill="#4CD964"/>')
    o.append(f'<rect x="690" y="1340" width="110" height="75" rx="10" fill="#333" stroke="{K}" stroke-width="7"/>')
    sp="".join(f'<path d="M{745+math.cos(i*math.pi/4)*14:.0f},{1377+math.sin(i*math.pi/4)*14:.0f} L{745+math.cos(i*math.pi/4)*26:.0f},{1377+math.sin(i*math.pi/4)*26:.0f}" stroke="#fff" stroke-opacity="{0.15+0.85*i/7:.2f}" stroke-width="6" stroke-linecap="round"/>' for i in range(8))
    o.append(sp)
    o.append(f'<rect x="80" y="110" width="920" height="170" rx="28" fill="#fff" stroke="{K}" stroke-width="7"/>')
    o.append(f'<text x="540" y="182" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="50" fill="{K}">Grandma got 5G.</text><text x="540" y="245" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="50" fill="{K}">I got… whatever this is.</text>')
    o.append('</g></svg>'); return "\n".join(o)

open("prem1.svg","w").write(pal_closeup()); open("prem2.svg","w").write(cafe())
