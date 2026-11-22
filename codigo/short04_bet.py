# Short 04 — "Never bet against Grandpa" (Grandpa Stick vs. Matchy). 1080x1920, 30 fps.
# Uso (na pasta com kokoro-v1.0.onnx e voices-v1.0.bin):
#   HOOK=A|B python3 short04_bet.py <pasta_saida> [so_audio|still <s>|frames ini fim|final]
# Gancho A: o Avô lança a aposta no fotograma 1.  Gancho B: flash-forward da explosão (0,9 s) e depois o mesmo episódio.
import os, sys, subprocess, math, random, json
import numpy as np, soundfile as sf
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from premium import defs, K
import rig
from rig import RINGGLOW, _hand, CHARS, E
import rig2
from cenarios import fundo, frente

OUT=sys.argv[1] if len(sys.argv)>1 else 'short04'; os.makedirs(OUT,exist_ok=True)
MODO=sys.argv[2] if len(sys.argv)>2 else 'tudo'
HOOK=os.environ.get("HOOK","A")
FR=os.path.join(OUT,'frames'); os.makedirs(FR,exist_ok=True)
FPS=30; W,H=1080,1920; SR=44100; GAP=0.14
SONS=os.environ.get("SONS",os.path.join(AQUI,'..','sons'))

# expressões e braços só deste episódio
E["fakecalm"]=dict(open=1.08,lid=0.05,pup=(0,0),ps=0.5,brow=(20,-12),mouth="smile",fx=["vein","sweat"])
rig.ARMS["eat"]=[(0,0),(35,50),(-45,-79)]          # mão à boca (batata frita)
rig.ARMS["reach"]=[(0,0),(90,40),(190,126)]        # mão a esticar até ao comando do Matchy
rig.ARMS["bill"]=[(0,0),(60,-120),(50,-264)]        # mão no ar com a nota
FL=dict(boost=1.0,t=0.0)
_orig_flame=rig._flame
def _flame_live(hx,hy,e):
    base=_orig_flame(hx,hy,"angry" if e=="fakecalm" else e)
    k=FL["boost"]*(1+0.06*math.sin(FL["t"]*31)+0.04*math.sin(FL["t"]*17))
    return f'<g transform="translate({hx},{hy-118}) scale({k:.3f}) translate({-hx},{-(hy-118)})">{base}</g>'
rig._flame=_flame_live

# ---------------------------------------------------------------------------------
# Guião: (id, cena, voz, texto falado, legenda EN, legenda PT, duração se não houver fala)
SEGS=[
 ("l1","bet","03_Avo","Ten bucks says I make you explode... without one word.","10 bucks says I make you EXPLODE... without one word.","Aposto 10 paus que te faço explodir... sem dizer uma palavra.",None),
 ("l2","deal","01_Fosforo","Ha! Nothing makes me mad. Deal!","Ha! NOTHING makes me mad. DEAL!","Ah! Nada me irrita. Combinado!",None),
 ("c1","crunch1",None,None,None,None,1.55),
 ("c2","crunch2",None,None,None,None,2.05),
 ("l3","explode","01_Fosforo","THAT'S. MY. CONTROLLER!","THAT'S. MY. CONTROLLER!","ESSE. É. O MEU. COMANDO!",None),
 ("boom","boom",None,None,None,None,0.55),
 ("l4","double","03_Avo","Double or nothing?","Double or nothing?","Dobro ou nada?",None),
 ("l5","deal2","01_Fosforo","...deal.","...deal.","...combinado.",None),
 ("cta","cta",None,None,None,None,1.35),
]
if HOOK=="B": SEGS=[("flash","flash",None,None,"HOW GRANDPA WON $10","COMO O AVÔ GANHOU 10 PAUS",0.9)]+SEGS
KEY={"01_Fosforo":"matchy","03_Avo":"grandpa"}
import gerar_vozes as GV
RHUBARB=os.environ.get("RHUBARB","/home/claude/rhubarb_dl/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb")
def lipsync(mp3,texto,off=0.0):
    wav=mp3[:-4]+'_rh.wav'; txt=mp3[:-4]+'_rh.txt'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',mp3,'-ar','16000','-ac','1',wav],check=True)
    open(txt,'w').write(texto)
    r=subprocess.run([RHUBARB,'-f','json','-d',txt,'--extendedShapes','GHX','-q',wav],capture_output=True,text=True,check=True)
    cues=[[c["start"]+off,c["end"]+off,c["value"]] for c in json.loads(r.stdout)["mouthCues"]]
    out=[]
    for c in cues:
        if out and (c[1]-c[0])<2/FPS: out[-1][1]=c[1]
        else: out.append(c)
    return out
