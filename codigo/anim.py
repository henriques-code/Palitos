import math, os, subprocess, sys
from wood import DEFS, limb, joint, INK, C, W, spinner
FPS=30; DUR=10.0; WID,HEI=1080,1920; FLOOR=1380; S=1.9
BG="#FFF4D6"
P={
 "stand":dict(ls=(-30,50),le=(-36,105),rs=(30,50),re=(36,105),lk=(-14,85),lf=(-18,170),rk=(14,85),rf=(18,170)),
 "runA":dict(ls=(-35,40),le=(-10,75),rs=(35,30),re=(62,5),lk=(32,68),lf=(12,140),rk=(-22,82),rf=(-62,148)),
 "runB":dict(ls=(-35,30),le=(-62,5),rs=(35,40),re=(10,75),lk=(-22,82),lf=(-62,148),rk=(32,68),rf=(12,140)),
 "crouch":dict(ls=(-35,45),le=(-20,95),rs=(35,25),re=(50,-20),lk=(-40,60),lf=(-25,130),rk=(30,65),rf=(25,130)),
 "jump":dict(ls=(-35,40),le=(-55,90),rs=(28,-35),re=(42,-100),lk=(-32,68),lf=(-12,138),rk=(26,58),rf=(8,128)),
 "dangle":dict(ls=(-38,-30),le=(-44,-95),rs=(38,-30),re=(44,-95),lk=(-10,85),lf=(-14,170),rk=(10,85),rf=(14,170)),
}
def lerp(a,b,k): return a+(b-a)*k
def lp(pa,pb,k): return {j:(lerp(pa[j][0],pb[j][0],k),lerp(pa[j][1],pb[j][1],k)) for j in pa}
def ease(k): return k*k*(3-2*k)

def head(x,y,r,mood,look=(0,0),blink=False):
    o=[f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#hd)" stroke="#7A4A22" stroke-width="{r*.06}"/>',
       f'<ellipse cx="{x+r*.55}" cy="{y-r*.55}" rx="{r*.09}" ry="{r*.06}" fill="#9C6838" opacity=".5"/>',
       f'<path d="M{x-r*.1},{y-r*.95} q{-r*.1},{-r*.5} {r*.25},{-r*.6} q{-r*.05},{r*.3} {r*.15},{r*.55}" fill="#8E5C30" stroke="#5C3A1A" stroke-width="{r*.04}"/>']
    ex=r*.33; ey=y-r*.12; e=r*.14; lx,ly=look[0]*r*.08,look[1]*r*.08
    if mood=="dead":
        o.append(f'<path d="M{x-ex-e},{ey} h{2*e} M{x+ex-e},{ey} h{2*e}" stroke="{INK}" stroke-width="{r*.08}" stroke-linecap="round"/>')
        o.append(f'<path d="M{x-ex-e},{ey+e*.4} q{e},{e*.9} {2*e},0 M{x+ex-e},{ey+e*.4} q{e},{e*.9} {2*e},0" fill="{W}" stroke="{INK}" stroke-width="{r*.05}"/>')
        o.append(f'<circle cx="{x-ex}" cy="{ey+e*.55}" r="{e*.35}" fill="{INK}"/><circle cx="{x+ex}" cy="{ey+e*.55}" r="{e*.35}" fill="{INK}"/>')
        o.append(f'<path d="M{x-r*.28},{y+r*.4} h{r*.56}" stroke="{INK}" stroke-width="{r*.09}" stroke-linecap="round"/>')
        return "".join(o)
    # brows
    if mood=="annoyed":
        o.append(f'<path d="M{x-ex-r*.2},{ey-r*.24} l{r*.4},{r*.06} M{x+ex-r*.2},{ey-r*.2} l{r*.4},{-r*.04}" stroke="{INK}" stroke-width="{r*.09}" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M{x-ex-r*.2},{ey-r*.3} q{r*.2},{-r*.14} {r*.4},{-r*.02} M{x+ex-r*.2},{ey-r*.36} q{r*.2},{-r*.06} {r*.4},{r*.06}" stroke="{INK}" stroke-width="{r*.09}" fill="none" stroke-linecap="round"/>')
    if blink:
        o.append(f'<path d="M{x-ex-e},{ey} h{2*e} M{x+ex-e},{ey} h{2*e}" stroke="{INK}" stroke-width="{r*.07}" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="{x-ex}" cy="{ey}" r="{e*1.25}" fill="{W}" stroke="{INK}" stroke-width="{r*.04}"/><circle cx="{x+ex}" cy="{ey}" r="{e*1.25}" fill="{W}" stroke="{INK}" stroke-width="{r*.04}"/>')
        o.append(f'<circle cx="{x-ex+lx}" cy="{ey+ly}" r="{e*.7}" fill="{INK}"/><circle cx="{x+ex+lx}" cy="{ey+ly}" r="{e*.7}" fill="{INK}"/>')
    if mood=="smirk":
        o.append(f'<path d="M{x-r*.38},{y+r*.3} q{r*.42},{r*.32} {r*.78},{-r*.12}" stroke="{INK}" stroke-width="{r*.1}" fill="none" stroke-linecap="round"/>')
    elif mood=="annoyed":
        o.append(f'<path d="M{x-r*.25},{y+r*.42} q{r*.25},{-r*.08} {r*.5},0" stroke="{INK}" stroke-width="{r*.09}" fill="none" stroke-linecap="round"/>')
    elif mood=="focus":
        o.append(f'<path d="M{x-r*.3},{y+r*.35} q{r*.3},{r*.15} {r*.6},0" stroke="{INK}" stroke-width="{r*.09}" fill="none" stroke-linecap="round"/><path d="M{x+r*.15},{y+r*.42} q{r*.1},{r*.12} {r*.2},0" fill="{C}"/>')
    return "".join(o)

