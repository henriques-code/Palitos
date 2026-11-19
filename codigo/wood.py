import math, random
INK="#1B1410"; Y="#FFC93C"; C="#FF5A4E"; W="#FFFFFF"
DEFS='''<defs>
<linearGradient id="wd" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#B07A45"/><stop offset=".25" stop-color="#E9C08A"/>
 <stop offset=".5" stop-color="#F3D3A2"/><stop offset=".8" stop-color="#D2A06A"/><stop offset="1" stop-color="#8E5C30"/>
</linearGradient>
<radialGradient id="hd" cx=".38" cy=".32" r=".75">
 <stop offset="0" stop-color="#F8DDB0"/><stop offset=".6" stop-color="#E2B47C"/><stop offset="1" stop-color="#A8723F"/>
</radialGradient>
<radialGradient id="mt" cx=".35" cy=".3" r=".8">
 <stop offset="0" stop-color="#FF7A5C"/><stop offset=".6" stop-color="#D8352A"/><stop offset="1" stop-color="#8A1711"/>
</radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="4" dy="7" stdDeviation="5" flood-color="#000" flood-opacity=".28"/></filter>
</defs>'''
_r=random.Random(7)
def limb(x1,y1,x2,y2,w=16):
    L=math.hypot(x2-x1,y2-y1); a=math.degrees(math.atan2(y2-y1,x2-x1))
    g=[f'<g transform="translate({x1:.1f},{y1:.1f}) rotate({a:.1f})">',
       f'<rect x="{-w/2:.1f}" y="{-w/2:.1f}" width="{L+w:.1f}" height="{w}" rx="{w/2:.1f}" fill="url(#wd)" stroke="#7A4A22" stroke-width="{w*0.08:.1f}"/>']
    for k in range(2):
        yy=-w*0.18+k*w*0.32; s=_r.uniform(0.1,0.3)*L; e=s+_r.uniform(0.35,0.6)*L
        g.append(f'<path d="M{s:.1f},{yy:.1f} q{(e-s)/2:.1f},{w*0.08:.1f} {e-s:.1f},0" stroke="#9C6838" stroke-width="{w*0.07:.1f}" fill="none" opacity=".55" stroke-linecap="round"/>')
    g.append('</g>'); return "".join(g)
def joint(x,y,w=16): return f'<circle cx="{x}" cy="{y}" r="{w*0.62:.1f}" fill="url(#hd)" stroke="#7A4A22" stroke-width="{w*0.08:.1f}"/>'