def load(path):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(a,np.float32).copy()

TL=os.path.join(OUT,'timeline.json')
if MODO in('tudo','so_audio'):
    audio=np.zeros(int(SR*45),np.float32); t=0.0; timeline=[]
    for S in SEGS:
        sid,scene,who,txt,en,pt,dur=S
        if who is None:
            timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+dur,en=en,pt=pt)); t+=dur; continue
        mp3=os.path.join(OUT,f'{sid}.mp3'); GV.falar(who,txt,mp3); a=load(mp3)
        lead=0.03 if sid=="l1" else 0.07
        if sid=="l5": a=a*0.55          # "...deal." derrotado, baixinho
        key=KEY[who]; vis={key: lipsync(mp3,txt)}
        s=int((t+lead)*SR); audio[s:s+len(a)]+=a*0.9
        d=len(a)/SR+lead
        timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+d+GAP,talk0=t+lead,talk1=t+d,vis=vis,en=en,pt=pt)); t+=d+GAP
    DUR=t
    # ---------------- SFX: biblioteca PALITOS\sons (CC0 / sintetizados) + síntese ----------------
    random.seed(4); np.random.seed(4)
    def lib(rel):
        x,sr=sf.read(os.path.join(SONS,rel),dtype='float32')
        if x.ndim>1: x=x.mean(1)
        if sr!=SR: x=np.interp(np.arange(0,len(x),sr/SR),np.arange(len(x)),x).astype(np.float32)
        return x
    def add(sig,at,g=1.0):
        s=int(at*SR)
        if s<0 or s>=len(audio): return
        n=min(len(sig),len(audio)-s); audio[s:s+n]+=sig[:n]*g
    def tone(f,d,v=0.25,dec=6):
        x=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*f*x)*np.exp(-x*dec)*v).astype(np.float32)
    def crunch(d=0.32,seed=1): # batata frita: ruído granulado em rajadas (sintetizado)
        rs=np.random.RandomState(seed); n=int(SR*d); x=rs.randn(n).astype(np.float32)
        x=np.convolve(x,np.ones(3)/3,'same').astype(np.float32)   # agudo mas sem picos entre amostras
        bursts=np.zeros(n,np.float32)
        for k in range(9):
            c=int(rs.uniform(0,n*0.85)); L=int(SR*rs.uniform(0.008,0.03)); bursts[c:c+L]+=rs.uniform(0.5,1.0)
        env=np.minimum(1,np.arange(n)/(SR*0.004))*np.exp(-np.arange(n)/(SR*d*0.7))
        return (x*np.clip(bursts,0,1)*env*0.32).astype(np.float32)
    def game_loop(n): # música chiptune do jogo na TV (sintetizada, baixinha)
        x=np.arange(n)/SR; notes=[523,659,784,659,587,698,880,698]
        idx=(x*6).astype(int)%len(notes); f=np.array(notes)[idx]
        ph=np.cumsum(2*np.pi*f/SR); w=np.sign(np.sin(ph))*0.5*(0.6+0.4*((x*6)%1<0.6))
        return (w*0.022).astype(np.float32)
    n=len(audio); x=np.arange(n)/SR
    room=np.convolve(np.random.randn(n),np.ones(90)/90,'same'); room/=np.abs(room).max()+1e-9
    audio+=(room*0.012).astype(np.float32)
    whoosh=lib('cartoon/whoosh_rapido.wav'); flame_up=lib('cartoon/chama_acende.wav'); tick=lib('cartoon/tique_taque.wav')
    pop=lib('cartoon/pop.wav'); notif=lib('cartoon/notificacao.wav'); boing=lib('cartoon/boing.wav')
    bonk=lib('impactos_pancadas/impact_punch_heavy_001.wav'); gasp=lib('multidao/fs763993_crwdreac_crowd_gasping_in_surprise_voice.wav')
    coins=lib('objetos/handle_coins.wav'); rustle=[lib(f'objetos/cloth_{k}.wav') for k in (1,2,3,4)]
    sizzle=lib('ambiente_cozinha/fs593182_bacon_sizzling.wav')
    def boom(d=0.9): # explosão cartoon (sintetizada): grave + ruído
        m=int(SR*d); tt_=np.arange(m)/SR
        low=np.sin(2*np.pi*(70-40*tt_)*tt_)*np.exp(-tt_*4)
        nz=np.random.randn(m)*np.exp(-tt_*6)*0.6
        return ((low+nz)*0.6).astype(np.float32)
    def rewind(d=0.45):
        m=int(SR*d); tt_=np.arange(m)/SR; f=2400-2000*tt_/d
        return (np.sin(2*np.pi*np.cumsum(f)/SR)*0.25*np.minimum(1,(d-tt_)*20)).astype(np.float32)
    g_on=None
    for T in timeline:
        i=T["id"]; a,b=T["t0"],T["t1"]
        if i=="flash": add(boom(0.8),a,0.5); add(flame_up,a,0.5); add(rewind(),b-0.45,0.9)
        if i=="l1":
            g_on=a; add(coins,a+0.02,0.45); add(tick[:int(SR*(b-a))],a,0.18)
        if i=="l2": add(flame_up,a+0.05,0.25); add(pop,T["talk1"]-0.1,0.3)
        if i=="c1":
            add(rustle[0],a+0.02,0.5); add(crunch(0.34,1),a+0.45,0.9); add(crunch(0.28,2),a+0.95,0.8)
            add(tick[:int(SR*(b-a))],a,0.32)
        if i=="c2":
            add(crunch(0.4,3),a+0.05,1.0); add(rustle[2],a+0.75,0.45)
            for k in range(4): add(tone(420+40*k,0.06,0.12,dec=40),a+1.0+k*0.12)   # "squeak" dos dedos no comando
            add(flame_up,a+1.3,0.45); add(tick[:int(SR*(b-a))],a,0.36)
        if i=="l3": add(flame_up,a,0.6); add(sizzle[:int(SR*(b-a))],a,0.20)
        if i=="boom": add(boom(),a,0.55); add(bonk,a,0.3); add(gasp,a+0.1,0.25)
        if i=="l4": add(coins,T["talk1"]-0.25,0.45); add(sizzle[:int(SR*(b-a))],a,0.10)
        if i=="l5": add(boing,T["talk1"]+0.02,0.25)
        if i=="cta": add(pop,a+0.03,0.55); add(notif,a+0.78,0.45); add(tone(1320,0.08,0.12),a+0.82)
    # música do jogo da TV por baixo de todo o episódio (menos o flash e o cartão final)
    if g_on is not None:
        t1=[T for T in timeline if T["id"]=="cta"][0]["t0"]; gl=game_loop(int(SR*(t1-g_on))); add(gl,g_on,1.0)
    audio=audio[:int(DUR*SR)+1]
    sf.write(os.path.join(OUT,'mix.wav'),np.clip(audio,-1,1),SR)
    json.dump(dict(timeline=timeline,DUR=DUR),open(TL,'w'))
    print("DUR",round(DUR,2))
    for T in timeline: print(T["id"],round(T["t0"],2),round(T["t1"],2))
    if MODO=='so_audio': sys.exit()

