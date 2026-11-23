# Short 05 — "The quietest exam ever" (Gassy Gus + Olive + StickBot). 1080x1920, 30 fps.
# Uso (na pasta com kokoro-v1.0.onnx e voices-v1.0.bin):
#   HOOK=A|B python3 short05_exam.py <pasta_saida> [so_audio|still <s>...|frames ini fim|final]
# Gancho A: close-up do Gus a inchar + timer + a Olive: "One sound... and we ALL fail." no fotograma 1.
# Gancho B: 1,0 s só de imagem — barriga a inchar, medidor "BELLY PRESSURE 99%" e alarme; depois o mesmo episódio.
# Lições do S03 aplicadas: cara + conflito no fotograma 0, 15–22 s, nenhum plano parado > 1,5 s, CTA sem cartão de ecrã inteiro, loop.
import os, sys, subprocess, math, random, json
import numpy as np, soundfile as sf
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from premium import defs, K
import rig
from rig import RINGGLOW, CHARS, E
from cenarios import fundo, frente

OUT=sys.argv[1] if len(sys.argv)>1 else 'short05'; os.makedirs(OUT,exist_ok=True)
MODO=sys.argv[2] if len(sys.argv)>2 else 'tudo'
HOOK=os.environ.get("HOOK","A")
FR=os.path.join(OUT,'frames'); os.makedirs(FR,exist_ok=True)
FPS=30; W,H=1080,1920; SR=44100; GAP=0.10
SONS=os.environ.get("SONS",os.path.join(AQUI,'..','sons'))

# expressões só deste episódio
E["strain"]=dict(open=1.15,lid=0.0,pup=(0,-4),ps=0.42,brow=(24,-16),mouth="flat",fx=["sweat","shake"])
E["proud"]=dict(open=0.9,lid=0.25,pup=(0,0),ps=0.5,brow=(-6,8),mouth="smile",fx=[])
rig.ARMS["clench"]=[(0,0),(30,70),(-20,118)]       # mãos agarradas à barriga/mesa