def fig(x,feet_y,pose,mood="smirk",look=(0,0),blink=False,s=S,ball=False,neck_y=None):
    leg=max(pose["lf"][1],pose["rf"][1])
    if neck_y is None: neck_y=feet_y-(98+leg)*s
    sh=(x,neck_y+22*s); hip=(x,neck_y+98*s); w=16*s
    A=lambda p:(sh[0]+p[0]*s,sh[1]+p[1]*s); L=lambda p:(hip[0]+p[0]*s,hip[1]+p[1]*s)
    o=['<g filter="url(#sh)">']
    for a,b in(("rk","rf"),("lk","lf")):
        k,f=L(pose[a]),L(pose[b]); o+=[limb(*hip,*k,w),limb(*k,*f,w),joint(*k,w)]
    o.append(limb(x,neck_y,*hip,w*1.1))
    for a,b in(("ls","le"),("rs","re")):
        e,h=A(pose[a]),A(pose[b]); o+=[limb(*sh,*e,w),limb(*e,*h,w),joint(*e,w)]
    o+=[joint(*hip,w*1.1),joint(*sh,w)]
    r=46*s; o.append(head(x,neck_y-r+6*s,r,mood,look,blink))
    o.append('</g>')
    if ball:
        bx,by=A(pose["re"]); o.append(basketball(bx+8,by-30,34))
    return "".join(o), (x,neck_y-r+6*s,r)

def basketball(x,y,r):
    return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#E8731F" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x-r},{y} H{x+r} M{x},{y-r} V{y+r} M{x-r*.7},{y-r*.7} q{r*.5},{r*.7} 0,{r*1.4} M{x+r*.7},{y-r*.7} q{-r*.5},{r*.7} 0,{r*1.4}" stroke="{INK}" stroke-width="3" fill="none"/></g>')

HX,HY=880,720
def hoop_back():
    return (f'<rect x="{HX+60}" y="{HY-150}" width="22" height="{FLOOR-HY+150}" fill="#8A8F98" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{HX+30}" y="{HY-190}" width="30" height="190" rx="6" fill="{W}" stroke="{INK}" stroke-width="6"/>')
def hoop_front():
    net="".join(f'<path d="M{HX-80+i*20},{HY} L{HX-70+i*14},{HY+90}" stroke="#ddd" stroke-width="4"/>' for i in range(9))
    return net+f'<ellipse cx="{HX-10}" cy="{HY}" rx="80" ry="14" fill="none" stroke="#E0442E" stroke-width="10"/>'

def pill(x,y,txt,bg=INK,fg=W,fs=40):
    w=len(txt)*fs*0.58+60
    return f'<g><rect x="{x-w/2}" y="{y-fs}" width="{w}" height="{fs*1.6}" rx="{fs*.8}" fill="{bg}"/><text x="{x}" y="{y+fs*0.18}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{fg}">{txt}</text></g>'

def run_attempt(t, t0, x0=200, x1=480):
    """returns (x,feet_y,pose,ball) for an attempt starting t0: run 0.8s, crouch .15, jump arc 0.5"""
    u=t-t0
    if u<0.8:
        k=u/0.8; x=lerp(x0,x1,k); ph=(u*6)%1
        pose=lp(P["runA"],P["runB"],0.5-0.5*math.cos(ph*2*math.pi)); bob=abs(math.sin(ph*2*math.pi))*14
        return x,FLOOR-bob,pose
    if u<0.95: return x1,FLOOR,lp(P["runA"],P["crouch"],ease((u-0.8)/0.15))
    k=min((u-0.95)/0.5,1); x=lerp(x1,640,k); y=FLOOR-math.sin(k*math.pi*0.62)*380
    return x,y,lp(P["crouch"],P["jump"],ease(min(k*1.6,1)))