D=json.load(open(TL)); timeline=D["timeline"]; DUR=D["DUR"]

# ---------------------------------------------------------------------------------
# Lip sync (Rhubarb A–H/X) — formas de boca iguais às do S02/S03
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

# ---------------------------------------------------------------------------------
def esc(s): return s.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
def ease(k): k=max(0,min(1,k)); return k*k*(3-2*k)
def eout(k): k=max(0,min(1,k)); return 1-(1-k)**3
def caption(en,lt=1.0):
    if not en: return ''
    rows=[[]]
    for w_ in en.split():
        if len(" ".join(rows[-1]+[w_]))>24 and rows[-1]: rows.append([])
        rows[-1].append(w_)
    fs=52 if len(rows)<=2 else 46; lh=fs*1.25; hgt=60+lh*len(rows)
    k=eout(lt/0.12); s=0.92+0.08*k
    o=[f'<g transform="translate(540,{110+hgt/2}) scale({s}) translate(-540,{-(110+hgt/2)})" opacity="{0.3+0.7*k}">',
       f'<rect x="70" y="110" width="940" height="{hgt}" rx="30" fill="#fff" stroke="{K}" stroke-width="8"/>']
    for j,r in enumerate(rows):
        parts=[]
        for w_ in r:
            core=w_.strip("!.,?$")
            col="#E2232E" if ((core.isupper() and len(core)>2) or w_.startswith("$") or core=="10") else K
            parts.append(f'<tspan fill="{col}">{esc(w_)}</tspan>')
        o.append(f'<text x="540" y="{110+30+fs*0.95+j*lh}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{K}">{" ".join(parts)}</text>')
    o.append('</g>')
    return "".join(o)