def face(x,y,r,mood):
    o=[]; e=r*0.13; ex=r*0.33; ey=y-r*0.12
    if mood=="smirk":
        o.append(f'<path d="M{x-ex-r*.2},{ey-r*.28} q{r*.2},{-r*.14} {r*.4},{-r*.02}" stroke="{INK}" stroke-width="{r*.09}" fill="none" stroke-linecap="round"/>')
        o.append(f'<path d="M{x+ex-r*.2},{ey-r*.36} q{r*.2},{-r*.06} {r*.4},{r*.06}" stroke="{INK}" stroke-width="{r*.09}" fill="none" stroke-linecap="round"/>')
        o.append(f'<circle cx="{x-ex}" cy="{ey}" r="{e}" fill="{INK}"/><circle cx="{x+ex}" cy="{ey}" r="{e}" fill="{INK}"/>')
        o.append(f'<circle cx="{x-ex+e*.35}" cy="{ey-e*.35}" r="{e*.35}" fill="{W}"/><circle cx="{x+ex+e*.35}" cy="{ey-e*.35}" r="{e*.35}" fill="{W}"/>')
        o.append(f'<path d="M{x-r*.38},{y+r*.3} q{r*.42},{r*.32} {r*.78},{-r*.12}" stroke="{INK}" stroke-width="{r*.1}" fill="none" stroke-linecap="round"/>')
    elif mood=="shock":
        o.append(f'<circle cx="{x-ex}" cy="{ey}" r="{e*1.6}" fill="{W}" stroke="{INK}" stroke-width="{r*.06}"/><circle cx="{x+ex}" cy="{ey}" r="{e*1.6}" fill="{W}" stroke="{INK}" stroke-width="{r*.06}"/>')
        o.append(f'<circle cx="{x-ex}" cy="{ey}" r="{e*.6}" fill="{INK}"/><circle cx="{x+ex}" cy="{ey}" r="{e*.6}" fill="{INK}"/>')
        o.append(f'<ellipse cx="{x}" cy="{y+r*.42}" rx="{r*.16}" ry="{r*.22}" fill="{INK}"/>')
    elif mood=="happy":
        o.append(f'<path d="M{x-ex-e},{ey} q{e},{-e*1.6} {e*2},0" stroke="{INK}" stroke-width="{r*.09}" fill="none" stroke-linecap="round"/><path d="M{x+ex-e},{ey} q{e},{-e*1.6} {e*2},0" stroke="{INK}" stroke-width="{r*.09}" fill="none" stroke-linecap="round"/>')
        o.append(f'<path d="M{x-r*.4},{y+r*.22} q{r*.4},{r*.55} {r*.8},0 z" fill="{INK}"/>')
        o.append(f'<ellipse cx="{x-r*.6}" cy="{y+r*.18}" rx="{r*.13}" ry="{r*.08}" fill="{C}" opacity=".5"/><ellipse cx="{x+r*.6}" cy="{y+r*.18}" rx="{r*.13}" ry="{r*.08}" fill="{C}" opacity=".5"/>')
    elif mood=="grumpy":
        o.append(f'<path d="M{x-ex-r*.2},{ey-r*.3} l{r*.4},{r*.12}" stroke="{INK}" stroke-width="{r*.1}" stroke-linecap="round"/><path d="M{x+ex+r*.2},{ey-r*.3} l{-r*.4},{r*.12}" stroke="{INK}" stroke-width="{r*.1}" stroke-linecap="round"/>')
        o.append(f'<circle cx="{x-ex}" cy="{ey+e*.3}" r="{e*.9}" fill="{INK}"/><circle cx="{x+ex}" cy="{ey+e*.3}" r="{e*.9}" fill="{INK}"/>')
        o.append(f'<path d="M{x-r*.3},{y+r*.45} q{r*.3},{-r*.22} {r*.6},0" stroke="{INK}" stroke-width="{r*.1}" fill="none" stroke-linecap="round"/>')
    return "".join(o)

def head(x,y,r,mood,kind="wood",acc=None):
    o=[]
    fill="url(#mt)" if kind=="match" else "url(#hd)"
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{"#6B120D" if kind=="match" else "#7A4A22"}" stroke-width="{r*.06}"/>')
    if kind=="wood":
        
        o.append(f'<ellipse cx="{x+r*.55}" cy="{y-r*.55}" rx="{r*.09}" ry="{r*.06}" fill="#9C6838" opacity=".5"/>')
    else:
        o.append(f'<ellipse cx="{x-r*.35}" cy="{y-r*.45}" rx="{r*.3}" ry="{r*.15}" fill="#FFB199" opacity=".55"/>')
    o.append(face(x,y,r,mood))
    if acc=="tuft":
        o.append(f'<path d="M{x-r*.1},{y-r*.95} q{-r*.1},{-r*.5} {r*.25},{-r*.6} q{-r*.05},{r*.3} {r*.15},{r*.55}" fill="#8E5C30" stroke="#5C3A1A" stroke-width="{r*.04}"/>')
    if acc=="beanie":
        o.append(f'<path d="M{x-r*.98},{y-r*.5} q{r*.98},{-r*1.3} {r*1.96},0 z" fill="#2E7DD7" stroke="{INK}" stroke-width="{r*.06}"/>')
        o.append(f'<rect x="{x-r*1.08}" y="{y-r*.62}" width="{r*2.16}" height="{r*.28}" rx="{r*.12}" fill="#1F5FA8" stroke="{INK}" stroke-width="{r*.05}"/>')
        o.append(f'<circle cx="{x}" cy="{y-r*1.25}" r="{r*.18}" fill="#FFFFFF" stroke="{INK}" stroke-width="{r*.05}"/>')
    if acc=="glasses":
        ey=y-r*.12; ex=r*.33
        o.append(f'<g fill="none" stroke="{INK}" stroke-width="{r*.07}"><circle cx="{x-ex}" cy="{ey}" r="{r*.24}"/><circle cx="{x+ex}" cy="{ey}" r="{r*.24}"/><path d="M{x-ex+r*.24},{ey} h{2*ex-r*.48}"/></g>')
    if acc=="smoke":
        o.append(f'<path d="M{x+r*.2},{y-r*1.1} q{r*.3},{-r*.35} 0,{-r*.7} q{-r*.3},{-r*.35} {r*.05},{-r*.7}" stroke="#8a8a8a" stroke-width="{r*.1}" fill="none" stroke-linecap="round" opacity=".6"/>')
    return "".join(o)

