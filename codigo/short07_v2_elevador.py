# Short 07 v2 — "If you laugh, Matchy explodes" no ELEVADOR (Matchy + Gassy Gus). 1080x1920, 30 fps.
# v2 (24/11): cenário novo "elevador"; poses de perfil/costas/agachado (rig2), Gus entra pelas portas com profundidade, luz a piscar.
# Regras 23/11/2026: cenário inteiro no ecrã, personagens de corpo inteiro (~25% da altura), zoom máx. 5%,
# várias poses e movimento contínuo, um som por ação (sem música), rig + rig_plus ("OK toque").
# Base: short06_views.py (último episódio aprovado).
# Uso (na pasta com kokoro-v1.0.onnx e voices-v1.0.bin):
#   python3 short07_laugh.py <pasta_saida> [so_audio|still <s>...|storyboard|animatic|frames ini fim|final]
import os, sys, subprocess, math, random, json
import numpy as np, soundfile as sf
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from premium import defs, K
import rig
import rig_plus
import rig2
from rig_plus import walk_legs, walk_arms
from rig import RINGGLOW, CHARS, E

OUT=sys.argv[1] if len(sys.argv)>1 else 'short07'; os.makedirs(OUT,exist_ok=True)
MODO=sys.argv[2] if len(sys.argv)>2 else 'tudo'
FR=os.path.join(OUT,'frames'); os.makedirs(FR,exist_ok=True)
FPS=30; W,H=1080,1920; SR=44100; GAP=0.10
SONS=os.environ.get("SONS",os.path.join(AQUI,'..','sons'))

# ---------------------------------------------------------------------------------
SEGS=[
 ("l1","hook","01_Fosforo","You.","You. If you laugh... I EXPLODE.","Tu. Se te rires... eu EXPLODO.",0.22),
 ("l1b","hook","01_Fosforo","If you laugh... I explode!","You. If you laugh... I EXPLODE.","Tu. Se te rires... eu EXPLODO.",0.65),
 ("l3","gus1","04_Bufas","Nobody panic...","Nobody panic...","Ninguém entre em pânico...",None),
 ("f1","fart1",None,None,None,None,0.75),
 ("l4","notfunny","01_Fosforo","Not.","Not. Funny.","Não. Tem. Graça.",0.2),
 ("l4b","notfunny","01_Fosforo","Funny.","Not. Funny.","Não. Tem. Graça.",0.1),
 ("f2","fart2",None,None,None,None,2.5),
 ("l5","excuse","04_Bufas","Excuse me.","...Excuse me.","...Com licença.",None),
 ("pip","pip",None,None,None,None,0.85),
 ("l6","laugh","01_Fosforo","Ha ha ha ha!","HA HA HA HA!",None,None),
 ("boom","boom",None,None,None,None,0.8),
 ("hold","hold",None,None,None,None,0.35),
 ("l7","ash","01_Fosforo","That one doesn't count.","...That one doesn't count.","...Essa não conta.",0.15),
 ("cta","cta",None,None,None,None,1.4),
]
KEY={"01_Fosforo":"matchy","04_Bufas":"gus"}
RHUBARB=os.environ.get("RHUBARB","/home/claude/rhubarb_dl/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb")
def lipsync(mp3,texto):
    wav=mp3[:-4]+'_rh.wav'; txt=mp3[:-4]+'_rh.txt'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',mp3,'-ar','16000','-ac','1',wav],check=True)
    open(txt,'w').write(texto)
    r=subprocess.run([RHUBARB,'-f','json','-d',txt,'--extendedShapes','GHX','-q',wav],capture_output=True,text=True,check=True)
    out=[]
    for c in json.loads(r.stdout)["mouthCues"]:
        c=[c["start"],c["end"],c["value"]]
        if out and (c[1]-c[0])<2/FPS: out[-1][1]=c[1]
        else: out.append(c)
    return out
def load(path):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(a,np.float32).copy()

TL=os.path.join(OUT,'timeline.json')
if MODO in('tudo','so_audio'):
    import gerar_vozes as GV
    audio=np.zeros(int(SR*40),np.float32); t=0.0; timeline=[]
    for S_ in SEGS:
        sid,scene,who,txt,en,pt,dur=S_
        if who is None:
            timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+dur,en=en,pt=pt)); t+=dur; continue
        mp3=os.path.join(OUT,f'{sid}.mp3'); GV.falar(who,txt,mp3); a=load(mp3)
        lead=0.03 if sid=="l1" else 0.06
        vis={KEY[who]: lipsync(mp3,txt)}
        s=int((t+lead)*SR); audio[s:s+len(a)]+=a*0.9
        d=len(a)/SR+lead; extra=dur or 0.0
        timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+d+GAP+extra,talk0=t+lead,talk1=t+d,vis=vis,en=en,pt=pt)); t+=d+GAP+extra
    DUR=t
    # ---------------- SFX: um som por ação (biblioteca PALITOS\sons, CC0/próprios), sem música ----------------
    random.seed(7); np.random.seed(7)
    def lib(rel,rate=1.0):
        x,sr=sf.read(os.path.join(SONS,rel),dtype='float32')
        if x.ndim>1: x=x.mean(1)
        sr=sr*rate
        if sr!=SR: x=np.interp(np.arange(0,len(x),sr/SR),np.arange(len(x)),x).astype(np.float32)
        return x/(np.abs(x).max()+1e-9)
    def add(sig,at,g=1.0):
        s=int(at*SR)
        if s<0 or s>=len(audio): return
        n=min(len(sig),len(audio)-s); audio[s:s+n]+=sig[:n]*g
    def boom_sfx(d=1.1):
        x=np.arange(int(SR*d))/SR
        low=np.sin(2*np.pi*(70*np.exp(-x*2.5)+38)*x)*np.exp(-x*3.2)
        nz=np.convolve(np.random.randn(len(x)),np.ones(25)/25,'same')*np.exp(-x*6)
        return (np.tanh((low*0.9+nz*1.6)*2.2)*0.9).astype(np.float32)
    def ding_sfx():
        x=np.arange(int(SR*1.0))/SR
        s=np.sin(2*np.pi*1318.5*x)*np.exp(-x*5)*(x<0.5)+np.sin(2*np.pi*1046.5*np.clip(x-0.28,0,None))*np.exp(-np.clip(x-0.28,0,None)*4)*(x>=0.28)
        return (s*0.8).astype(np.float32)
    n=len(audio)
    # ambiente: crepitar discreto da chama (sobe com a chama; não conta como efeito)
    crack=np.zeros(n,np.float32)
    for _ in range(int(DUR*9)):
        p=random.randint(0,n-400); crack[p:p+120]+=(np.random.randn(120)*np.exp(-np.arange(120)/30)).astype(np.float32)
    room=np.convolve(np.random.randn(n),np.ones(90)/90,'same'); room/=np.abs(room).max()+1e-9
    audio+=(room*0.010).astype(np.float32)
    def T_(i): return [x for x in timeline if x["id"]==i][0]
    tb=T_("boom")["t0"]
    env=np.ones(n,np.float32); env[int(tb*SR):]=0.0           # depois da explosão já não há chama
    audio+=crack*0.02*env
    add(lib('bufas/fs445998_fart_1.wav'),T_("f1")["t0"]+0.02,0.55)                # bufa 1: curta
    add(lib('cartoon/chama_acende.wav'),T_("l4b")["talk1"]+0.05,0.35)                # a chama cresce
    add(lib('bufas/fs398284_whoopee_cushion.wav'),T_("f2")["t0"]+0.55,0.7)         # bufa 2: trompete
    add(lib('bufas/fs26793_little_parp_wav.wav',rate=1.45)[:int(SR*0.3)],T_("pip")["t0"]+0.08,0.45)  # bufa 3: "pip" minúsculo
    add(ding_sfx(),T_("l3")["t0"]-0.55,0.35)                                       # ding: portas abrem
    add(boom_sfx(),tb,0.95)                                                          # BOOM
    add(lib('cartoon/pop.wav'),T_("cta")["t0"]+0.15,0.45)                           # cartão do CTA
    audio=audio[:int(DUR*SR)+1]
    sf.write(os.path.join(OUT,'mix.wav'),np.clip(audio,-1,1),SR)
    json.dump(dict(timeline=timeline,DUR=DUR),open(TL,'w'))
    print("DUR",round(DUR,2))
    for T in timeline: print(T["id"],round(T["t0"],2),round(T["t1"],2))
    if MODO=='so_audio': sys.exit()