NOMES={"matchy":("MATCHY","#E3402F"),"grandpa":("GRANDPA STICK","#B07A4A")}
def name_tag(who,lt,x=60,y=1640):
    nm,col=NOMES[who]; k=eout(lt/0.25)
    w=len(nm)*46+90
    return (f'<g transform="translate({x-(w+x)*(1-k)},{y})"><rect x="0" y="0" width="{w}" height="104" rx="22" fill="#FFFFFF" stroke="{K}" stroke-width="8"/>'
            f'<rect x="0" y="0" width="34" height="104" rx="14" fill="{col}" stroke="{K}" stroke-width="8"/>'
            f'<text x="56" y="72" font-family="Archivo Black" font-size="54" fill="{K}">{nm}</text></g>')

# ---------------------------------------------------------------------------------
# Personagem com braços à medida (devolve svg e mãos já em coordenadas do mundo)
SC=1.35
def actor(c,expr,arms,legs,tt,m=0.0,uid="a",cx=0,top=760,blink_off=0.0,bob=True):
    C=CHARS[c]; b,hands,jy=rig.body(c,0,322,arms,legs)
    hx,hy=0,C["hyo"]
    bl=((tt+blink_off)%3.4)<0.09 and expr not in("fakecalm",)
    behind=C["acc"](hx,hy,expr,False) if C["acc"] else ""
    f=rig.face(c,expr,hx,hy,m,uid,back=False,blink=bl)
    pr=rig.props(c,hands,arms,322,0)
    yb=(-3*math.sin(tt*2.6)-4*mnum(m)) if bob else 0
    svg=f'<g transform="translate({cx},{top+yb}) scale({SC})"><g transform="translate(0,{jy})">{behind}{b}{pr}{f}</g></g>'
    wh=[(cx+SC*x,top+yb+SC*y) for x,y in hands]
    return svg,wh

def controller(x,y,greasy=0.0,ang=0):
    o=(f'<g transform="translate({x},{y}) rotate({ang})"><rect x="-82" y="-34" width="164" height="68" rx="34" fill="#2B2B2B" stroke="{K}" stroke-width="8"/>'
       f'<circle cx="40" cy="-6" r="9" fill="#FF4F5E"/><circle cx="58" cy="10" r="9" fill="#4CD964"/><path d="M-52,2 h30 M-37,-13 v30" stroke="#ddd" stroke-width="8"/>')
    if greasy>0:
        o+=''.join(f'<path d="M{-50+j*30},{-30} q8,{18+6*j} -4,{34+4*j}" stroke="#F2C14E" stroke-width="9" fill="none" opacity="{greasy:.2f}" stroke-linecap="round"/>' for j in range(4))
        o+=f'<ellipse cx="0" cy="-4" rx="70" ry="22" fill="#F2C14E" opacity="{0.25*greasy:.2f}"/>'
    return o+'</g>'
def chipsbag(x,y,ang=0,sc=1.0):
    return (f'<g transform="translate({x},{y}) rotate({ang}) scale({sc})"><path d="M-60,-90 h120 l12,180 h-144z" fill="#F4D35E" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-60,-90 l10,-14 h100 l10,14" fill="#E3402F" stroke="{K}" stroke-width="7"/><ellipse cx="0" cy="10" rx="40" ry="30" fill="#E3402F" stroke="{K}" stroke-width="5"/>'
            f'<text x="0" y="20" text-anchor="middle" font-family="Archivo Black" font-size="26" fill="#FFFFFF">CHIPS</text></g>')