# ---------------------------------------------------------------------------------
# Guião: (id, cena, voz, texto falado, legenda EN, legenda PT, duração se não houver fala)
SEGS=[
 ("l1","warn","02_Azeitona","One sound... and we all fail.","One sound... and we ALL fail.","Um som... e chumbamos TODOS.",None),
 ("l2","bot","05_Palito_IA","Silence level: perfect.","Silence level: PERFECT.","Nível de silêncio: perfeito.",None),
 ("rum","rumble",None,None,None,None,1.35),
 ("sq","squeak",None,None,None,None,1.0),
 ("l3","chair","05_Palito_IA","Source: chair.","Source: chair.","Origem: cadeira.",None),
 ("cnt","count",None,None,None,None,1.5),
 ("l4","over","05_Palito_IA","Exam over.","Exam over.","Fim do exame.",None),
 ("l5","didit","04_Bufas","I did it!","I DID IT!","CONSEGUI!",None),
 ("toot","toot",None,None,None,None,0.75),
 ("l6","fail","05_Palito_IA","Sound detected. Everyone fails.","Sound detected. EVERYONE fails.","Som detetado. Chumbam TODOS.",None),
 ("l7","olive","02_Azeitona","Wow.","Wow.","Uau.",None),
 ("cta","cta",None,None,None,None,1.3),
]
if HOOK=="B": SEGS=[("flash","flash",None,None,None,None,1.0)]+SEGS
KEY={"02_Azeitona":"olive","05_Palito_IA":"stickbot","04_Bufas":"gus"}
import gerar_vozes as GV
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
    audio=np.zeros(int(SR*40),np.float32); t=0.0; timeline=[]
    for S in SEGS:
        sid,scene,who,txt,en,pt,dur=S
        if who is None:
            timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+dur,en=en,pt=pt)); t+=dur; continue
        mp3=os.path.join(OUT,f'{sid}.mp3'); GV.falar(who,txt,mp3); a=load(mp3)
        lead=0.03 if sid=="l1" else 0.06
        if sid=="l7": a=a*0.8
        vis={KEY[who]: lipsync(mp3,txt)}
        s=int((t+lead)*SR); audio[s:s+len(a)]+=a*0.9
        d=len(a)/SR+lead
        timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+d+GAP,talk0=t+lead,talk1=t+d,vis=vis,en=en,pt=pt)); t+=d+GAP
    DUR=t
    # ---------------- SFX: biblioteca PALITOS\sons (CC0 / sintetizados) ----------------
    random.seed(5); np.random.seed(5)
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
    def alarm(d=0.9):
        x=np.arange(int(SR*d))/SR; f=np.where((x*6)%1<0.5,880,660)
        return (np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.12).astype(np.float32)
    n=len(audio)
    room=np.convolve(np.random.randn(n),np.ones(90)/90,'same'); room/=np.abs(room).max()+1e-9
    audio+=(room*0.010).astype(np.float32)
    tick=lib('cartoon/tique_taque.wav'); pop=lib('cartoon/pop.wav'); notif=lib('cartoon/notificacao.wav')
    whoosh=lib('cartoon/whoosh_rapido.wav'); surpresa=lib('cartoon/surpresa.wav'); boing=lib('cartoon/boing.wav')
    grilos=lib('cartoon/grilos.wav'); gulp=lib('cartoon/gulp.wav'); apito=lib('cartoon/apito_sobe.wav')
    rumble1=lib('barriga/fs447911_growling_stomach_stomach_rumbl.wav'); rumble2=lib('barriga/fs618147_tummy_rumble_wav.wav'); rumble3=lib('barriga/fs811612_stomach_rumble_1.wav')
    chair=lib('cadeiras/fs232240_chair5_wav.wav')
    toot=lib('bufas/fs446000_fart_3.wav'); whoopee=lib('bufas/fs398284_whoopee_cushion.wav')
    flip=[lib('objetos/book_flip_1.wav'),lib('objetos/book_flip_2.wav')]
    gasp=lib('multidao/fs763993_crwdreac_crowd_gasping_in_surprise_voice.wav')
    for T in timeline:
        i=T["id"]; a,b=T["t0"],T["t1"]
        if i=="flash": add(rumble3,a,0.9); add(alarm(0.95),a+0.02,0.9); add(whoosh,b-0.2,0.6)
        if i=="l1": add(rumble3,a+0.02,0.55); add(tick[:int(SR*(b-a))],a,0.22)
        if i=="l2": add(tick[:int(SR*(b-a))],a,0.22); add(rumble1[:int(SR*0.8)],T["talk1"]-0.25,0.35)
        if i=="rum": add(rumble2[:int(SR*(b-a))],a,0.9); add(tick[:int(SR*(b-a))],a,0.25); add(gulp,b-0.4,0.45)
        if i=="sq": add(chair,a+0.05,0.9); add(surpresa,a+0.45,0.35); add(grilos[:int(SR*(b-a-0.4))],a+0.4,0.25)
        if i=="l3": add(pop,T["talk1"]+0.02,0.3)
        if i=="cnt":
            for k in range(3): add(tone(1000-120*k,0.09,0.2,dec=20),a+k*(b-a)/3); add(rumble3[:int(SR*0.3)],a+k*(b-a)/3+0.1,0.35)
        if i=="l4": add(tone(1320,0.25,0.2,dec=5),a,1.0)          # "ding" de fim de exame
        if i=="l5": add(apito,a+0.05,0.35); add(whoosh,T["talk1"]-0.05,0.5)
        if i=="toot": add(whoopee,a,1.0); add(toot,a+0.08,0.55); add(gasp,a+0.25,0.30)
        if i=="l6": add(alarm(min(1.2,b-a)),a,0.55); [add(flip[k%2],a+0.25+k*0.18,0.5) for k in range(5)]
        if i=="l7": add(grilos[:int(SR*(b-a))],a,0.18)
        if i=="cta": add(rumble3,a+0.05,0.5); add(pop,a+0.35,0.4); add(notif,a+0.75,0.35); add(tick[:int(SR*(b-a))],a,0.2)
    audio=audio[:int(DUR*SR)+1]
    sf.write(os.path.join(OUT,'mix.wav'),np.clip(audio,-1,1),SR)
    json.dump(dict(timeline=timeline,DUR=DUR),open(TL,'w'))
    print("DUR",round(DUR,2))
    for T in timeline: print(T["id"],round(T["t0"],2),round(T["t1"],2))
    if MODO=='so_audio': sys.exit()