def frame(f):
    t=f/FPS; g=[]; o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{WID}" height="{HEI}" viewBox="0 0 {WID} {HEI}">',DEFS,f'<rect width="{WID}" height="{HEI}" fill="{BG}"/>']
    o.append(f'<rect x="0" y="{FLOOR}" width="{WID}" height="{HEI-FLOOR}" fill="#E9D6AE"/><path d="M0,{FLOOR} H{WID}" stroke="{INK}" stroke-width="6"/>')
    o.append(hoop_back())
    lag=1; glitch=False; caption=None; spin=False; mood="smirk"; look=(0,0); blink=False; ball=True; inhoop=False
    # timeline
    if t<1.45: x,y,pose=run_attempt(t,0); 
    elif t<3.9:   # FREEZE
        x,y,pose=run_attempt(1.45,0); spin=True
        if t>2.0: look=(min((t-2.0)/0.4,1)*0.0, min((t-2.0)/0.4,1)*1.0)  # eyes to camera (down-front)
        if 2.0<t: mood="annoyed"; look=(1.0*min((t-2.0)/0.3,1),0.6*min((t-2.0)/0.3,1))
        if 2.7<t<3.9: caption="...seriously?"
        if 3.4<t<3.5: blink=True
    elif t<4.15:  # drop + rubber band glitch
        k=(t-3.9)/0.25; x0,y0,pose=run_attempt(1.45,0)
        x=lerp(x0,200,ease(k)); y=lerp(y0,FLOOR,ease(k)); pose=lp(pose,P["stand"],k); glitch=True; mood="annoyed"
    elif t<4.6: x,y,pose=200,FLOOR,P["stand"]; mood="annoyed"; lag=2
    elif t<6.05: x,y,pose=run_attempt(t,4.6); lag=2; mood="focus"
    elif t<6.3:
        k=(t-6.05)/0.25; x0,y0,pose=run_attempt(6.05,4.6)
        x=lerp(x0,200,ease(k)); y=lerp(y0,FLOOR,ease(k)); pose=lp(pose,P["stand"],k); glitch=True; lag=3; mood="annoyed"
    elif t<6.6: x,y,pose=200,FLOOR,P["stand"]; lag=3; mood="annoyed"; blink=6.4<t<6.48
    elif t<7.7: x,y,pose=run_attempt(t,6.6); lag=3; mood="focus"
    else:  # teleported into hoop
        inhoop=True; lag=4; ball=False; mood="dead"
        x=HX-10; pose=P["dangle"]; y=None
    o.append(pill(220,150,f"LAG LEVEL {lag}/5",C,W,38))
    if inhoop:
        sw=math.sin(t*4)*6
        neck=HY-140
        p=dict(pose); p["lf"]=(p["lf"][0]+sw,p["lf"][1]); p["rf"]=(p["rf"][0]-sw,p["rf"][1])
        # pop flash
        if t<7.8: o.append(f'<circle cx="{x}" cy="{HY}" r="{(t-7.7)*2200}" fill="{W}" opacity="{1-(t-7.7)*10}"/>')
        svg,_=fig(x,0,p,mood,neck_y=neck); o.append(svg)
        o.append(hoop_front())
        o.append(basketball(300,FLOOR-34,34))
        if t>8.3: caption="..."
    else:
        o.append(hoop_front())
        if glitch:
            for dx,col in ((-14,"#ff2a6d"),(14,"#00d1ff")):
                svg,_=fig(x+dx,y,pose,mood,look,blink,ball=ball); o.append(f'<g opacity=".45" style="mix-blend-mode:multiply">{svg}</g>')
        svg,hd=fig(x,y,pose,mood,look,blink,ball=ball); o.append(svg)
        if spin:
            rot=int(t*12)%8
            o.append(f'<g transform="rotate({rot*45} {hd[0]} {hd[1]-hd[2]-80})">{spinner(hd[0],hd[1]-hd[2]-80,55,INK,13)}</g>')
        if t<0.12: pass
    if caption: o.append(pill(540,1580,caption,W,INK,62).replace(f'fill="{W}"/>',f'fill="{W}" stroke="{INK}" stroke-width="6"/>',1))
    # hook title first 1.2s
    if t<1.2: o.append(f'<text x="540" y="300" text-anchor="middle" font-family="Archivo Black" font-size="76" fill="{INK}" opacity="{1 if t<1.0 else (1.2-t)/0.2}">STICKMAN HAS LAG</text>')
    o.append(f'<text x="540" y="1840" text-anchor="middle" font-family="Archivo Black" font-size="44" fill="{INK}" opacity=".35">PALITOONS</text>')
    o.append('</svg>'); return "\n".join(o)

if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2]); os.makedirs("frames",exist_ok=True)
    for f in range(a,b):
        open(f"frames/f{f:04d}.svg","w").write(frame(f))
        subprocess.run(["rsvg-convert",f"frames/f{f:04d}.svg","-o",f"frames/f{f:04d}.png"],check=True)
        os.remove(f"frames/f{f:04d}.svg")