def chip(x,y,s=1.0,rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-22,-6 q22,-24 44,0 q-4,20 -22,22 q-18,-2 -22,-22z" fill="#F2C14E" stroke="{K}" stroke-width="5"/></g>'
def bill(x,y,s=1.0,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-80" y="-40" width="160" height="80" rx="8" fill="#9BD37A" stroke="{K}" stroke-width="7"/>'
            f'<circle cx="0" cy="0" r="24" fill="#CFEAB8" stroke="{K}" stroke-width="5"/><text x="0" y="12" text-anchor="middle" font-family="Archivo Black" font-size="30" fill="#2E6B2E">$</text>'
            f'<text x="-58" y="-14" font-family="Archivo Black" font-size="22" fill="#2E6B2E">10</text><text x="58" y="30" text-anchor="end" font-family="Archivo Black" font-size="22" fill="#2E6B2E">10</text></g>')
def burst(x,y,txt,s=1.0,col="#E2232E",rot=-8):
    pts=" ".join(f"{(170 if j%2==0 else 115)*math.cos(j*math.pi/8):.0f},{(110 if j%2==0 else 75)*math.sin(j*math.pi/8):.0f}" for j in range(16))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><polygon points="{pts}" fill="#FFE04A" stroke="{K}" stroke-width="8"/>'
            f'<text x="0" y="22" text-anchor="middle" font-family="Archivo Black" font-size="64" fill="{col}" stroke="{K}" stroke-width="2">{txt}</text></g>')
def soot(cx,top,k):
    if k<=0: return ''
    return (f'<g opacity="{0.6*k:.2f}"><ellipse cx="{cx}" cy="{top+SC*160}" rx="{SC*150}" ry="{SC*135}" fill="#2A2A2A" opacity=".55"/>'
            + ''.join(f'<circle cx="{cx+SC*(dx)}" cy="{top+SC*(dy)}" r="{SC*r}" fill="#1A1A1A" opacity=".35"/>' for dx,dy,r in ((-70,120,22),(60,200,26),(-20,60,18),(90,110,14)))+'</g>')
def smoke(cx,y,tt,n=4):
    return ''.join(f'<circle cx="{cx+22*math.sin(tt*4+j)}" cy="{y-j*70-40*((tt*1.2+j*0.3)%1)}" r="{30+j*14}" fill="#8A8A8A" opacity="{0.5-j*0.1:.2f}"/>' for j in range(n))

def light(warm=0.25,red=0.0,tt=0.0,uid="L",tv=0.35):
    """Key quente do candeeiro + luz azul da TV a piscar (vem de baixo); vermelho na explosão."""
    fl=tv*(0.8+0.2*math.sin(tt*7)+0.1*math.sin(tt*23))
    o=[f'<defs><linearGradient id="kg{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE2A8" stop-opacity="{warm:.2f}"/><stop offset=".55" stop-color="#FFE2A8" stop-opacity="0"/></linearGradient>'
       f'<linearGradient id="tv{uid}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#7FD4FF" stop-opacity="{fl:.2f}"/><stop offset=".5" stop-color="#7FD4FF" stop-opacity="0"/></linearGradient></defs>',
       f'<rect x="-420" width="1920" height="{H}" fill="url(#kg{uid})"/><rect x="-420" width="1920" height="{H}" fill="url(#tv{uid})"/>']
    if red>0:
        p=0.5+0.5*math.sin(tt*14)
        o.append(f'<rect x="-420" width="1920" height="{H}" fill="#FF4A1E" opacity="{red*(0.2+0.2*p):.2f}"/>')
    return "".join(o)
def cam(content,cx,cy,vw,shake=0.0,tt=0.0):
    vh=vw*H/W; sx=shake*math.sin(tt*67); sy=shake*math.cos(tt*53)
    return f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="{cx-vw/2+sx:.1f} {cy-vh/2+sy:.1f} {vw:.1f} {vh:.1f}" preserveAspectRatio="xMidYMid slice">{content}</svg>'

MX,GX=380,760   # posições do Matchy e do Avô na sala
def room(uid): return fundo("sala",0.55,0,uid)

# ---------------------------------------------------------------------------------
def seg_at(tt):
    cur=timeline[0]
    for T in timeline:
        if tt>=T["t0"]: cur=T
    return cur
def T_of(i): return [x for x in timeline if x["id"]==i][0]

def explode_world(tt,lt,uid,m=0.0):
    FL["boost"]=2.7+0.35*math.sin(tt*13)
    mt,_=actor("matchy","angry",("fist_up","fist_up"),"wide",tt,m,uid+"m",MX,760)
    gp,_=actor("grandpa","happy",("eat","cane"),"stand",tt,0,uid+"g",GX,760)
    w=room(uid)+gp+mt+controller(MX,1450,1.0,-25)+frente("sala",0.6,0)+light(0.1,1.0,tt,uid,0.2)
    return w