D=json.load(open(TL)); timeline=D["timeline"]; DUR=D["DUR"]

# ---------------------------------------------------------------------------------
# Lip sync (Rhubarb A–H/X) — mesmas bocas do S02–S04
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
    fs=56 if len(rows)<=2 else 48; lh=fs*1.25; hgt=60+lh*len(rows)
    k=eout(lt/0.12); s=0.92+0.08*k
    o=[f'<g transform="translate(540,{110+hgt/2}) scale({s}) translate(-540,{-(110+hgt/2)})" opacity="{0.3+0.7*k}">',
       f'<rect x="70" y="110" width="940" height="{hgt}" rx="30" fill="#fff" stroke="{K}" stroke-width="8"/>']
    for j,r in enumerate(rows):
        parts=[]
        for w_ in r:
            core=w_.strip("!.,?:")
            col="#E2232E" if (core.isupper() and len(core)>2) else K
            parts.append(f'<tspan fill="{col}">{esc(w_)}</tspan>')
        o.append(f'<text x="540" y="{110+30+fs*0.95+j*lh}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{K}">{" ".join(parts)}</text>')
    o.append('</g>')
    return "".join(o)

NOMES={"olive":("OLIVE",CHARS["olive"]["base"]),"gus":("GASSY GUS",CHARS["gus"]["base"]),"stickbot":("STICKBOT",CHARS["stickbot"]["shade"])}
def name_tag(who,lt,x=60,y=1640):
    nm,col=NOMES[who]; k=eout(lt/0.25)
    w=len(nm)*46+90
    return (f'<g transform="translate({x-(w+x)*(1-k)},{y})"><rect x="0" y="0" width="{w}" height="104" rx="22" fill="#FFFFFF" stroke="{K}" stroke-width="8"/>'
            f'<rect x="0" y="0" width="34" height="104" rx="14" fill="{col}" stroke="{K}" stroke-width="8"/>'
            f'<text x="56" y="72" font-family="Archivo Black" font-size="54" fill="{K}">{nm}</text></g>')