D=json.load(open(TL)); timeline=D["timeline"]; DUR=D["DUR"]

# ---------------------------------------------------------------------------------
VNUM={"X":0.0,"A":0.0,"B":0.3,"C":0.6,"D":1.0,"E":0.7,"F":0.4,"G":0.3,"H":0.6}
_orig_mouth=rig._mouth
def _mouth_vis(mx,my,kind,m=0.0,sc=1.0,inner="#3A1A16"):
    if not isinstance(m,str): return _orig_mouth(mx,my,kind,m,sc,inner)
    v=m; s_=sc
    if v=="X": return _orig_mouth(mx,my,kind,0.0,sc,inner)
    if v=="A": return f'<path d="M{mx-26*s_},{my+4*s_} q{26*s_},{4*s_} {52*s_},0" stroke="{K}" stroke-width="11" fill="none" stroke-linecap="round"/>'
    if v=="B": return f'<rect x="{mx-28*s_}" y="{my-4*s_}" width="{56*s_}" height="{20*s_}" rx="{9*s_}" fill="{inner}" stroke="{K}" stroke-width="8"/><rect x="{mx-22*s_}" y="{my-1*s_}" width="{44*s_}" height="{7*s_}" fill="#fff"/>'
    if v=="C": return f'<ellipse cx="{mx}" cy="{my+8*s_}" rx="{30*s_}" ry="{18*s_}" fill="{inner}" stroke="{K}" stroke-width="8"/><ellipse cx="{mx}" cy="{my+18*s_}" rx="{16*s_}" ry="{6*s_}" fill="#E0566A"/>'
    if v=="D": return f'<ellipse cx="{mx}" cy="{my+14*s_}" rx="{36*s_}" ry="{30*s_}" fill="{inner}" stroke="{K}" stroke-width="8"/><path d="M{mx-26*s_},{my-6*s_} h{52*s_}" stroke="#fff" stroke-width="{9*s_}"/><ellipse cx="{mx}" cy="{my+32*s_}" rx="{20*s_}" ry="{8*s_}" fill="#E0566A"/>'
    if v=="E": return f'<ellipse cx="{mx}" cy="{my+10*s_}" rx="{22*s_}" ry="{22*s_}" fill="{inner}" stroke="{K}" stroke-width="8"/>'
    if v=="F": return f'<ellipse cx="{mx}" cy="{my+8*s_}" rx="{14*s_}" ry="{15*s_}" fill="{inner}" stroke="{K}" stroke-width="11"/>'
    if v=="G": return f'<ellipse cx="{mx}" cy="{my+6*s_}" rx="{27*s_}" ry="{12*s_}" fill="{inner}" stroke="{K}" stroke-width="8"/><path d="M{mx-20*s_},{my+1*s_} h{40*s_}" stroke="#fff" stroke-width="{8*s_}"/>'
    if v=="H": return f'<ellipse cx="{mx}" cy="{my+10*s_}" rx="{27*s_}" ry="{19*s_}" fill="{inner}" stroke="{K}" stroke-width="8"/><ellipse cx="{mx}" cy="{my+2*s_}" rx="{12*s_}" ry="{7*s_}" fill="#E0566A"/>'
    return _orig_mouth(mx,my,kind,0.0,sc,inner)
rig._mouth=_mouth_vis
def mnum(m): return VNUM.get(m,0.0) if isinstance(m,str) else m
def mouth_at(T,key,tt):
    if "vis" in T and key in T["vis"]:
        rt=tt-T.get("talk0",T["t0"])
        for a,b,v in T["vis"][key]:
            if a<=rt<b: return v
    return 0.0

def esc(s): return s.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
def ease(k): k=max(0,min(1,k)); return k*k*(3-2*k)
def eout(k): k=max(0,min(1,k)); return 1-(1-k)**3
def lerp(a,b,t): return a+(b-a)*t
def caption(en,lt=1.0):
    if not en: return '',110
    rows=[[]]
    for w_ in en.split():
        if len(" ".join(rows[-1]+[w_]))>24 and rows[-1]: rows.append([])
        rows[-1].append(w_)
    fs=56 if len(rows)<=2 else 48; lh=fs*1.25; hgt=60+lh*len(rows)
    k=eout(lt/0.12); s=0.92+0.08*k
    o=[f'<g transform="translate(540,{110+hgt/2}) scale({s}) translate(-540,{-(110+hgt/2)})" opacity="{0.3+0.7*k}">',
       f'<rect x="70" y="110" width="940" height="{hgt}" rx="30" fill="#fff" stroke="{K}" stroke-width="8"/>']
    for j,r in enumerate(rows):
        parts=[]
        for w_ in r:
            core=w_.strip("!.,?:—")
            col="#E2232E" if (core.isupper() and len(core)>2) else K
            parts.append(f'<tspan fill="{col}">{esc(w_)}</tspan>')
        o.append(f'<text x="540" y="{110+30+fs*0.95+j*lh}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{K}">{" ".join(parts)}</text>')
    o.append('</g>')
    return "".join(o), 110+hgt

NOMES={"matchy":("MATCHY",CHARS["matchy"]["base"]),"gus":("GASSY GUS",CHARS["gus"]["shirt"])}
def name_tag(who,lt,x,y):
    nm,col=NOMES[who]; k=eout(lt/0.25)
    w=len(nm)*34+80
    return (f'<g transform="translate({x-(w+x)*(1-k):.1f},{y})"><rect x="0" y="0" width="{w}" height="78" rx="18" fill="#FFFFFF" stroke="{K}" stroke-width="7"/>'
            f'<rect x="0" y="0" width="28" height="78" rx="12" fill="{col}" stroke="{K}" stroke-width="7"/>'
            f'<text x="46" y="56" font-family="Archivo Black" font-size="40" fill="{K}">{nm}</text></g>')