def frame(f):
    tt=f/FPS; T=seg_at(tt); sc=T["scene"]; lt=tt-T["t0"]; dur=T["t1"]-T["t0"]; FL["t"]=tt; FL["boost"]=1.0
    P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW,f'<rect width="{W}" height="{H}" fill="{K}"/>']
    cap=T.get("en"); tag=None
    if sc=="flash":
        # gancho B: flash-forward da explosão + "HOW GRANDPA WON $10", depois rebobina
        w_=explode_world(tt,lt,"fl")
        P.append(cam(w_,MX+40,1000,640,14,tt))
        P.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF" opacity="{max(0,0.8-lt*3):.2f}"/>')
        if lt>dur-0.35:  # efeito de rebobinar (linhas)
            k=(lt-(dur-0.35))/0.35
            P.append(''.join(f'<rect x="0" y="{(j*160+tt*2400)%H:.0f}" width="{W}" height="18" fill="#FFFFFF" opacity="{0.35*k:.2f}"/>' for j in range(12)))
            P.append(f'<text x="980" y="1820" text-anchor="end" font-family="Archivo Black" font-size="70" fill="#FFFFFF" stroke="{K}" stroke-width="3">◀◀ 10s EARLIER</text>')
    elif sc=="bet":
        # gancho A: grande plano do Avô, nota de 10 no ar, logo no fotograma 1
        m=mouth_at(T,"grandpa",tt)
        gp,gh=actor("grandpa","suspicious",("bill","cane"),"stand",tt,m,"gb",GX,760)
        mt,mh=actor("matchy","neutral",("front","front"),"stand",tt,0,"mb",MX,760)
        w_=room("b")+mt+controller(mh[0][0]+(mh[1][0]-mh[0][0])/2,mh[0][1]-10)+gp+bill(gh[0][0],gh[0][1]-80,1.1,-12+6*math.sin(tt*5))+frente("sala",0.6,0)+light(0.3,0,tt,"b")
        vw=560-60*ease(lt/dur)
        P.append(cam(w_,GX-20,1010,vw,0,tt))
        tag="grandpa"
    elif sc=="deal":
        m=mouth_at(T,"matchy",tt); FL["boost"]=0.9
        mt,mh=actor("matchy","happy" if lt<dur*0.75 else "determined",("front","front"),"stand",tt,m,"md",MX,760)
        gp,gh=actor("grandpa","suspicious",("bill","cane"),"stand",tt,0,"gd",GX,760)
        w_=room("d")+gp+bill(gh[0][0],gh[0][1]-80,1.1,-12)+mt+controller(mh[0][0]+35*SC,mh[0][1]-10)+frente("sala",0.6,0)+light(0.3,0,tt,"d")
        P.append(cam(w_,MX+20,1010,600+30*ease(lt/dur),0,tt))
        tag="matchy"
    elif sc=="crunch1":
        # plano a dois: o Avô come uma batata do Matchy, devagar. O Matchy finge calma.
        k=lt/dur; FL["boost"]=1.0+0.5*ease(k)
        mt,mh=actor("matchy","fakecalm",("front","front"),"stand",tt,0,"m1",MX,760)
        eat=0.35<k<0.95
        gp,gh=actor("grandpa","happy" if eat else "suspicious",("eat" if eat else "down","cane"),"stand",tt,0,"g1",GX,760)
        bag=chipsbag(MX+150,1420,8,0.9)
        ch=chip(gh[0][0],gh[0][1]-6,1.0,-20) if 0.2<k<0.6 else ''
        crumbs=''.join(f'<circle cx="{gh[0][0]+random.Random(j+int(tt*FPS)).uniform(-60,60):.0f}" cy="{gh[0][1]+20+((tt*300+j*40)%160):.0f}" r="6" fill="#F2C14E" stroke="{K}" stroke-width="2"/>' for j in range(8)) if eat else ''
        w_=room("c1")+mt+controller(mh[0][0]+35*SC,mh[0][1]-10)+bag+gp+ch+crumbs+frente("sala",0.6,0)+light(0.25,0,tt,"c1")
        twitch=(int(tt*FPS)%7)<2 and k>0.5
        P.append(cam(w_,(MX+GX)/2,1020,1000-80*ease(k),3 if twitch else 0,tt))
        for at in (0.45,0.95):
            j=(lt-at)/0.35
            if 0<j<1: P.append(burst(800,560 if at<0.6 else 620,"CRUNCH",eout(j/0.4)*(1-max(0,j-0.7)/0.3),"#E2232E",-8 if at<0.6 else 6))
        cap=None
    elif sc=="crunch2":
        # o Avô lambe os dedos e limpa-os ao comando do Matchy. A chama cresce.
        k=lt/dur; FL["boost"]=1.5+0.9*ease((k-0.3)/0.7)
        wipe=0.45<k
        mt,mh=actor("matchy","fakecalm",("front","front"),"stand",tt,0,"m2",MX,760)
        gp,gh=actor("grandpa","happy",("reach" if wipe else "eat","cane"),"stand",tt,0,"g2",GX,760)
        cx_,cy_=mh[0][0]+35*SC,mh[0][1]-10
        grease=ease((k-0.5)/0.35)
        w_=room("c2")+mt+controller(cx_,cy_,grease)+chipsbag(MX+150,1420,8,0.9)+gp
        if wipe: w_+=''.join(f'<path d="M{gh[0][0]-30},{gh[0][1]+j*16} q-30,6 -60,0" stroke="#FFFFFF" stroke-width="6" opacity=".8"/>' for j in range(3))
        w_+=frente("sala",0.6,0)+light(0.25,0.2*ease((k-0.6)/0.4),tt,"c2")
        vw=820-260*ease((k-0.4)/0.6)
        twitch=(int(tt*FPS)%5)<2 and k>0.55
        P.append(cam(w_,MX+90-60*ease((k-0.4)/0.6),1060-40*ease(k),vw,5 if twitch else 0,tt))
        if 0.02<k<0.35: P.append(burst(820,600,"CRUNCH",eout(k/0.12),"#E2232E",4))
        if 0.6<k: P.append(burst(380,560,"SQUEAK",eout((k-0.6)/0.12)*0.85,"#5A3A8A",-6))
        cap=None
    elif sc=="explode":
        m=mouth_at(T,"matchy",tt)
        w_=explode_world(tt,lt,"x",m)
        P.append(cam(w_,MX+30,1000-20*ease(lt/dur),560-90*ease(lt/dur),10*max(0,1-lt/0.4)+4,tt))
        tag="matchy"
    elif sc=="boom":
        k=lt/dur
        w_=explode_world(tt,lt,"bo")
        P.append(cam(w_,MX+30,960,470,22*(1-k),tt))
        P.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF" opacity="{max(0,0.95-k*1.6):.2f}"/>')
        P.append(burst(540,960,"KA-BOOM!",1.4*eout(k/0.3),"#E2232E",-4))
        cap=None
    elif sc=="double":
        # o Avô, intacto e calmo, com o comando gorduroso numa mão e a nota na outra
        m=mouth_at(T,"grandpa",tt)
        gp,gh=actor("grandpa","happy",("bill","cane"),"stand",tt,m,"gx",GX,760)
        mt,mh=actor("matchy","sad",("down","down"),"stand",tt,0,"mx",MX,760)
        FL["boost"]=0.35
        w_=room("dd")+mt+soot(MX,760,1.0)+smoke(MX,760,tt)+gp+bill(gh[0][0],gh[0][1]-80,1.1,-12+4*math.sin(tt*4))+bill(gh[0][0]+50,gh[0][1]-40,1.0,10)+frente("sala",0.6,0)+light(0.35,0,tt,"dd")
        P.append(cam(w_,GX-30,1000,560+20*ease(lt/dur),0,tt))
        tag="grandpa"
    elif sc=="deal2":
        # o Matchy, chamuscado e a fumegar, aceita outra vez (loop para o início)
        m=mouth_at(T,"matchy",tt); FL["boost"]=0.3
        mt,mh=actor("matchy","sad",("down","down"),"stand",tt,m,"m5",MX,760)
        w_=room("e")+mt+soot(MX,760,1.0)+smoke(MX,760,tt,5)+frente("sala",0.6,0)+light(0.25,0,tt,"e",0.25)
        P.append(cam(w_,MX,1000,470,0,tt))
        tag="matchy"
    elif sc=="cta":
        # cartão em forma de boletim de apostas: "GRANDPA'S BETS — FOLLOW for the next bet"
        P.append(f'<rect width="{W}" height="{H}" fill="#1E3A2A"/><rect width="{W}" height="{H}" fill="#9BD37A" opacity="{0.12+0.05*math.sin(tt*10):.2f}"/>')
        k=eout(lt/0.25); y0=1960-1220*k; on=lt>0.8
        P.append(f'<g transform="translate(140,{y0}) rotate(-3)">'
                 f'<rect x="0" y="0" width="800" height="1000" rx="24" fill="#FFFFFF" stroke="{K}" stroke-width="10"/>'
                 f'<rect x="0" y="0" width="800" height="150" rx="24" fill="#9BD37A" stroke="{K}" stroke-width="10"/>'
                 f'<text x="400" y="100" text-anchor="middle" font-family="Archivo Black" font-size="68" fill="{K}">GRANDPA\'S BETS</text>'
                 f'<text x="70" y="250" font-family="DejaVu Sans Mono" font-weight="bold" font-size="44" fill="{K}">WINS</text><text x="730" y="250" text-anchor="end" font-family="DejaVu Sans Mono" font-weight="bold" font-size="44" fill="#2E8B57">1</text>'
                 f'<text x="70" y="320" font-family="DejaVu Sans Mono" font-weight="bold" font-size="44" fill="{K}">LOSSES</text><text x="730" y="320" text-anchor="end" font-family="DejaVu Sans Mono" font-weight="bold" font-size="44" fill="#E2232E">0</text>'
                 f'<path d="M60,370 H740" stroke="{K}" stroke-width="5" stroke-dasharray="14 10"/>'
                 f'<text x="400" y="480" text-anchor="middle" font-family="Archivo Black" font-size="110" fill="{K}">FOLLOW</text>'
                 f'<text x="400" y="550" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#555">for Grandpa\'s next bet</text>'
                 f'<rect x="160" y="610" width="480" height="140" rx="70" fill="{"#2E8B57" if on else "#E2232E"}" stroke="{K}" stroke-width="10"/>'
                 f'<text x="400" y="702" text-anchor="middle" font-family="Archivo Black" font-size="62" fill="#fff">{"FOLLOWING" if on else "+ FOLLOW"}</text>'
                 + bill(400,870,1.3,-6) + '</g>')
        if k>=1:
            px=560+(0 if lt>0.75 else (0.75-lt)*400); py=y0+690+(0 if lt>0.75 else (0.75-lt)*300); press=0.85 if 0.72<lt<0.88 else 1
            P.append(f'<g transform="translate({px},{py}) scale({press})"><path d="M0,0 l0,90 l24,-22 l18,40 l20,-9 l-18,-39 l32,-2z" fill="#fff" stroke="{K}" stroke-width="7" stroke-linejoin="round"/></g>')
        cap=None
    if tag: P.append(name_tag(tag,lt))
    P.append(caption(cap,lt) if cap else '')
    P.append('</svg>')
    return "".join(P)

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
if MODO=='tudo': render(0,NFR)
# ---- final: master atual (−12 LUFS, pico −1 dBTP), vídeo e legendas ----
nome=f'Palitoons_S04_Never_Bet_Against_Grandpa_gancho_{HOOK}'
final=os.path.join(OUT,nome+'.mp4')
V5="highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,acompressor=threshold=-26dB:ratio=4:attack=4:release=80:makeup=3,volume=13dB,alimiter=limit=0.8:attack=0.5:release=40:level=false,asoftclip=type=tanh:threshold=0.8"
G=float(os.environ.get("MASTER_GAIN","0"))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',os.path.join(OUT,'mix.wav'),'-af',(f"volume={G}dB," if G else "")+V5,'-ar','48000',os.path.join(OUT,'master.wav')],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',os.path.join(FR,'f%04d.png'),'-i',os.path.join(OUT,'master.wav'),
 '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',final],check=True)
def ts(x): h=int(x//3600); m_=int(x%3600//60); s_=x%60; return f"{h:02d}:{m_:02d}:{int(s_):02d},{int((s_%1)*1000):03d}"
with open(os.path.join(OUT,f'Palitoons_S04_gancho_{HOOK}_legendas_PT.srt'),'w') as S, open(os.path.join(OUT,f'Palitoons_S04_gancho_{HOOK}_legendas_EN.srt'),'w') as SE:
    n=1
    for T in timeline:
        if not T.get("en"): continue
        S.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['pt']}\n\n"); SE.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['en']}\n\n"); n+=1
print("DUR",round(DUR,2),"frames",NFR,final)