# ---------------------------------------------------------------------------------
SC=1.0     # v2 (23/11): bonecos inteiros e mais pequenos, bem dentro do cenário
TOP=900; FEET=TOP+SC*544
def actor(c,expr,arms,legs,tt,m=0.0,uid="a",cx=0,top=760,blink_off=0.0,bob=True,belly=0.0,shake=0.0):
    C=CHARS[c]; b,hands,jy=rig.body(c,0,322,arms,legs)
    if C.get("robot"): m=mnum(m)
    hx,hy=0,C["hyo"]
    bl=((tt+blink_off)%3.4)<0.09 and expr not in("strain",)
    behind=C["acc"](hx,hy,expr,False) if C["acc"] else ""
    f=rig.face(c,expr,hx,hy,m,uid,back=False,blink=bl)
    pr=rig.props(c,hands,arms,322,0)
    bel=''
    if belly>0:   # barriga a inchar (camisa esticada, botão a tremer)
        r=55+95*belly; wob=4*belly*math.sin(tt*40)
        bel=(f'<ellipse cx="{wob}" cy="{400}" rx="{r*1.05:.1f}" ry="{r*0.85:.1f}" fill="{C["shirt"]}" stroke="{K}" stroke-width="11"/>'
             f'<path d="M{-r*0.6:.1f},{400-r*0.35:.1f} q{r*0.3:.1f},{-r*0.25:.1f} {r*0.7:.1f},{-r*0.2:.1f}" stroke="#FFFFFF" stroke-width="9" fill="none" opacity=".5" stroke-linecap="round"/>'
             f'<circle cx="{wob}" cy="{400+r*0.2:.1f}" r="9" fill="#E8D3A8" stroke="{K}" stroke-width="4"/>')
        if belly>0.55:
            bel+=''.join(f'<path d="M{(-1)**j*(r*0.95):.1f},{380+j*18} l{(-1)**j*28},{-8+j*6}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' for j in range(3))
    sx=shake*math.sin(tt*57)
    yb=(-3*math.sin(tt*2.6)-4*mnum(m)) if bob else 0
    svg=f'<g transform="translate({cx+sx},{top+yb}) scale({SC})"><g transform="translate(0,{jy})">{behind}{b}{bel}{pr}{f}</g></g>'
    wh=[(cx+SC*x,top+yb+SC*y) for x,y in hands]
    return svg,wh

def timer_ui(txt,red=True,pulse=0.0,x=820,y=420,s=1.0):
    col="#E2232E" if red else "#2E8B57"; sc=s*(1+0.08*pulse)
    return (f'<g transform="translate({x},{y}) scale({sc:.3f})"><rect x="-170" y="-80" width="340" height="160" rx="30" fill="#111" stroke="{K}" stroke-width="10"/>'
            f'<text x="0" y="40" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="bold" font-size="104" fill="{col}">{txt}</text></g>')
def gauge(k,x=540,y=1250):
    w=760; fill=w*min(1,k)
    return (f'<g transform="translate({x-w/2},{y})"><text x="{w/2}" y="-24" text-anchor="middle" font-family="Archivo Black" font-size="58" fill="#FFFFFF" stroke="{K}" stroke-width="3">BELLY PRESSURE {int(99*min(1,k))}%</text>'
            f'<rect x="0" y="0" width="{w}" height="70" rx="35" fill="#222" stroke="{K}" stroke-width="8"/>'
            f'<rect x="6" y="6" width="{max(0,fill-12):.0f}" height="58" rx="29" fill="#E2232E"/></g>')
def burst(x,y,txt,s=1.0,col="#E2232E",rot=-8,fs=64):
    pts=" ".join(f"{(190 if j%2==0 else 130)*math.cos(j*math.pi/8):.0f},{(115 if j%2==0 else 80)*math.sin(j*math.pi/8):.0f}" for j in range(16))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><polygon points="{pts}" fill="#FFE04A" stroke="{K}" stroke-width="8"/>'
            f'<text x="0" y="22" text-anchor="middle" font-family="Archivo Black" font-size="{fs}" fill="{col}" stroke="{K}" stroke-width="2">{txt}</text></g>')
def gas(x,y,k,tt,s=1.0):   # nuvem cartoon verde-clara (nunca nojento)
    if k<=0: return ''
    o=[]
    for j,(dx,dy,r) in enumerate(((-90,10,70),(0,-30,90),(95,5,72),(40,60,60),(-40,55,55))):
        rr=r*s*(0.4+0.6*eout(k))*(1+0.05*math.sin(tt*6+j))
        o.append(f'<circle cx="{x+dx*s*(0.5+0.5*k):.1f}" cy="{y+dy*s:.1f}" r="{rr:.1f}" fill="#C6E27E" stroke="#6E8C2E" stroke-width="7" opacity="{min(0.9,k*1.5):.2f}"/>')
    o.append(''.join(f'<path d="M{x-60*s+j*55*s:.1f},{y-120*s} q12,-22 0,-44 q-12,-22 0,-44" stroke="#6E8C2E" stroke-width="7" fill="none" opacity="{min(0.8,k):.2f}" stroke-linecap="round"/>' for j in range(3)))
    return "".join(o)