# ---------------------------------------------------------------------------------
SC=0.95; FLOOR=1565
TOP_STAND=FLOOR-SC*544
MX=690; GX_END=300; DOORX=185
# braço a apontar para a câmara (mão à frente do peito) e expressões extra (só para este episódio, sem mudar o modelo)
rig.ARMS["aim"]=[(0,0),(52,26),(78,-28)]
rig.ARMS["laughbelly"]=[(0,0),(30,62),(-30,96)]
rig.FRONT.update({"laughbelly"})
E["glare_l"]=dict(open=0.78,lid=0.32,pup=(-13,3),ps=0.85,brow=(20,-8),mouth="grit",fx=["vein"])
E["holdin"]=dict(open=1.25,lid=0.0,pup=(-9,0),ps=0.45,brow=(-22,-24),mouth="pout",fx=["sweat","blush_big"])
E["shake_calm"]=dict(open=1.08,lid=0.05,pup=(-6,0),ps=0.45,brow=(22,-14),mouth="grit_smile",fx=["vein","sweat"])
_mixc=set()
def arms_mix(a,b,t):
    if t<=0.001 or a==b: return a
    if t>=0.999: return b
    A,B=rig.ARMS[a],rig.ARMS[b]
    key=f"mx_{a}_{b}_{int(t*20)}"
    if key not in rig.ARMS:
        rig.ARMS[key]=[(lerp(p[0],q[0],t),lerp(p[1],q[1],t)) for p,q in zip(A,B)]
        if (t>0.5 and b in rig.FRONT) or (t<=0.5 and a in rig.FRONT): rig.FRONT.add(key)
    return key

def T_of(i): return [x for x in timeline if x["id"]==i][0]
def seg_at(tt):
    cur=timeline[0]
    for T in timeline:
        if tt>=T["t0"]: cur=T
    return cur
def S(i,dt=0.0): return T_of(i)["t0"]+dt

# ---- chama do Matchy: cresce a cada bufa (escalada visível) -----------------------
FL={"k":1.0,"t":0.0}
_flame_plus=rig._flame
def flame_scaled(hx,hy,e):
    if FL["k"]<=0: return ''
    k=FL["k"]*(1+0.05*math.sin(FL["t"]*23)+0.03*math.sin(FL["t"]*37))
    cx,cy=hx,hy-112
    return f'<g transform="translate({cx},{cy}) scale({k:.3f}) translate({-cx},{-cy})">{_flame_plus(hx,hy,"neutral")}</g>'
rig._flame=flame_scaled
def flame_k(tt):
    pts=[(0,1.3),(S("l3",-0.6),1.3),(S("f1",0.1),1.3),(S("f1",0.35),1.6),(S("l4"),1.65),(S("l4b",0.4),1.75),(S("f2",0.55),1.8),(S("f2",0.85),2.4),
         (S("l5"),2.4),(S("pip",0.15),2.45),(S("pip",0.45),2.6),(S("l6"),2.65),(S("boom"),3.0)]
    if tt>=S("boom"): return 0.0
    for (a,ka),(b,kb) in zip(pts,pts[1:]):
        if a<=tt<b: return lerp(ka,kb,ease((tt-a)/max(1e-6,b-a)))
    return pts[-1][1]

def agenda():
    A={}
    A["matchy"]=[(0,"determined",("hips","aim")),(S("l1b",0.8),"angry",("hips","aim")),
        (S("l3",-0.6),"fakecalm",("hips","hips")),(S("l3"),"glare_l",("hips","hips")),(S("f1",0.15),"shocked",("down","down")),
        (S("l4"),"angry",("clench","clench")),(S("l4b"),"angry",("clench","clench")),(S("f2"),"glare_l",("clench","clench")),(S("f2",0.6),"shake_calm",("clench","clench")),
        (S("l5"),"shake_calm",("clench","clench")),(S("pip",0.12),"holdin",("nose","clench")),
        (S("l6"),"laugh",("laughbelly","laughbelly")),(S("l6",0.6),"laugh",("fist_up","laughbelly"))]
    A["gus"]=[(0,"sick",("belly","down")),(S("l3"),"sick",("belly","down")),(S("f1"),"embarrassed",("belly","down")),
        (S("l4"),"embarrassed",("belly","down")),(S("f2"),"neutral",("hold","belly")),(S("f2",0.5),"surprised",("hold","belly")),
        (S("f2",1.4),"embarrassed",("hold","belly")),(S("l5"),"embarrassed",("wave","belly")),(S("pip"),"embarrassed",("down","belly")),
        (S("l6"),"surprised",("down","belly")),(S("boom"),"shocked",("both_up","both_up")),(S("hold"),"embarrassed",("wave","belly")),
        (S("cta"),"embarrassed",("wave","belly"))]
    for c in A: A[c].insert(0,(-99,A[c][0][1],A[c][0][2]))
    return A
AG=None
def state(c,tt):
    i=max(j for j,(t0,_,_) in enumerate(AG[c]) if tt>=t0)
    t0,ex,arms=AG[c][i]; prev=AG[c][i-1][2] if i>0 else arms
    k=ease((tt-t0)/0.2)
    return ex,(arms_mix(prev[0],arms[0],k),arms_mix(prev[1],arms[1],k))

# ---------------------------------------------------------------------------------
# CENÁRIO NOVO — "elevador" (S07 v2): cabine vista de frente, portas ao fundo, tudo inteiro no ecrã.
BACK_FLOOR=1300           # linha de chão junto à parede do fundo (perspetiva)
BW0,BW1,BT=150,930,380    # parede do fundo: x0, x1, topo
DOOR_X0,DOOR_X1,DOOR_T=380,700,800
ROCKET=lambda: (S("f2",0.55),1.4)     # a bufa-trompete dispara o elevador: 3 -> 99 andares
def floor_num(tt):
    a,d=ROCKET()
    if tt<S("l3",-0.5): return "2"
    if tt<a: return "3"
    if tt<S("boom"): return str(min(99,int(3+96*ease((tt-a)/d))))
    return "?"
