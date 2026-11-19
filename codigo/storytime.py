INK="#222"; LW=4
def char(x,y,s=1,skin="#F6DDB4",shirt="#F2B33D",hair=None,mood="smirk",arms="down",glasses=False,extra="",legs=True,headcol=None):
    """x,y = feet center. Big-head storytime proportions."""
    hr=62*s; body_h=78*s; leg=46*s
    feet=y; hip=y-leg; sh=hip-body_h; hy=sh-hr*0.92
    o=[]
    lw=LW*s
    # legs
    for dx in (-14*s,14*s):
        o.append(f'<path d="M{x+dx},{hip-4*s} L{x+dx*1.15},{feet-6*s}" stroke="{INK}" stroke-width="{5*s}" stroke-linecap="round"/>')
        o.append(f'<ellipse cx="{x+dx*1.15+ (4*s if dx>0 else -4*s)}" cy="{feet-4*s}" rx="{12*s}" ry="{6*s}" fill="{INK}"/>')
    # arms
    A={"down":[(-34,22,-46,70),(34,22,46,70)],"wave":[(-34,22,-46,70),(34,22,70,-30)],
       "phone":[(-34,22,-14,52),(34,22,14,52)],"hips":[(-34,22,-60,45),(34,22,60,45)],"up":[(-34,22,-62,-35),(34,22,62,-35)]}[arms]
    for (sx,sy,ex,ey) in A:
        o.append(f'<path d="M{x+sx*s},{sh+sy*s} L{x+ex*s},{sh+ey*s}" stroke="{INK}" stroke-width="{5*s}" stroke-linecap="round"/>')
        o.append(f'<circle cx="{x+ex*s}" cy="{sh+ey*s}" r="{7*s}" fill="{skin}" stroke="{INK}" stroke-width="{3*s}"/>')
    # body (shirt)
    o.append(f'<path d="M{x-30*s},{sh+6*s} Q{x},{sh-8*s} {x+30*s},{sh+6*s} L{x+38*s},{hip} Q{x},{hip+8*s} {x-38*s},{hip} Z" fill="{shirt}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>')
    # neck stick
    o.append(f'<rect x="{x-5*s}" y="{sh-14*s}" width="{10*s}" height="{20*s}" fill="#D9A866" stroke="{INK}" stroke-width="{3*s}"/>')
    # head
    o.append(f'<circle cx="{x}" cy="{hy}" r="{hr}" fill="{headcol or skin}" stroke="{INK}" stroke-width="{lw}"/>')
    if hair: o.append(hair(x,hy,hr,s))
    ex=hr*.34; ey=hy-hr*.02
    o.append(f'<circle cx="{x-ex}" cy="{ey}" r="{5.5*s}" fill="{INK}"/><circle cx="{x+ex}" cy="{ey}" r="{5.5*s}" fill="{INK}"/>')
    if glasses: o.append(f'<g fill="none" stroke="{INK}" stroke-width="{3*s}"><circle cx="{x-ex}" cy="{ey}" r="{15*s}"/><circle cx="{x+ex}" cy="{ey}" r="{15*s}"/><path d="M{x-ex+15*s},{ey} H{x+ex-15*s}"/></g>')
    B={"smirk":f'M{x-ex-10*s},{ey-20*s} q10,-7 20,-2 M{x+ex-10*s},{ey-24*s} q10,-3 20,3',
       "happy":f'M{x-ex-10*s},{ey-20*s} q10,-8 20,0 M{x+ex-10*s},{ey-20*s} q10,-8 20,0',
       "angry":f'M{x-ex-12*s},{ey-24*s} l22,8 M{x+ex+12*s},{ey-24*s} l-22,8',
       "shock":f'M{x-ex-10*s},{ey-26*s} q10,-8 20,0 M{x+ex-10*s},{ey-26*s} q10,-8 20,0',
       "flat":f'M{x-ex-10*s},{ey-18*s} h20 M{x+ex-10*s},{ey-18*s} h20'}[mood]
    o.append(f'<path d="{B}" stroke="{INK}" stroke-width="{3.5*s}" fill="none" stroke-linecap="round"/>')
    M={"smirk":f'<path d="M{x-16*s},{hy+hr*.38} q{18*s},{12*s} {32*s},{-6*s}" stroke="{INK}" stroke-width="{3.5*s}" fill="none" stroke-linecap="round"/>',
       "happy":f'<path d="M{x-16*s},{hy+hr*.32} q{16*s},{22*s} {32*s},0 z" fill="#7A2E2E" stroke="{INK}" stroke-width="{3*s}"/>',
       "angry":f'<path d="M{x-14*s},{hy+hr*.45} q{14*s},{-10*s} {28*s},0" stroke="{INK}" stroke-width="{3.5*s}" fill="none" stroke-linecap="round"/>',
       "shock":f'<ellipse cx="{x}" cy="{hy+hr*.42}" rx="{8*s}" ry="{11*s}" fill="#7A2E2E" stroke="{INK}" stroke-width="{3*s}"/>',
       "flat":f'<path d="M{x-12*s},{hy+hr*.42} h{24*s}" stroke="{INK}" stroke-width="{3.5*s}" stroke-linecap="round"/>'}[mood]
    o.append(M); o.append(extra)
    return "".join(o)