def paper(x,y,rot,s=1.0,grade=None):
    o=(f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s})"><rect x="-70" y="-90" width="140" height="180" rx="6" fill="#FFFFFF" stroke="{K}" stroke-width="6"/>'
       + ''.join(f'<path d="M-50,{-60+i*26} h{100-(i%2)*30}" stroke="#9AA6B5" stroke-width="6"/>' for i in range(5)))
    if grade: o+=f'<text x="0" y="60" text-anchor="middle" font-family="Archivo Black" font-size="70" fill="#E2232E">{grade}</text>'
    return o+'</g>'
def light(warm=0.22,red=0.0,tt=0.0,uid="L",green=0.0):
    o=[f'<defs><linearGradient id="kg{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF1C8" stop-opacity="{warm:.2f}"/><stop offset=".6" stop-color="#FFF1C8" stop-opacity="0"/></linearGradient></defs>',
       f'<rect x="-420" width="1920" height="{H}" fill="url(#kg{uid})"/>']
    if red>0:
        p=0.5+0.5*math.sin(tt*14); o.append(f'<rect x="-420" width="1920" height="{H}" fill="#FF3B30" opacity="{red*(0.12+0.18*p):.2f}"/>')
    if green>0: o.append(f'<rect x="-420" width="1920" height="{H}" fill="#B6E06A" opacity="{green:.2f}"/>')
    return "".join(o)
def cam(content,cx,cy,vw,shake=0.0,tt=0.0):
    vh=vw*H/W; sx=shake*math.sin(tt*67); sy=shake*math.cos(tt*53)
    return f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="{cx-vw/2+sx:.1f} {cy-vh/2+sy:.1f} {vw:.1f} {vh:.1f}" preserveAspectRatio="xMidYMid slice">{content}</svg>'

OX,GX,BX=230,560,880        # Olive, Gus, StickBot na sala de aula (corpo inteiro)
def room(uid): return fundo("escola",0.0,0,uid)
def desk(): return frente("escola",0.0,0)
def T_of(i): return [x for x in timeline if x["id"]==i][0]
def seg_at(tt):
    cur=timeline[0]
    for T in timeline:
        if tt>=T["t0"]: cur=T
    return cur
def tleft(tt):   # relógio do exame: 0:20 no início, 0:00 em "Exam over"
    t_over=T_of("l4")["t0"]; t0=T_of("l1")["t0"]
    k=max(0,min(1,(tt-t0)/(t_over-t0)))
    v=math.ceil(20*(1-k)); return f"0:{v:02d}"
def belly_at(tt):
    t_over=T_of("l4")["t0"]; t0=T_of("l1")["t0"]
    if tt>=T_of("toot")["t0"]: return 0.15
    return 0.35+0.65*ease((tt-t0)/(t_over-t0))

def school_desk(x,paper_on=True):
    o=(f'<rect x="{x-150}" y="1290" width="300" height="34" rx="8" fill="#C9763A" stroke="{K}" stroke-width="8"/>'
       f'<rect x="{x-130}" y="1322" width="18" height="110" fill="#55524B" stroke="{K}" stroke-width="6"/><rect x="{x+112}" y="1322" width="18" height="110" fill="#55524B" stroke="{K}" stroke-width="6"/>')
    if paper_on: o+=f'<rect x="{x+40}" y="1276" width="80" height="20" rx="3" fill="#FFFFFF" stroke="{K}" stroke-width="4" transform="rotate(-4 {x+80} 1286)"/>'
    return o
def talk_arms(m,tt,a,b):   # gesto alterna enquanto fala
    return a if (mnum(m)>0 and (tt*2.2)%2<1) else b