def elevator_bg(tt,uid,door=0.0,flick=1.0):
    o=[]
    o.append(f'<defs><linearGradient id="st{uid}" x1="0" y1="0" x2="1" y2="0">'
             f'<stop offset="0" stop-color="#AEB7BD"/><stop offset=".25" stop-color="#D9DFE3"/><stop offset=".5" stop-color="#B8C1C7"/><stop offset=".75" stop-color="#E3E8EB"/><stop offset="1" stop-color="#A9B2B8"/></linearGradient>'
             f'<linearGradient id="sw{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8E979D"/><stop offset="1" stop-color="#BCC4C9"/></linearGradient>'
             f'<linearGradient id="sw2{uid}" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#8E979D"/><stop offset="1" stop-color="#BCC4C9"/></linearGradient>'
             f'<linearGradient id="fl{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5B4B43"/><stop offset="1" stop-color="#3E322C"/></linearGradient>'
             f'<linearGradient id="hall{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6E7C8"/><stop offset="1" stop-color="#E9D2A6"/></linearGradient>'
             f'<radialGradient id="lg{uid}" cx=".5" cy="0" r=".9"><stop offset="0" stop-color="#FFF8DC" stop-opacity=".55"/><stop offset="1" stop-color="#FFF8DC" stop-opacity="0"/></radialGradient>'
             f'<radialGradient id="vg{uid}" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".30"/></radialGradient></defs>')
    # teto (trapézio) com painel de luz
    o.append(f'<path d="M0,0 H{W} L{BW1},{BT} H{BW0}Z" fill="#E8ECEE" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M260,90 H820 L760,300 H320Z" fill="#FFFBE8" stroke="{K}" stroke-width="6" opacity="{0.55+0.45*flick:.2f}"/>')
    o.append(''.join(f'<path d="M{300+j*60},{90+0} L{338+j*48},300" stroke="#E7DFC0" stroke-width="4"/>' for j in range(9)))
    # paredes laterais
    o.append(f'<path d="M0,0 L{BW0},{BT} V{BACK_FLOOR} L0,{H}Z" fill="url(#sw{uid})" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M{W},0 L{BW1},{BT} V{BACK_FLOOR} L{W},{H}Z" fill="url(#sw2{uid})" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>')
    # painéis das paredes laterais (linhas de perspetiva)
    for k in (0.35,0.7):
        o.append(f'<path d="M{BW0*k:.0f},{BT*k:.0f} L{BW0*k:.0f},{BACK_FLOOR+(H-BACK_FLOOR)*(1-k):.0f}" stroke="#7F888E" stroke-width="4"/>')
        xr=W-(W-BW1)*k
        o.append(f'<path d="M{xr:.0f},{BT*k:.0f} L{xr:.0f},{BACK_FLOOR+(H-BACK_FLOOR)*(1-k):.0f}" stroke="#7F888E" stroke-width="4"/>')
    # corrimão das paredes laterais
    o.append(f'<path d="M14,1270 L{BW0},1080" stroke="#D7B24A" stroke-width="16" stroke-linecap="round"/><path d="M14,1270 L{BW0},1080" stroke="{K}" stroke-width="4" opacity=".5"/>')
    o.append(f'<path d="M{W-14},1270 L{BW1},1080" stroke="#D7B24A" stroke-width="16" stroke-linecap="round"/>')
    # painel de botões (parede esquerda), inteiro
    o.append(f'<path d="M40,800 L112,830 V1050 L40,1040Z" fill="#2F3438" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    for j in range(4):
        for i in range(2):
            on=(j==1 and i==0)
            o.append(f'<ellipse cx="{58+i*34}" cy="{860+j*44+i*6}" rx="11" ry="13" fill="{"#FFB52E" if on else "#C9CED2"}" stroke="{K}" stroke-width="3"/>')
    # parede do fundo em aço escovado
    o.append(f'<rect x="{BW0}" y="{BT}" width="{BW1-BW0}" height="{BACK_FLOOR-BT}" fill="url(#st{uid})" stroke="{K}" stroke-width="7"/>')
    o.append(''.join(f'<path d="M{x},{BT} V{BACK_FLOOR}" stroke="#9AA3A9" stroke-width="4"/>' for x in (290,790)))
    # portas (o corredor aparece quando abrem)
    dw=DOOR_X1-DOOR_X0; half=dw/2; op=door*half
    o.append(f'<rect x="{DOOR_X0}" y="{DOOR_T}" width="{dw}" height="{BACK_FLOOR-DOOR_T}" fill="url(#hall{uid})"/>')
    if tt>=S("boom"):   # andar 99: as portas abrem para o céu
        o.append(f'<rect x="{DOOR_X0}" y="{DOOR_T}" width="{dw}" height="{BACK_FLOOR-DOOR_T}" fill="#7EC8FF"/>'
                 f'<g fill="#FFFFFF" stroke="{K}" stroke-width="4"><ellipse cx="{DOOR_X0+90}" cy="{DOOR_T+130}" rx="60" ry="26"/><ellipse cx="{DOOR_X0+230}" cy="{DOOR_T+260}" rx="70" ry="28"/><ellipse cx="{DOOR_X0+120}" cy="{DOOR_T+400}" rx="55" ry="22"/></g>'
                 f'<path d="M{DOOR_X0+250},{DOOR_T+90} l14,-8 14,8 -14,-4z" fill="{K}"/>')
    else:
        o.append(f'<rect x="{DOOR_X0+40}" y="{DOOR_T+90}" width="120" height="150" fill="#9FD8FF" stroke="{K}" stroke-width="5"/>'
             f'<path d="M{DOOR_X1-80},{BACK_FLOOR} v-70 q-30,-60 0,-120 q30,60 0,120" fill="#3E8E41" stroke="{K}" stroke-width="4"/>'
             f'<rect x="{DOOR_X1-100}" y="{BACK_FLOOR-60}" width="40" height="60" fill="#D9774A" stroke="{K}" stroke-width="4"/>')
    for sd,x0 in ((-1,DOOR_X0),(1,DOOR_X0+half)):
        xx=x0+sd*op
        o.append(f'<rect x="{xx:.0f}" y="{DOOR_T}" width="{half:.0f}" height="{BACK_FLOOR-DOOR_T}" fill="#C6CDD2" stroke="{K}" stroke-width="6"/>'
                 f'<path d="M{xx+half*0.2:.0f},{DOOR_T+20} V{BACK_FLOOR-20}" stroke="#E6EBEE" stroke-width="10" opacity=".8"/>')
    o.append(f'<rect x="{DOOR_X0-14}" y="{DOOR_T-14}" width="{dw+28}" height="{BACK_FLOOR-DOOR_T+14}" fill="none" stroke="#7A8389" stroke-width="16"/>'
             f'<rect x="{DOOR_X0-22}" y="{DOOR_T-22}" width="{dw+44}" height="{BACK_FLOOR-DOOR_T+22}" fill="none" stroke="{K}" stroke-width="6"/>')
    # mostrador do andar
    n=floor_num(tt); blink_=(n=="?" and (tt*6)%1<0.5)
    o.append(f'<rect x="440" y="650" width="200" height="104" rx="14" fill="#1E2226" stroke="{K}" stroke-width="7"/>'
             f'<path d="M470,{722} l22,-36 22,36z" fill="#FF4F3E"/>'
             f'<text x="590" y="734" text-anchor="middle" font-family="Archivo Black" font-size="78" fill="#FF4F3E" opacity="{0.25 if blink_ else 1}">{n}</text>')
    # cartaz "NO FLAMES" (piada com o Matchy) e cartaz de capacidade
    o.append(f'<g transform="translate(770,470)"><rect x="0" y="0" width="130" height="150" rx="10" fill="#FFFFFF" stroke="{K}" stroke-width="6"/>'
             f'<circle cx="65" cy="62" r="40" fill="none" stroke="#E2232E" stroke-width="9"/><path d="M65,36 q-18,22 -6,40 q-14,-4 -10,-18 M65,36 q20,24 4,44" fill="#FF8A1F" stroke="{K}" stroke-width="3"/>'
             f'<path d="M37,34 L93,90" stroke="#E2232E" stroke-width="9"/>'
             f'<text x="65" y="135" text-anchor="middle" font-family="Archivo Black" font-size="20" fill="{K}">NO FLAMES</text></g>')
    o.append(f'<g transform="translate(185,480)"><rect x="0" y="0" width="120" height="96" rx="8" fill="#FFFFFF" stroke="{K}" stroke-width="5"/>'
             f'<text x="60" y="40" text-anchor="middle" font-family="Archivo Black" font-size="24" fill="{K}">MAX</text>'
             f'<text x="60" y="78" text-anchor="middle" font-family="Archivo Black" font-size="30" fill="{K}">4 👤</text></g>')
    # corrimão do fundo
    o.append(f'<path d="M{BW0+10},1110 H{BW1-10}" stroke="#D7B24A" stroke-width="18" stroke-linecap="round"/><path d="M{BW0+10},1118 H{BW1-10}" stroke="#A8862E" stroke-width="5"/>')
    o.append(''.join(f'<path d="M{x},1110 v26" stroke="#A8862E" stroke-width="10"/>' for x in (200,880)))
    # rodapé
    o.append(f'<rect x="{BW0}" y="{BACK_FLOOR-26}" width="{BW1-BW0}" height="26" fill="#6C757B"/><path d="M{BW0},{BACK_FLOOR-26} H{BW1}" stroke="{K}" stroke-width="5"/>')
    return "".join(o)

def floor_bg(uid,flick=1.0):
    o=[f'<path d="M{BW0},{BACK_FLOOR} H{BW1} L{W},{H} H0Z" fill="url(#fl{uid})" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>']
    # ladrilhos em perspetiva
    for j in range(1,8):
        xb=BW0+(BW1-BW0)*j/8; xf=W*j/8
        o.append(f'<path d="M{xb:.0f},{BACK_FLOOR} L{xf:.0f},{H}" stroke="#00000035" stroke-width="4"/>')
    for k in (0.12,0.28,0.48,0.74):
        y=BACK_FLOOR+(H-BACK_FLOOR)*k; x0=BW0*(1-k); x1=BW1+(W-BW1)*k
        o.append(f'<path d="M{x0:.0f},{y:.0f} H{x1:.0f}" stroke="#00000035" stroke-width="4"/>')
    # tapete da cabine
    o.append(f'<path d="M250,1420 H830 L900,1700 H180Z" fill="#7B2D3A" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M280,1445 H800 L860,1675 H220Z" fill="none" stroke="#C9A24A" stroke-width="5"/>')
    # brilho da luz do teto no chão
    o.append(f'<ellipse cx="540" cy="1480" rx="420" ry="140" fill="#FFF3C4" opacity="{0.10*flick:.2f}"/>')
    return "".join(o)

def phone_item(tt):
    # o telemóvel do Gus no chão; ele baixa-se para o apanhar na bufa 2
    a=S("f2",0.45)
    if tt<S("l3",1.0) or tt>=a: return ''
    return f'<g transform="rotate(-12 380 1590)"><rect x="350" y="1576" width="62" height="30" rx="8" fill="#222" stroke="{K}" stroke-width="5"/><rect x="358" y="1582" width="40" height="18" rx="3" fill="#4FB3FF"/></g>'

# ---------------------------------------------------------------------------------
def actor3(c,expr,arms,legs,tt,m=0.0,uid="a",cx=0,top=0,blink_off=0.0,shake=0.0,sq=(1.0,1.0),bob=True,breath=1.0,rot=0.0):
    C=CHARS[c]; b,hands,jy=rig.body(c,0,322,arms,legs)
    hx,hy=0,C["hyo"]
    bl=((tt+blink_off)%3.6)<0.09 and expr not in("shocked","pop","holdin")
    behind=C["acc"](hx,hy,expr,False) if C["acc"] else ""
    f=rig.face(c,expr,hx,hy,m,uid,back=False,blink=bl)
    pr=rig.props(c,hands,arms,322,0)
    extra=''
    if c=="gus" and tt>=S("f2",0.45) and tt<S("boom"):
        px,py=hands[0]   # segura o comando
        extra=f'<g transform="rotate(-20 {px} {py})"><rect x="{px-14}" y="{py-6}" width="28" height="64" rx="10" fill="#333" stroke="{K}" stroke-width="5"/><circle cx="{px}" cy="{py+12}" r="5" fill="#FF4F5E"/></g>'+rig._hand(px,py,C["skin"])
    if c=="matchy" and arms[1]=="aim":
        px,py=hands[1]; extra+=rig_plus._hand(px,py,C["skin"],22,(0.35,-1),"point")   # dedo a apontar para quem vê
    sx=shake*math.sin(tt*57)
    yb=(-3*math.sin(tt*2.4+blink_off)*breath-3*mnum(m)) if bob else 0
    sqx,sqy=sq; foot=544
    inner=f'<g transform="translate(0,{jy})">{behind}{b}{pr}{extra}{f}</g>'
    return f'<g transform="translate({cx+sx:.1f},{top+yb:.1f}) scale({SC}) translate(0,{foot}) rotate({rot:.1f} 0 {foot}) scale({sqx:.3f},{sqy:.3f}) translate(0,{-foot})">{inner}</g>'

def cloud(cx,cy,r,op,col="#B9D77A",edge="#6E8C2E"):
    return (f'<g opacity="{op:.2f}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{edge}" stroke-width="6"/>'
            f'<circle cx="{cx+r*0.8}" cy="{cy+r*0.15}" r="{r*0.78}" fill="{col}" stroke="{edge}" stroke-width="6"/>'
            f'<circle cx="{cx-r*0.75}" cy="{cy+r*0.2}" r="{r*0.7}" fill="{col}" stroke="{edge}" stroke-width="6"/>'
            f'<circle cx="{cx+r*0.1}" cy="{cy-r*0.55}" r="{r*0.6}" fill="{col}" stroke="{edge}" stroke-width="6"/></g>')
def onoma(txt,x,y,lt,size=64,rot=-8,col="#7BC26A",dur=0.9):
    if lt<0 or lt>dur: return ''
    k=eout(lt/0.12); op=1.0 if lt<dur-0.25 else max(0,(dur-lt)/0.25)
    return (f'<g transform="translate({x},{y-20*lt}) rotate({rot}) scale({0.6+0.4*k:.2f})" opacity="{op:.2f}">'
            f'<text x="0" y="0" text-anchor="middle" font-family="Archivo Black" font-size="{size}" fill="{col}" stroke="{K}" stroke-width="5" paint-order="stroke">{txt}</text></g>')

def fart_fx(tt,gx,view="front"):
    o=[]; hipx=gx-70 if view!="costas" else gx+20; hipy=FLOOR-SC*300
    a=S("f1",0.02); lt=tt-a
    if 0<=lt<1.6:
        r=30+40*eout(lt/0.4); o.append(cloud(max(100,hipx-40-20*lt),hipy-30-40*lt,r,max(0,0.9-lt/1.8)))
    o.append(onoma("PFFT!",gx-40,hipy-470,tt-a,64,-8))
    a=S("f2",0.55); lt=tt-a
    if 0<=lt<2.4:
        for j in range(3):
            r=(46+22*j)*eout(lt/0.5); o.append(cloud(max(110,hipx-30-35*j-25*lt),hipy-30-60*j-40*lt,r,max(0,0.95-lt/2.6)))
        if lt<1.2: o.append(''.join(f'<path d="M{hipx-40},{hipy+dy} h-{90+40*j}" stroke="{K}" stroke-width="6" stroke-linecap="round" opacity="{0.8*(1-lt/1.2):.2f}"/>' for j,dy in enumerate((-30,0,30))))
    o.append(onoma("BRRRAAAP!",gx+40,hipy-345,tt-a,86,-5,"#9BD24A",1.4))   # mais baixo: o mostrador (3 -> 99) tem de se ver
    a=S("pip",0.08); lt=tt-a
    if 0<=lt<1.0: o.append(cloud(hipx-30,hipy-10-20*lt,14+8*eout(lt/0.3),max(0,0.9-lt)))
    o.append(onoma("pip.",gx-110,hipy-60,tt-a,44,-4,"#C9E68A",0.8))
    return "".join(o)

def explosion(tt):
    a=S("boom"); lt=tt-a
    if lt<0: return '',''
    cx,cy=MX,FLOOR-SC*340
    o=[]; over=''
    if lt<0.55:
        k=eout(lt/0.3); op=1.0 if lt<0.3 else max(0,1-(lt-0.3)/0.25)
        for j,(rr,col) in enumerate(((420,"#F2461C"),(320,"#FF9A1F"),(210,"#FFE27A"))):
            n=14; pts=[]
            for i in range(2*n):
                ang=math.pi*i/n+0.2*j; R=rr*k*(1.0 if i%2==0 else 0.62)
                pts.append(f"{cx+R*math.cos(ang):.0f},{cy+R*math.sin(ang)*0.9:.0f}")
            o.append(f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="{K}" stroke-width="{8 if j==0 else 0}" stroke-linejoin="round" opacity="{op:.2f}"/>')
        o.append(f'<text x="{cx}" y="{cy+40}" text-anchor="middle" font-family="Archivo Black" font-size="{150*k:.0f}" fill="#FFFFFF" stroke="{K}" stroke-width="8" paint-order="stroke" opacity="{op:.2f}">BOOM!</text>')
    # faíscas e fumo
    rr_=random.Random(11)
    for j in range(16):
        ang=rr_.uniform(0,2*math.pi); sp=rr_.uniform(380,720); x=cx+math.cos(ang)*sp*lt; y=cy+math.sin(ang)*sp*lt+500*lt*lt
        if lt<0.9 and 60<x<1020 and 300<y<FLOOR: o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{9*(1-lt):.1f}" fill="#FFC23A" stroke="{K}" stroke-width="3"/>')
    if lt<0.12: over=f'<rect width="{W}" height="{H}" fill="#FFFFFF" opacity="{1-lt/0.12:.2f}"/>'
    return "".join(o),over

def ash(tt,m=0.0):
    a=S("boom",0.25)
    if tt<a: return ''
    k=eout((tt-a)/0.25); x=MX; y=FLOOR
    o=[f'<ellipse cx="{x}" cy="{y+12}" rx="{170*k:.0f}" ry="20" fill="#00000035"/>',
       f'<path d="M{x-170*k:.0f},{y+10} Q{x-120*k:.0f},{y-90*k:.0f} {x-30*k:.0f},{y-150*k:.0f} Q{x},{y-175*k:.0f} {x+40*k:.0f},{y-145*k:.0f} Q{x+130*k:.0f},{y-80*k:.0f} {x+170*k:.0f},{y+10} Z" fill="#6E6A66" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>',
       ''.join(f'<circle cx="{x+dx*k:.0f}" cy="{y+dy*k:.0f}" r="7" fill="#4A4642"/>' for dx,dy in ((-90,-30),(60,-60),(-20,-100),(110,-10),(-130,0),(20,-20)))]
    if k>0.9:
        bl=(tt%3.1)<0.1
        ey=y-95
        for sd in (-1,1):
            ex=x+sd*34
            if bl: o.append(f'<path d="M{ex-18},{ey} h36" stroke="{K}" stroke-width="7" stroke-linecap="round"/>')
            else: o.append(f'<ellipse cx="{ex}" cy="{ey}" rx="20" ry="22" fill="#FFFFFF" stroke="{K}" stroke-width="6"/><circle cx="{ex+3}" cy="{ey+5}" r="9" fill="{K}"/>'
                           f'<path d="M{ex-22},{ey-10} q22,-10 44,4" fill="#6E6A66" stroke="{K}" stroke-width="5"/>')   # pálpebras meio fechadas (deadpan)
        mm=mnum(m)
        if mm>0.1: o.append(f'<ellipse cx="{x}" cy="{y-40}" rx="{16+10*mm:.0f}" ry="{5+16*mm:.0f}" fill="#2A1A16" stroke="{K}" stroke-width="5"/>')
        else: o.append(f'<path d="M{x-22},{y-40} h44" stroke="{K}" stroke-width="7" stroke-linecap="round"/>')
        # fumo a subir + brasa
        for j in range(3):
            ph=((tt-a)*0.7+j*0.33)%1.0
            o.append(f'<path d="M{x-20+j*22},{y-160-ph*220} q-22,-30 4,-58 q24,-26 0,-56" stroke="#9A9A9A" stroke-width="{12-6*ph:.0f}" fill="none" stroke-linecap="round" opacity="{0.7*(1-ph):.2f}"/>')
        o.append(f'<circle cx="{x+8}" cy="{y-160}" r="{7+2*math.sin(tt*9):.1f}" fill="#FF7A2E" stroke="{K}" stroke-width="3"/>')
    return "".join(o)

def camera(content,fx,fy,z=1.0,shake=0.0,tt=0.0):
    z=max(1.0,min(1.05,z)); vw,vh=W/z,H/z
    x0=min(max(fx-vw/2,0),W-vw); y0=min(max(fy-vh/2,0),H-vh)
    m=(W-vw)/2; sx=max(-m,min(m,shake*math.sin(tt*61))) if z>1.001 else 0; sy=max(-m,min(m,shake*math.cos(tt*47))) if z>1.001 else 0
    x0=min(max(x0+sx,0),W-vw); y0=min(max(y0+sy,0),H-vh)
    return f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="{x0:.1f} {y0:.1f} {vw:.1f} {vh:.1f}">{content}</svg>'

def actor_any(c,view,expr,arms,legs,tt,m=0.0,uid="a",cx=0,floor=FLOOR,scl=None,blink_off=0.0,shake=0.0,sq=(1.0,1.0),bob=True,breath=1.0,rot=0.0,phase=None,flip=False):
    """Corpo de frente (actor3) ou vistas do rig2 (perfil, costas, a andar), sempre com a mesma folha de modelo."""
    global SC
    scl=scl or SC
    top=floor-scl*544
    if legs=="crouch": top+=scl*30            # agachado: o corpo desce, os pés ficam no chão
    if view=="front":
        old=SC; SC=scl
        try: return actor3(c,expr,arms,legs,tt,m,uid,cx,top,blink_off,shake,sq,bob,breath,rot)
        finally: SC=old
    bl=((tt+blink_off)%3.6)<0.09
    g=rig2.pose2(c,view,expr,0,0,m,uid=uid,phase=phase,flip=flip,blink=bl)
    sx=shake*math.sin(tt*57); yb=(-3*math.sin(tt*2.4+blink_off)*breath) if bob else 0
    sqx,sqy=sq; foot=544
    return f'<g transform="translate({cx+sx:.1f},{top+yb:.1f}) scale({scl}) translate(0,{foot}) rotate({rot:.1f} 0 {foot}) scale({sqx:.3f},{sqy:.3f}) translate(0,{-foot})">{g}</g>'

def gus_pos(tt):
    """O Gus entra pelas portas do fundo e anda (de perfil) até à frente, à esquerda. Devolve x, chão, escala, a andar?"""
    a=S("l3",-0.3); b=S("l3",1.0)
    if tt<a: return None
    k=ease((tt-a)/(b-a))
    x=lerp(540,GX_END,k); fl=lerp(BACK_FLOOR+8,FLOOR,k); sc=lerp(0.80,SC,k)
    return x,fl,sc,(tt<b)

def doors(tt):
    o0=S("l3",-0.55)
    if tt<o0: return 0.0
    if tt<S("l3",1.1): return ease((tt-o0)/0.3)
    if tt<S("cta",0.0): return 1-ease((tt-S("l3",1.1))/0.4)
    return ease((tt-S("cta"))/0.3)        # no fim as portas voltam a abrir (o Gus pode fugir... e o vídeo recomeça)

def scene(tt):
    T=seg_at(tt); sid=T["id"]; lt=tt-T["t0"]; dur=T["t1"]-T["t0"]; k=lt/max(dur,1e-6)
    uid="u"
    flick=1.0
    a2=S("f2",0.55)
    if a2<=tt<a2+0.6: flick=0.35 if int((tt-a2)*14)%2 else 1.0          # a luz pisca com a bufa-trompete
    if S("boom")<=tt<S("boom",0.5): flick=0.3 if int((tt-S("boom"))*16)%2 else 1.0
    W_=[elevator_bg(tt,uid,doors(tt),flick),floor_bg(uid,flick),phone_item(tt)]
    ra,rd=ROCKET(); g=0.0
    if ra<=tt<ra+rd: g=math.sin(math.pi*(tt-ra)/rd)          # força G: 0 -> 1 -> 0
    if g>0:   # linhas de velocidade nas paredes laterais (o elevador sobe a disparar)
        for j in range(10):
            yy=((tt-ra)*2600+j*260)%1500+260; xx=[30,70,110,960,1010,1050,40,1040,90,990][j]
            W_.append(f'<path d="M{xx},{yy:.0f} v{90+60*g:.0f}" stroke="#4E5A62" stroke-width="9" stroke-linecap="round" opacity="{0.8*g:.2f}"/>')
    # ---- Gus
    gp=gus_pos(tt); FX_TOP=""
    if gp:
        x,fl,gsc,walking=gp
        exG,armsG=state("gus",tt); mG=mouth_at(T,"gus",tt) if sid in("l3","l5") else 0.0
        legs="stand"; sq=(1,1); shG=0; view="front"; ph=None; flip=False
        if walking: view="a andar"; ph=(tt*1.7)%1.0; flip=True; exG="sick"
        if sid=="f1": sq=(1.08,0.93) if lt<0.15 else ((0.96,1.05) if lt<0.3 else (1,1))
        if sid=="f2":
            if 0.15<lt<1.5: legs="crouch"
            if 0.55<lt<0.8: sq=(1.07,0.92); shG=4
        if sid=="pip": view="costas"; sq=(1.03,0.97) if 0.05<lt<0.25 else (1,1)
        if sid=="boom": shG=6*(1-min(1,lt/0.5)); x=x-60*eout(lt/0.3)
        if tt>=S("boom") and not sid=="boom": x=x-60
        if view=="front":
            if mG and armsG[1]=="belly": armsG=(arms_mix("wave","talk",0.5+0.5*math.sin(tt*6)) if sid=="l5" else armsG[0],armsG[1])
            if tt>=S("hold"): armsG=(arms_mix("wave","talk",0.5+0.5*math.sin(tt*14)),armsG[1])   # abana a mão (o cheiro)
        if g>0: sq=(sq[0]*(1+0.14*g),sq[1]*(1-0.18*g))
        W_.append(f'<ellipse cx="{x:.0f}" cy="{fl+12:.0f}" rx="{130*gsc/SC:.0f}" ry="16" fill="#00000040"/>'+
                  actor_any("gus",view,exG,armsG,legs,tt,mG,"gs",x,fl,gsc,0.9,shake=shG,sq=sq,bob=not walking,phase=ph,flip=flip))
        FX_TOP=fart_fx(tt,x,view)
    # ---- Matchy / cinza
    FL["t"]=tt; FL["k"]=flame_k(tt)
    if tt<S("boom",0.25):
        exM,armsM=state("matchy",tt); mM=mouth_at(T,"matchy",tt) if sid in("l1","l1b","l2","l4","l4b","l6","l7") else 0.0
        legs="stand"; sq=(1,1); sh=0; rot=0.0; view="front"; flip=False
        if sid in("l1","l1b"): sh=2*(1-k)
        if sid in("l4","l4b"): view="lado"; flip=True; exM="angry"          # vira-se para o Gus: "Not. Funny."
        if sid in("f2","l5","pip"): sh=2.5 if (sid!="f2" or lt>0.55) else 0
        if sid=="f1" and lt<0.25: sq=(0.95,1.06)
        if sid=="pip" and lt>0.12: legs="tiptoe"                              # aguenta-se em bicos de pés
        if sid=="l6":
            sh=4; rot=-7-5*math.sin(tt*13)          # inclina-se para o lado do Gus (nada sai do quadro); sq=(1.04,0.95) if (tt*8)%1<0.5 else (0.98,1.02)
            if lt>0.5: legs="crouch"                                          # dobra-se a rir
        if sid=="boom": sq=(1+0.4*eout(lt/0.25),1+0.3*eout(lt/0.25)); sh=8
        if g>0: sq=(sq[0]*(1+0.14*g),sq[1]*(1-0.18*g)); sh=max(sh,6*g)
        if view=="front" and mM and armsM[1] in("hips",): armsM=(armsM[0],arms_mix("hips","talk",0.5+0.5*math.sin(tt*6)))
        W_.append(f'<ellipse cx="{MX}" cy="{FLOOR+12}" rx="115" ry="16" fill="#00000040"/>'+actor_any("matchy",view,exM,armsM,legs,tt,mM,"mt",MX,FLOOR,SC,1.1,shake=sh,sq=sq,rot=rot,flip=flip))
    else:
        mA=mouth_at(T,"matchy",tt) if sid=="l7" else 0.0
        W_.append(ash(tt,mA))
    W_.append(FX_TOP)                                                      # bufas e onomatopeias por cima das personagens
    if sid=="l6":                                                          # o riso lê-se sem som
        for j,(dx,dy,r) in enumerate(((-150,-560,-12),(130,-610,10),(-40,-700,-4))):
            W_.append(onoma("HA!",MX+dx,FLOOR+dy,lt-0.15*j,70-6*j,r,"#FFD23F",1.6))
    exp,over=explosion(tt); W_.append(exp)
    if tt>=S("boom"):
        kk=ease((tt-S("boom"))/0.3)
        W_.append(f'<rect width="{W}" height="{H}" fill="#3A2418" opacity="{0.22*kk:.2f}"/>'
                  f'<ellipse cx="{MX}" cy="{FLOOR-60}" rx="300" ry="200" fill="#FFB36B" opacity="{0.12*kk:.2f}"/>')
    if flick<1: W_.append(f'<rect width="{W}" height="{H}" fill="#0B0F1A" opacity="{0.35*(1-flick):.2f}"/>')
    W_.append(f'<rect width="{W}" height="{H}" fill="url(#lg{uid})"/>')
    W_.append(f'<rect width="{W}" height="{H}" fill="url(#vg{uid})"/>')
    W_.append(over)
    return "".join(W_),T,sid,lt,dur,k

def cta_card(tt):
    a=S("cta"); lt=tt-a
    if lt<0: return ''
    k=eout(lt/0.2); p=0.5+0.5*math.sin(tt*9)
    return (f'<g transform="translate(540,640) scale({0.7+0.3*k:.3f}) rotate(-2)" opacity="{min(1,lt/0.12):.2f}">'
            f'<rect x="-420" y="-200" width="840" height="400" rx="40" fill="#FFFFFF" stroke="{K}" stroke-width="10"/>'
            f'<text x="0" y="-70" text-anchor="middle" font-family="Archivo Black" font-size="84" fill="{K}">Did <tspan fill="#E2232E">YOU</tspan> laugh?</text>'
            f'<g transform="translate(-170,60) scale({1+0.05*p:.3f})"><rect x="-130" y="-56" width="260" height="112" rx="56" fill="#4CD964" stroke="{K}" stroke-width="8"/><text x="0" y="24" text-anchor="middle" font-family="Archivo Black" font-size="64" fill="#FFFFFF" stroke="{K}" stroke-width="3" paint-order="stroke">YES</text></g>'
            f'<g transform="translate(170,60) scale({1+0.05*(1-p):.3f})"><rect x="-130" y="-56" width="260" height="112" rx="56" fill="#E2232E" stroke="{K}" stroke-width="8"/><text x="0" y="24" text-anchor="middle" font-family="Archivo Black" font-size="64" fill="#FFFFFF" stroke="{K}" stroke-width="3" paint-order="stroke">NO</text></g>'
            f'<text x="0" y="170" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="44" fill="{K}">Comment below</text></g>'
            f'<path d="M540,{860+10*p:.0f} v70 m-34,-34 l34,34 34,-34" stroke="{K}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

def frame(f):
    tt=f/FPS; world,T,sid,lt,dur,k=scene(tt)
    P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW]
    cams={"l1":(MX,1150,1.0,0),"l1b":(MX,1150,1.0+0.03*ease(k),0),"l4b":(MX,1100,1.04,2*(1-min(1,lt/0.3))),"l3":(420,1150,1.0+0.02*ease(k),0),"f1":(480,1150,1.02,2*(1-min(1,lt/0.3))),
          "l4":(MX,1100,1.03,0),"f2":(500,1150,1.0+0.03*ease(k),3*(1-min(1,max(0,lt-0.55)/0.4)) if lt>0.55 else 0),"l5":(420,1150,1.02,0),
          "pip":(MX,1100,1.0+0.03*ease(k),0),"l6":(600,1100,1.03,4),"boom":(MX,1100,1.05,10*(1-min(1,lt/0.6))),"hold":(MX,1200,1.03,0),
          "l7":(MX,1200,1.04,0),"cta":(540,960,1.0,0)}
    fx_,fy_,z,sh=cams.get(sid,(540,960,1.0,0))
    P.append(camera(world,fx_,fy_,z,sh,tt))
    cap=T.get("en"); bottom=110
    if cap:
        c_,bottom=caption(cap,1.0 if T['id'] in('l1','l1b','l4b') else lt); P.append(c_)
    tag={"l1":"matchy","l1b":"matchy","l4b":"matchy","l3":"gus","l4":"matchy","l5":"gus","l6":"matchy","l7":"matchy"}.get(sid)
    if tag: P.append(name_tag(tag,1.0 if sid in("l1","l1b","l4b") else lt,70,bottom+14))
    if sid=="cta": P.append(cta_card(tt))
    P.append('</svg>')
    return "".join(P)
AG=agenda()

def render(a,b):
    for f in range(a,b):
        p=os.path.join(OUT,f'_f{a}.svg'); open(p,'w').write(frame(f))
        subprocess.run(['rsvg-convert','-w',str(W),'-h',str(H),p,'-o',os.path.join(FR,f'f{f:04d}.png')],check=True)

NFR=int(DUR*FPS)
if MODO=='frames':
    a=int(sys.argv[3]); b=min(int(sys.argv[4]),NFR); render(a,b); sys.exit()
if MODO=='still':
    for s in sys.argv[3:]:
        f=int(float(s)*FPS); p=os.path.join(OUT,'still.svg'); open(p,'w').write(frame(f))
        subprocess.run(['rsvg-convert','-w','540','-h','960',p,'-o',os.path.join(OUT,f'still_{float(s):05.2f}.png')],check=True)
    sys.exit()
if MODO in('storyboard','animatic'):
    # quadros-chave por beat (com tempos escolhidos à mão para mostrar a ação); animatic = quadros fixos sobre o áudio final
    keys=[(0.0,"l1 gancho"),(S("l1b",0.9),"l1b"),(S("l3",0.5),"l3 Gus entra"),(S("f1",0.25),"f1 PFFT"),
          (S("l4b",0.3),"l4 Not funny"),(S("f2",0.4),"f2 baixa-se"),(S("f2",0.9),"f2 BRRRAP"),(S("l5",0.4),"l5 Excuse me"),
          (S("pip",0.35),"pip"),(S("l6",0.5),"l6 ri-se"),(S("boom",0.12),"BOOM"),(S("l7",0.6),"l7 cinza"),(S("cta",0.5),"CTA")]
    sb=os.path.join(OUT,'sb'); os.makedirs(sb,exist_ok=True)
    for j,(t_,i) in enumerate(keys):
        p=os.path.join(sb,f'k{j:02d}.svg'); open(p,'w').write(frame(int(t_*FPS)))
        subprocess.run(['rsvg-convert','-w','540','-h','960',p,'-o',os.path.join(sb,f'k{j:02d}.png')],check=True)
    n=len(keys)
    lab=";".join(f"[{j}:v]drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='{keys[j][0]:.1f}s {keys[j][1]}':x=12:y=12:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.7[v{j}]" for j in range(n))
    ins=sum((['-i',os.path.join(sb,f'k{j:02d}.png')] for j in range(n)),[])
    cols=7
    lay="|".join(f"{(j%cols)*540}_{(j//cols)*960}" for j in range(n))
    subprocess.run(['ffmpeg','-y','-loglevel','error',*ins,'-filter_complex',lab+";"+"".join(f"[v{j}]" for j in range(n))+f"xstack=inputs={n}:layout={lay}:fill=white,scale=iw/2:-1",os.path.join(OUT,'storyboard.png')],check=True)
    if MODO=='animatic':
        lst=os.path.join(sb,'list.txt')
        with open(lst,'w') as L:
            starts=[k_[0] for k_ in keys]+[DUR]
            for j in range(n):
                L.write(f"file 'k{j:02d}.png'\nduration {starts[j+1]-starts[j]:.3f}\n")
            L.write(f"file 'k{n-1:02d}.png'\n")
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-i',os.path.join(OUT,'mix.wav'),
                        '-vf','fps=30,scale=540:960,format=yuv420p','-c:v','libx264','-crf','23','-c:a','aac','-b:a','160k','-shortest',os.path.join(OUT,'S07_v2_animatic.mp4')],check=True)
    sys.exit()