def tuft(x,y,r,s): return f'<path d="M{x-8*s},{y-r+2*s} q{-6*s},{-26*s} {16*s},{-34*s} q{-8*s},{14*s} {2*s},{32*s} z" fill="#7A4A22" stroke="{INK}" stroke-width="{3*s}" stroke-linejoin="round"/>'
def beanie(x,y,r,s): return (f'<path d="M{x-r},{y-r*.25} Q{x-r},{y-r*1.25} {x},{y-r*1.22} Q{x+r},{y-r*1.25} {x+r},{y-r*.25} Z" fill="#3A7BD5" stroke="{INK}" stroke-width="{4*s}"/>'
                             f'<rect x="{x-r*1.04}" y="{y-r*.42}" width="{r*2.08}" height="{r*.26}" rx="{r*.1}" fill="#2A5DA6" stroke="{INK}" stroke-width="{3*s}"/><circle cx="{x}" cy="{y-r*1.28}" r="{r*.17}" fill="#fff" stroke="{INK}" stroke-width="{3*s}"/>')
def bun(x,y,r,s): return (f'<circle cx="{x}" cy="{y-r*1.02}" r="{r*.36}" fill="#D6D6D6" stroke="{INK}" stroke-width="{3.5*s}"/>'
                          f'<path d="M{x-r*.98},{y-r*.05} Q{x-r*.9},{y-r*1.02} {x},{y-r*1.0} Q{x+r*.9},{y-r*1.02} {x+r*.98},{y-r*.05} Q{x+r*.5},{y-r*.6} {x},{y-r*.6} Q{x-r*.5},{y-r*.6} {x-r*.98},{y-r*.05}Z" fill="#E4E4E4" stroke="{INK}" stroke-width="{3.5*s}"/>')
def smoke(x,y,r,s): return f'<path d="M{x+6*s},{y-r-8*s} q{14*s},{-16*s} 0,{-32*s} q{-14*s},{-16*s} {2*s},{-32*s}" stroke="#9a9a9a" stroke-width="{5*s}" fill="none" stroke-linecap="round" opacity=".8"/>'
def phone(x,y,s):
    return f'<rect x="{x-16*s}" y="{y}" width="{32*s}" height="{52*s}" rx="{6*s}" fill="#333" stroke="{INK}" stroke-width="{3*s}"/><rect x="{x-12*s}" y="{y+5*s}" width="{24*s}" height="{38*s}" fill="#9FE3FF"/>'

# ---- CAST SHEET (left) + SHORT FRAME (right) ----
o=['<svg xmlns="http://www.w3.org/2000/svg" width="2200" height="1240" viewBox="0 0 2200 1240">','<rect width="2200" height="1240" fill="#F3EEE6"/>']
o.append(f'<text x="560" y="90" text-anchor="middle" font-family="Archivo Black" font-size="50" fill="{INK}">ESTILO "STORYTIME"</text>')
o.append(f'<text x="560" y="135" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="24" fill="#6a5a4a">cabeça grande · traço fino · cores lisas · pescoço de palito</text>')
cards=[("PAL",dict(shirt="#F2B33D",hair=tuft,mood="smirk",arms="wave")),
       ("TONI",dict(shirt="#5DBB63",hair=beanie,mood="happy",arms="hips")),
       ("AVÓ PALMIRA",dict(shirt="#9B59B6",hair=bun,mood="happy",glasses=True,skin="#F8E2C6")),
       ("FÓSFORO",dict(shirt="#2B2B2B",hair=smoke,mood="angry",headcol="#E8473B",arms="hips"))]