def classroom(tt,uid,gus_expr="strain",olive_expr="suspicious",bot_expr="neutral",mo=0.0,mg=0.0,mb=0.0,gus_arms=("clench","clench"),gus_legs="stand",gus_top=None,gshake=0.0,extra='',olive_arms=None,bot_arms=None):
    gus_top=TOP if gus_top is None else gus_top
    oa=olive_arms or (talk_arms(mo,tt,("point","down"),("talk","down")) if mo else ("cross","cross"))
    ba=bot_arms or (talk_arms(mb,tt,("talk","point"),("down","talk")) if mb else ("down","hip"))
    ol,_=actor("olive",olive_expr,oa,"stand",tt,mo,uid+"o",OX,TOP,0.7)
    bt,_=actor("stickbot",bot_expr,ba,"stand",tt,mb,uid+"b",BX,TOP,1.3)
    gs,_=actor("gus",gus_expr,gus_arms,gus_legs,tt,mg,uid+"g",GX,gus_top,0,True,belly_at(tt),gshake)
    return room(uid)+school_desk(OX)+school_desk(GX)+ol+bt+gs+extra+desk()
def shot(w_,cx,vw,shake=0.0,tt=0.0):
    vh=vw*H/W; cy=max(vh/2,FEET-0.30*vh)
    return cam(w_,cx,cy,vw,shake,tt)