if MODO=='tudo': render(0,NFR)
nome='Palitoons_S07_If_You_Laugh_Matchy_Explodes_v2'
final=os.path.join(OUT,nome+'.mp4')
V5="highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,acompressor=threshold=-26dB:ratio=4:attack=4:release=80:makeup=3,volume=13dB,alimiter=limit=0.8:attack=0.5:release=40:level=false,asoftclip=type=tanh:threshold=0.8"
G=float(os.environ.get("MASTER_GAIN","0"))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',os.path.join(OUT,'mix.wav'),'-af',(f"volume={G}dB," if G else "")+V5,'-ar','48000',os.path.join(OUT,'master.wav')],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',os.path.join(FR,'f%04d.png'),'-i',os.path.join(OUT,'master.wav'),
 '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',final],check=True)
def ts(x): h=int(x//3600); m_=int(x%3600//60); s_=x%60; return f"{h:02d}:{m_:02d}:{int(s_):02d},{int((s_%1)*1000):03d}"
with open(os.path.join(OUT,'Palitoons_S07_legendas_PT.srt'),'w') as S_, open(os.path.join(OUT,'Palitoons_S07_legendas_EN.srt'),'w') as SE:
    n=1
    prev=None
    for T in timeline:
        if not T.get("en"): continue
        if prev is not None and prev["en"]==T["en"]:
            continue
        T=dict(T); T["t1"]=max(x["t1"] for x in timeline if x.get("en")==T["en"])
        prev=T
        S_.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T.get('pt') or T['en']}\n\n"); SE.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['en']}\n\n"); n+=1
print("DUR",round(DUR,2),"frames",NFR,final)