POSES={
 "wave": dict(ls=(-50,55),le=(-62,110),rs=(48,-20),re=(62,-80),lk=(-28,85),lf=(-40,170),rk=(26,85),rf=(42,170)),
 "lean": dict(ls=(-55,30),le=(-85,0),rs=(40,45),re=(50,95),lk=(-12,85),lf=(-22,170),rk=(42,70),rf=(30,165)),
 "panic":dict(ls=(-55,-40),le=(-70,-100),rs=(55,-40),re=(72,-100),lk=(-34,80),lf=(-55,160),rk=(34,80),rf=(55,160)),
 "cross":dict(ls=(-40,40),le=(25,48),rs=(40,40),re=(-22,58),lk=(-20,88),lf=(-26,172),rk=(20,88),rf=(26,172)),
 "point":dict(ls=(-40,55),le=(-30,110),rs=(65,-5),re=(130,-20),lk=(-26,86),lf=(-36,170),rk=(26,86),rf=(40,170)),
}
def figure(x,y,s=1.0,pose="wave",mood="smirk",kind="wood",acc=None,w=16):
    """x,y = top of torso (neck). torso length 110."""
    P=POSES[pose]; w=w*s
    def pt(p): return (x+p[0]*s, y+40*s+p[1]*s) # shoulder origin at y+40? use for arms
    sh=(x,y+22*s); hip=(x,y+120*s)
    def ap(p): return (sh[0]+p[0]*s, sh[1]+p[1]*s)
    def lp(p): return (hip[0]+p[0]*s, hip[1]+p[1]*s)
    o=['<g filter="url(#sh)">']
    # back limbs first
    for a,b in (("rk","rf"),("lk","lf")):
        k=lp(P[a]); f=lp(P[b]); o+= [limb(*hip,*k,w),limb(*k,*f,w),joint(*k,w)]
    o.append(limb(x,y,*hip,w*1.1))
    for a,b in (("ls","le"),("rs","re")):
        e=ap(P[a]); h=ap(P[b]); o+= [limb(*sh,*e,w),limb(*e,*h,w),joint(*e,w)]
    o.append(joint(*hip,w*1.1)); o.append(joint(*sh,w))
    hr=46*s
    o.append(head(x,y-hr+6*s,hr,mood,kind,acc))
    if kind=="match" and acc==None: pass
    o.append('</g>'); return "".join(o)

def spinner(cx,cy,r,col=C,w=12):
    s=[]
    for i in range(8):
        a=i*math.pi/4; op=0.15+0.85*i/7
        s.append(f'<path d="M{cx+math.cos(a)*r*.55:.1f},{cy+math.sin(a)*r*.55:.1f} L{cx+math.cos(a)*r:.1f},{cy+math.sin(a)*r:.1f}" stroke="{col}" stroke-opacity="{op:.2f}" stroke-width="{w}" stroke-linecap="round"/>')
    return "".join(s)