def frame(f):
    tt=f/FPS; T=seg_at(tt); sc=T["scene"]; lt=tt-T["t0"]; dur=T["t1"]-T["t0"]; k=lt/max(dur,1e-6)
    P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW,f'<rect width="{W}" height="{H}" fill="{K}"/>']
    cap=T.get("en"); tag=None; tim=None
    if sc=="flash":
        # gancho B: só imagem — barriga enorme, medidor a encher, alarme vermelho
        w_=classroom(tt,"fl",gshake=6)+light(0.1,1.0,tt,"fl")
        P.append(shot(w_,GX,780-100*k,10,tt))
        P.append(gauge(0.6+0.4*eout(k/0.8)))
        P.append(f'<text x="540" y="420" text-anchor="middle" font-family="Archivo Black" font-size="96" fill="#FFE04A" stroke="{K}" stroke-width="4" opacity="{0.5+0.5*((tt*6)%1<0.5)}">⚠ WARNING ⚠</text>')
        if lt>dur-0.25: P.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF" opacity="{(lt-(dur-0.25))/0.25*0.9:.2f}"/>')
    elif sc=="warn":
        # fotograma 0: grande plano do Gus a inchar e a suar + timer; a Olive avisa (whip-pan para ela a meio)
        m=mouth_at(T,"olive",tt)
        w_=classroom(tt,"w",mo=m,gshake=2+3*k)+light(0.22,0,tt,"w")
        if k<0.5: P.append(shot(w_,GX-60,820-40*k,0,tt))
        else:
            j=ease((k-0.5)/0.18); P.append(shot(w_,GX-60+(OX+90-GX+60)*j,800,0,tt))
        if k<0.55: P.append(f'<g opacity="{1-ease((k-0.4)/0.15):.2f}"><g transform="translate(540,1560) rotate(-2)"><rect x="-440" y="-66" width="880" height="132" rx="30" fill="#FFE04A" stroke="{K}" stroke-width="10"/><text x="0" y="20" text-anchor="middle" font-family="Archivo Black" font-size="50" fill="#E2232E">ONE SOUND = EVERYONE FAILS</text></g></g>')
        tim=True; tag="olive" if k>=0.5 else None
    elif sc=="bot":
        m=mouth_at(T,"stickbot",tt)
        w_=classroom(tt,"b",mb=m,gshake=2)+light(0.22,0,tt,"b")
        P.append(shot(w_,(GX+BX)/2,900-60*k,0,tt)); tim=True; tag="stickbot"
    elif sc=="rumble":
        # barriga a roncar: zoom brusco na barriga, o Gus aperta-a
        w_=classroom(tt,"r",gus_expr="strain",gshake=6)+light(0.2,0.3*k,tt,"r")
        P.append(shot(w_,GX,780-120*ease(k),6,tt))
        P.append(burst(540,1500,"GRRRUMBLE",eout(lt/0.2)*(1-0.15*k),"#5A3A8A",-5,58)); cap=None; tim=True
    elif sc=="squeak":
        # chiado! todos olham para o Gus
        look=lt>0.3
        w_=classroom(tt,"s",gus_expr="scared",olive_expr="angry" if look else "surprised",bot_expr="suspicious" if look else "surprised",gus_arms=("shrug","shrug") if look else ("clench","clench"),olive_arms=("point","down") if look else ("down","down"),bot_arms=("down","point") if look else ("down","down"))+light(0.22,0,tt,"s")
        P.append(shot(w_,540,1080,8*max(0,1-lt/0.3),tt))
        if lt<0.45: P.append(burst(540,1500,"SQUEAK!",eout(lt/0.12),"#E2232E",6))
        if look: P.append(''.join(f'<path d="M{x},{1010} l{(GX-x)*0.25},20" stroke="#E2232E" stroke-width="10" stroke-linecap="round" opacity=".8"/>' for x in (250,840)))
        cap=None; tim=True
    elif sc=="chair":
        m=mouth_at(T,"stickbot",tt)
        w_=classroom(tt,"c",gus_expr="happy" if k>0.5 else "scared",bot_expr="neutral",mb=m)+light(0.25,0,tt,"c")
        P.append(shot(w_,BX-150,820,0,tt)); tag="stickbot"; tim=True
    elif sc=="count":
        # 0:03… 0:02… 0:01 — três grandes planos cada vez mais apertados
        n=min(2,int(k*3)); txt=f"0:0{3-n}"
        w_=classroom(tt,"n",gus_expr="sick" if n==2 else "strain",gshake=4+4*n)+light(0.2,0.25*n,tt,"n")
        P.append(shot(w_,GX,860-60*n,3+2*n,tt))
        P.append(timer_ui(txt,True,1-((k*3)%1),540,360,1.6)); cap=None
    elif sc=="over":
        m=mouth_at(T,"stickbot",tt)
        w_=classroom(tt,"o",gus_expr="surprised",bot_expr="happy",mb=m)+light(0.3,0,tt,"o")
        P.append(shot(w_,(GX+BX)/2-40,980,0,tt)); P.append(timer_ui("0:00",False,0,820,420)); tag="stickbot"
    elif sc=="didit":
        # o Gus salta de alegria
        m=mouth_at(T,"gus",tt); jump=-170*math.sin(math.pi*min(1,k*1.1))
        w_=classroom(tt,"d",gus_expr="laugh",olive_expr="neutral",bot_expr="neutral",mg=m,gus_arms=("fist_up","fist_up"),gus_top=TOP+jump)+light(0.3,0,tt,"d")
        P.append(shot(w_,GX,920,0,tt)); tag="gus"
    elif sc=="toot":
        # aterragem: PFFRRT + nuvem verde (cartoon)
        w_=classroom(tt,"t",gus_expr="embarrassed",olive_expr="surprised",bot_expr="surprised",gus_arms=("fist_up","fist_up"),extra=gas(GX,1400,k*1.4,tt,1.1))+light(0.2,0,tt,"t",0.12*k)
        P.append(shot(w_,GX,880+160*k,18*(1-k),tt))
        P.append(burst(540,330,"PFFRRRT!",1.25*eout(lt/0.15),"#3E7A1E",-6,70)); cap=None
    elif sc=="fail":
        # alarme do StickBot, papéis a voar com F
        m=mouth_at(T,"stickbot",tt)
        rr=random.Random(7)
        papers=''.join(paper(rr.uniform(-200,1300)+60*math.sin(tt*3+j), 1500-900*((k*1.2+j*0.13)%1.1), rr.uniform(-40,40)+tt*90*(1 if j%2 else -1),0.9,"F" if j%3==0 else None) for j in range(9))
        w_=classroom(tt,"f",gus_expr="embarrassed",olive_expr="angry",bot_expr="angry",mb=m,olive_arms=("facepalm","down"))+light(0.15,0.45,tt,"f")+gas(GX,1390,1.0,tt,1.1)+papers
        P.append(shot(w_,540,1080,4,tt)); tag="stickbot"
    elif sc=="olive":
        # punchline visual: extreme close-up da Olive, impávida, com a nuvem a passar
        m=mouth_at(T,"olive",tt)
        w_=classroom(tt,"v",gus_expr="embarrassed",olive_expr="neutral",mo=m,extra='',olive_arms=("cross","cross"))
        w_+=gas(OX+230-110*k,1080,1.0,tt,0.8)+light(0.25,0,tt,"v",0.10)
        P.append(shot(w_,OX+60,640,0,tt)); tag="olive"
    elif sc=="cta":
        # CTA pequeno sobre o grande plano do Gus a inchar outra vez: "RETAKE 0:20" (liga ao fotograma 0)
        w_=classroom(tt,"z",gshake=3)+light(0.22,0,tt,"z")
        P.append(shot(w_,GX-60,820,0,tt))
        P.append(timer_ui("0:20",True,0.5+0.5*math.sin(tt*8),820,420))
        P.append(f'<text x="820" y="560" text-anchor="middle" font-family="Archivo Black" font-size="46" fill="#FFFFFF" stroke="{K}" stroke-width="3">RETAKE</text>')
        kk=eout(lt/0.2)
        P.append(f'<g transform="translate(540,{1700+200*(1-kk):.0f})"><rect x="-470" y="-95" width="940" height="190" rx="40" fill="#FFE04A" stroke="{K}" stroke-width="10"/>'
                 f'<text x="0" y="-12" text-anchor="middle" font-family="Archivo Black" font-size="62" fill="{K}">COULD YOU HOLD IT?</text>'
                 f'<text x="0" y="62" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="50" fill="#E2232E">COMMENT YES or NO ▼</text></g>')
        cap=None
    if tim:
        rt=tleft(tt); P.append(timer_ui(rt,True,0.5+0.5*math.sin(tt*9) if int(rt[2:])<=10 else 0))
    if tag: P.append(name_tag(tag,lt))
    P.append(caption(cap,1.0 if T['id']=='l1' else lt) if cap else '')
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
nome=f'Palitoons_S05_The_Quietest_Exam_Ever_gancho_{HOOK}'
final=os.path.join(OUT,nome+'.mp4')
V5="highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,acompressor=threshold=-26dB:ratio=4:attack=4:release=80:makeup=3,volume=13dB,alimiter=limit=0.8:attack=0.5:release=40:level=false,asoftclip=type=tanh:threshold=0.8"
G=float(os.environ.get("MASTER_GAIN","0"))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',os.path.join(OUT,'mix.wav'),'-af',(f"volume={G}dB," if G else "")+V5,'-ar','48000',os.path.join(OUT,'master.wav')],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',os.path.join(FR,'f%04d.png'),'-i',os.path.join(OUT,'master.wav'),
 '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',final],check=True)
def ts(x): h=int(x//3600); m_=int(x%3600//60); s_=x%60; return f"{h:02d}:{m_:02d}:{int(s_):02d},{int((s_%1)*1000):03d}"
with open(os.path.join(OUT,f'Palitoons_S05_gancho_{HOOK}_legendas_PT.srt'),'w') as S, open(os.path.join(OUT,f'Palitoons_S05_gancho_{HOOK}_legendas_EN.srt'),'w') as SE:
    n=1
    for T in timeline:
        if not T.get("en"): continue
        S.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['pt']}\n\n"); SE.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['en']}\n\n"); n+=1
print("DUR",round(DUR,2),"frames",NFR,final)