for i,(n,kw) in enumerate(cards):
    col,row=i%2,i//2; x0=70+col*500; y0=180+row*520
    o.append(f'<rect x="{x0}" y="{y0}" width="470" height="490" rx="26" fill="#fff" stroke="#E2D8C8" stroke-width="3"/>')
    o.append(f'<ellipse cx="{x0+235}" cy="{y0+395}" rx="90" ry="12" fill="#000" opacity=".07"/>')
    o.append(char(x0+235,y0+398,1.25,**kw))
    o.append(f'<text x="{x0+235}" y="{y0+455}" text-anchor="middle" font-family="Archivo Black" font-size="34" fill="{INK}">{n}</text>')
# short frame
fx,fy,fw,fh=1240,60,630,1120
sc=fw/1080
o.append(f'<g transform="translate({fx},{fy}) scale({sc})">')
o.append('<clipPath id="fr"><rect width="1080" height="1920" rx="40"/></clipPath><g clip-path="url(#fr)">')
o.append('<rect width="1080" height="1920" fill="#FCE9C8"/>')
o.append('<rect y="1300" width="1080" height="620" fill="#E6C99B"/><path d="M0,1300 H1080" stroke="#222" stroke-width="5"/>')
o.append('<rect x="640" y="520" width="300" height="240" rx="10" fill="#BFE6FF" stroke="#222" stroke-width="5"/><path d="M790,520 V760 M640,640 H940" stroke="#222" stroke-width="5"/>')
o.append('<rect x="80" y="760" width="220" height="540" rx="18" fill="#EDEDED" stroke="#222" stroke-width="5"/><path d="M80,960 H300" stroke="#222" stroke-width="5"/><rect x="265" y="830" width="12" height="90" rx="6" fill="#999"/>')
o.append('<rect x="600" y="1060" width="420" height="240" fill="#C9874B" stroke="#222" stroke-width="5"/><rect x="580" y="1040" width="460" height="30" rx="6" fill="#A86B36" stroke="#222" stroke-width="5"/>')
o.append('<rect x="700" y="930" width="190" height="115" rx="8" fill="#333" stroke="#222" stroke-width="5"/><rect x="712" y="942" width="166" height="90" fill="#7CF7A0"/><text x="795" y="1000" text-anchor="middle" font-family="Archivo Black" font-size="34" fill="#1d5e2f">GG!</text>')
o.append(char(430,1330,2.4,shirt="#F2B33D",hair=tuft,mood="flat",arms="phone",extra=phone(430,1330-46*2.4-78*2.4+40,2.4)))
# spinner over Pal
import math
sp="".join(f'<path d="M{430+math.cos(i*math.pi/4)*30:.0f},{560+math.sin(i*math.pi/4)*30:.0f} L{430+math.cos(i*math.pi/4)*55:.0f},{560+math.sin(i*math.pi/4)*55:.0f}" stroke="#222" stroke-opacity="{0.15+0.85*i/7:.2f}" stroke-width="12" stroke-linecap="round"/>' for i in range(8))
o.append(sp)
o.append(char(880,1330,1.9,shirt="#9B59B6",hair=bun,mood="happy",glasses=True,skin="#F8E2C6",arms="up"))
o.append('<rect x="70" y="150" width="940" height="200" rx="30" fill="#fff" stroke="#222" stroke-width="6"/>')
o.append('<text x="540" y="235" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="52" fill="#222">My grandma\'s Wi-Fi</text>')
o.append('<text x="540" y="305" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="52" fill="#222">is faster than mine.</text>')
o.append('<text x="540" y="1820" text-anchor="middle" font-family="Archivo Black" font-size="46" fill="#222" opacity=".35">PALITOONS</text>')
o.append('</g></g>')
o.append(f'<text x="{fx+fw/2}" y="1225" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="24" fill="#6a5a4a">Exemplo de frame de um Short (9:16)</text>')
o.append('</svg>'); open("storytime.svg","w").write("\n".join(o))
