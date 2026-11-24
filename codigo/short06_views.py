# Short 06 — "StickBot got me 1M views" (Lexi Likes + StickBot + Olive). 1080x1920, 30 fps.
# Regras 23/11/2026: cenário inteiro no ecrã, personagens de corpo inteiro (~27% da altura), zoom máx. 5%,
# várias poses e movimento contínuo, um som por ação (sem música), rig + rig_plus ("OK toque").
# Uso (na pasta com kokoro-v1.0.onnx e voices-v1.0.bin):
#   python3 short06_views.py <pasta_saida> [so_audio|still <s>...|storyboard|animatic|frames ini fim|final]
import os, sys, subprocess, math, random, json
import numpy as np, soundfile as sf
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from premium import defs, K
import rig
import rig_plus
from rig_plus import walk_legs, walk_arms
from rig import RINGGLOW, CHARS, E

OUT=sys.argv[1] if len(sys.argv)>1 else 'short06'; os.makedirs(OUT,exist_ok=True)
MODO=sys.argv[2] if len(sys.argv)>2 else 'tudo'
FR=os.path.join(OUT,'frames'); os.makedirs(FR,exist_ok=True)
FPS=30; W,H=1080,1920; SR=44100; GAP=0.10
SONS=os.environ.get("SONS",os.path.join(AQUI,'..','sons'))

# ---------------------------------------------------------------------------------
SEGS=[
 ("l1","hook","07_Influencer","StickBot! One million views. Now!","StickBot! One MILLION views. NOW!","StickBot! Um milhão de visualizações. JÁ!",None),
 ("l2","ok","05_Palito_IA","Command accepted.","Command accepted.","Comando aceite.",None),
 ("tap","tap",None,None,None,None,3.3),
 ("l3","famous","07_Influencer","I'm famous!","I'M FAMOUS!","SOU FAMOSA!",None),
 ("door","door",None,None,None,None,0.55),
 ("l4","olive","02_Azeitona","Cool. Who watched it?","Cool. Who watched it?","Fixe. Quem é que viu?",None),
 ("l5","anal","05_Palito_IA","Analyzing... Viewers: one.","Analyzing... Viewers: ONE.","A analisar... Espectadores: UM.",None),
 ("beat","beat",None,None,None,None,0.45),
 ("l6","me","05_Palito_IA","It was me.","It was ME.","Fui EU.",None),
 ("react","react",None,None,None,None,1.35),
 ("cta","cta",None,None,None,None,1.4),
]
KEY={"07_Influencer":"lexi","05_Palito_IA":"stickbot","02_Azeitona":"olive"}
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
    for S in SEGS:
        sid,scene,who,txt,en,pt,dur=S
        if who is None:
            timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+dur,en=en,pt=pt)); t+=dur; continue
        mp3=os.path.join(OUT,f'{sid}.mp3'); GV.falar(who,txt,mp3); a=load(mp3)
        lead=0.03 if sid=="l1" else 0.06
        vis={KEY[who]: lipsync(mp3,txt)}
        s=int((t+lead)*SR); audio[s:s+len(a)]+=a*0.9
        d=len(a)/SR+lead
        timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+d+GAP,talk0=t+lead,talk1=t+d,vis=vis,en=en,pt=pt)); t+=d+GAP
    DUR=t
    # ---------------- SFX: um som por ação (biblioteca PALITOS\sons + síntese), sem música ----------------
    random.seed(6); np.random.seed(6)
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
    def counter_ticks(d):
        # contador a subir: cliques cada vez mais rápidos e agudos (um único som contínuo)
        out=np.zeros(int(SR*d),np.float32); tt_=0.0; k=0
        while tt_<d-0.05:
            p=tt_/d; f=700+900*p
            c=tone(f,0.035,0.16,dec=60); s=int(tt_*SR); n=min(len(c),len(out)-s); out[s:s+n]+=c[:n]
            tt_+=max(0.028,0.16*(1-p)**1.6); k+=1
        return out
    n=len(audio)
    room=np.convolve(np.random.randn(n),np.ones(90)/90,'same'); room/=np.abs(room).max()+1e-9
    audio+=(room*0.010).astype(np.float32)
    notif=lib('cartoon/notificacao.wav'); pop=lib('cartoon/pop.wav'); scratch=lib('cartoon/risco_disco.wav')
    door=lib('portas/door_open_1.wav')
    queda=lib('cartoon/queda.wav'); brilho=lib('cartoon/brilho.wav')
    for T in timeline:
        i=T["id"]; a,b=T["t0"],T["t1"]
        if i=="l2": add(tone(1320,0.22,0.22,dec=7),T["talk1"]+0.02)                 # "bip" de comando aceite
        if i=="tap": add(counter_ticks(b-a-0.15),a+0.05,1.0)                        # contador a disparar
        if i=="l3": add(pop,a-0.02,0.55)                                            # confettis no 1.000.000 (antes da fala)
        if i=="door" and door is not None: add(door,a,0.8)                          # porta a abrir
        if i=="beat": add(tone(220,0.4,0.08,dec=2),a+0.02)                          # zumbido de processamento
        if i=="react": add(scratch,a,0.7); add(queda,a+0.6,0.55)                    # disco a riscar · telemóvel a cair
        if i=="cta": add(notif,a+0.25,0.45)                                         # "seguir"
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
    return "".join(o), 110+hgt

NOMES={"olive":("OLIVE",CHARS["olive"]["base"]),"lexi":("LEXI LIKES",CHARS["lexi"]["shirt"]),"stickbot":("STICKBOT",CHARS["stickbot"]["shade"])}
def name_tag(who,lt,x,y):
    nm,col=NOMES[who]; k=eout(lt/0.25)
    w=len(nm)*34+80
    return (f'<g transform="translate({x-(w+x)*(1-k):.1f},{y})"><rect x="0" y="0" width="{w}" height="78" rx="18" fill="#FFFFFF" stroke="{K}" stroke-width="7"/>'
            f'<rect x="0" y="0" width="28" height="78" rx="12" fill="{col}" stroke="{K}" stroke-width="7"/>'
            f'<text x="46" y="56" font-family="Archivo Black" font-size="40" fill="{K}">{nm}</text></g>')

# ---------------------------------------------------------------------------------
SC=0.88; FLOOR=1570
TOP_STAND=FLOOR-SC*544; TOP_SIT=FLOOR-SC*544+8
LX=515; BX=860; OX_END=185; DOORX=190
SCR=(328,560,460,330)   # monitor: x, y, largura, altura (em cima do móvel)
rig.LEGS["sit"]=[((-32,0),(-56,24),(-52,92)),((32,0),(56,24),(52,92))]
rig.ARMS["self"]=[(0,0),(26,62),(-34,28)]            # StickBot aponta para si próprio
rig.ARMS["phone"]=[(0,0),(30,60),(-18,40)]            # segura o telemóvel à frente do peito
rig.FRONT.update({"self","phone"})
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

# contador de visualizações
def views_at(tt):
    a,b=S("tap",0.15),T_of("tap")["t1"]-0.12
    if tt<a: return 3
    if tt>=b: return 1000000
    p=(tt-a)/(b-a); return int(3*(1000000/3)**(p**1.35))

def agenda():
    A={}
    A["lexi"]=[(0,"angry",("hips","point")),(S("l2"),"smug",("hips","selfie")),
        (S("tap"),"happy",("hips","selfie")),(S("tap",0.5),"love",("both_up","both_up")),(S("tap",1.0),"smug",("wave","selfie")),
        (S("tap",1.5),"laugh",("fist_up","fist_up")),(S("tap",2.0),"love",("hips","selfie")),(S("tap",2.5),"smug",("both_up","both_up")),
        (S("tap",2.95),"happy",("hips","selfie")),(S("l3"),"laugh",("fist_up","fist_up")),(S("door"),"happy",("hips","selfie")),
        (S("l4"),"smug",("hips","selfie")),(S("l5"),"happy",("hips","selfie")),(S("beat"),"suspicious",("hips","selfie")),
        (S("l6"),"neutral",("down","selfie")),(S("react"),"shocked",("down","down")),(S("react",0.5),"crying",("down","down")),
        (S("cta"),"pout",("down","down"))]
    A["stickbot"]=[(0,"neutral",("down","phone")),(S("l2"),"happy",("talk","phone")),(S("tap"),"determined",("down","phone")),
        (S("l3"),"happy",("down","phone")),(S("l4"),"neutral",("down","phone")),(S("l5"),"neutral",("talk","phone")),
        (S("beat"),"neutral",("down","phone")),(S("l6"),"happy",("self","phone")),(S("react"),"happy",("wave","phone")),(S("cta"),"happy",("wave","phone"))]
    A["olive"]=[(0,"neutral",("down","down")),(S("l4"),"deadpan",("cross","cross")),(S("l4",0.6),"suspicious",("talk","cross")),
        (S("l5"),"suspicious",("cross","cross")),(S("l6"),"deadpan",("cross","cross")),(S("react"),"smug",("cross","cross")),(S("cta"),"deadpan",("cross","cross"))]
    for c in A: A[c].insert(0,(-99,A[c][0][1],A[c][0][2]))
    return A
AG=None
def state(c,tt):
    i=max(j for j,(t0,_,_) in enumerate(AG[c]) if tt>=t0)
    t0,ex,arms=AG[c][i]; prev=AG[c][i-1][2] if i>0 else arms
    k=ease((tt-t0)/0.2)
    return ex,(arms_mix(prev[0],arms[0],k),arms_mix(prev[1],arms[1],k))

# ---------------------------------------------------------------------------------
# CENÁRIO NOVO — "estúdio da Lexi": desenhado para 1080x1920, tudo inteiro no ecrã.
def fmt(n): return f"{n:,}"
def studio_bg(tt,uid,screen):
    o=[]
    o.append(f'<defs><linearGradient id="wl{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7D9EA"/><stop offset="1" stop-color="#EEC3DC"/></linearGradient>'
             f'<linearGradient id="fl{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8915C"/><stop offset="1" stop-color="#A9713F"/></linearGradient>'
             f'<radialGradient id="vg{uid}" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".26"/></radialGradient></defs>')
    o.append(f'<rect width="{W}" height="1160" fill="url(#wl{uid})"/>')
    o.append(''.join(f'<rect x="{x}" y="0" width="45" height="1160" fill="#FFFFFF14"/>' for x in range(0,W,90)))
    o.append(f'<rect width="{W}" height="64" fill="#D9A9C6"/><path d="M0,64 H{W}" stroke="{K}" stroke-width="7"/>')
    # luzes de fada (LED) no teto
    o.append(f'<path d="M30,86 Q270,140 540,96 Q810,140 1050,86" stroke="{K}" stroke-width="4" fill="none"/>')
    for j in range(13):
        x=30+j*85; y=86+38*math.sin(math.pi*((x-30)%510)/510)
        on=0.55+0.45*math.sin(tt*5+j)
        o.append(f'<circle cx="{x:.0f}" cy="{y+10:.0f}" r="10" fill="#FFE57A" stroke="{K}" stroke-width="3" opacity="{0.6+0.4*on:.2f}"/>')
    # rodapé
    o.append(f'<rect y="1132" width="{W}" height="28" fill="#FFFFFF" /><path d="M0,1132 H{W}" stroke="{K}" stroke-width="6"/>')
    # porta (esquerda), tamanho normal, assente no rodapé (y 1160)
    dx0,dy0,dw,dh=74,590,220,570
    op=screen.get("door",0.0)
    o.append(f'<rect x="{dx0-16}" y="{dy0-16}" width="{dw+32}" height="{dh+16}" rx="8" fill="#FFFFFF" stroke="{K}" stroke-width="8"/>')
    o.append(f'<rect x="{dx0}" y="{dy0}" width="{dw}" height="{dh}" fill="#3B2A38" stroke="{K}" stroke-width="6"/>')
    pw=dw*(1-0.82*op)
    o.append(f'<rect x="{dx0}" y="{dy0}" width="{pw:.0f}" height="{dh}" rx="6" fill="#B07A55" stroke="{K}" stroke-width="7"/>'
             f'<rect x="{dx0+pw*0.15:.0f}" y="{dy0+36}" width="{pw*0.70:.0f}" height="210" rx="8" fill="none" stroke="#8C5D3E" stroke-width="6"/>'
             f'<rect x="{dx0+pw*0.15:.0f}" y="{dy0+290}" width="{pw*0.70:.0f}" height="240" rx="8" fill="none" stroke="#8C5D3E" stroke-width="6"/>'
             f'<circle cx="{dx0+pw-24:.0f}" cy="{dy0+300}" r="12" fill="#F4D35E" stroke="{K}" stroke-width="4"/>')
    # cartaz "#CONTENT" (parede direita, por baixo da prateleira)
    o.append(f'<g transform="rotate(4 945 870)"><rect x="860" y="760" width="170" height="210" rx="10" fill="#FFFFFF" stroke="{K}" stroke-width="7"/>'
             f'<rect x="874" y="774" width="142" height="122" rx="6" fill="#FF7EB6"/>'
             f'<path d="M945,792 l14,30 33,3 -25,22 8,33 -30,-17 -30,17 8,-33 -25,-22 33,-3z" fill="#FFE04A" stroke="{K}" stroke-width="5"/>'
             f'<text x="945" y="940" text-anchor="middle" font-family="Archivo Black" font-size="27" fill="{K}">#CONTENT</text></g>')
    # prateleira com planta e troféu (direita)
    o.append(f'<rect x="842" y="700" width="200" height="22" rx="6" fill="#B07A55" stroke="{K}" stroke-width="6"/>'
             f'<path d="M870,700 l8,-62 h44 l8,62z" fill="#D9774A" stroke="{K}" stroke-width="5"/>'
             f'<path d="M900,640 q-34,-56 -6,-100 M900,640 q30,-50 10,-92 M900,640 q-4,-60 2,-110" stroke="#3E8E41" stroke-width="12" fill="none" stroke-linecap="round"/>'
             f'<path d="M972,700 v-26 h40 v26z M962,620 h60 q0,52 -30,54 q-30,-2 -30,-54z" fill="#F4C430" stroke="{K}" stroke-width="5"/>'
             f'<text x="992" y="660" text-anchor="middle" font-family="Archivo Black" font-size="26" fill="{K}">#1</text>')
    # MÓVEL (aparador) encostado à parede + MONITOR em cima — tudo inteiro
    o.append(f'<rect x="318" y="958" width="480" height="202" rx="12" fill="#F4F1E8" stroke="{K}" stroke-width="8"/>'
             f'<path d="M558,966 V1152" stroke="{K}" stroke-width="6"/>'
             f'<rect x="336" y="976" width="206" height="160" rx="8" fill="#EDE6D6" stroke="{K}" stroke-width="5"/>'
             f'<rect x="574" y="976" width="206" height="160" rx="8" fill="#EDE6D6" stroke="{K}" stroke-width="5"/>'
             f'<circle cx="524" cy="1056" r="9" fill="#C9A44A" stroke="{K}" stroke-width="3"/><circle cx="592" cy="1056" r="9" fill="#C9A44A" stroke="{K}" stroke-width="3"/>'
             f'<rect x="330" y="944" width="456" height="20" rx="8" fill="#D9CDB4" stroke="{K}" stroke-width="6"/>')
    sx0,sy0,sw,sh=SCR
    o.append(f'<rect x="{sx0-16}" y="{sy0-16}" width="{sw+32}" height="{sh+32}" rx="22" fill="#222" stroke="{K}" stroke-width="9"/>')
    bgc=screen.get("bg","#121826")
    o.append(f'<rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh}" rx="10" fill="{bgc}"/>')
    o.append(f'<path d="M{sx0+sw/2-40},{sy0+sh+16} l-26,{944-(sy0+sh+16)} h132 l-26,{-(944-(sy0+sh+16))}z" fill="#333" stroke="{K}" stroke-width="6"/>')
    o.append(screen.get("svg",""))
    # caixa de som pequena e candeeiro em cima do móvel
    o.append(f'<rect x="740" y="870" width="44" height="74" rx="8" fill="#444" stroke="{K}" stroke-width="5"/><circle cx="762" cy="918" r="12" fill="#222" stroke="#666" stroke-width="3"/>')
    return "".join(o)

def floor_bg(uid):
    o=[f'<rect y="1160" width="{W}" height="{H-1160}" fill="url(#fl{uid})"/><path d="M0,1160 H{W}" stroke="{K}" stroke-width="10"/>']
    o.append(''.join(f'<path d="M{x},1160 L{540+(x-540)*2.2:.0f},{H}" stroke="#00000020" stroke-width="5"/>' for x in range(-180,1300,120)))
    o.append(''.join(f'<path d="M0,{y} H{W}" stroke="#00000012" stroke-width="4"/>' for y in (1260,1390,1560,1760)))
    # tapete redondo
    o.append(f'<ellipse cx="560" cy="1640" rx="440" ry="120" fill="#B9A3E8" stroke="{K}" stroke-width="8"/><ellipse cx="560" cy="1640" rx="330" ry="84" fill="none" stroke="#9A82D4" stroke-width="8"/>')
    return "".join(o)

def sofa_back(x):
    s=SC; seat=TOP_SIT+s*447+6
    return (f'<ellipse cx="{x}" cy="{FLOOR+14}" rx="175" ry="18" fill="#00000030"/>'
            f'<rect x="{x-165}" y="{seat-250}" width="330" height="270" rx="56" fill="#5CC6C0" stroke="{K}" stroke-width="9"/>'
            f'<rect x="{x-140}" y="{seat-222}" width="132" height="170" rx="40" fill="#79D6D0" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x+8}" y="{seat-222}" width="132" height="170" rx="40" fill="#79D6D0" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x-164}" y="{seat-10}" width="328" height="70" rx="26" fill="#48AFA9" stroke="{K}" stroke-width="8"/>'
            f'<path d="M{x-140},{seat+60} v{FLOOR-seat-60} M{x+140},{seat+60} v{FLOOR-seat-60}" stroke="#7A4E2F" stroke-width="16" stroke-linecap="round"/>')
def sofa_front(x):
    s=SC; seat=TOP_SIT+s*447+6
    return (f'<rect x="{x-176}" y="{seat-90}" width="50" height="170" rx="24" fill="#5CC6C0" stroke="{K}" stroke-width="8"/>'
            f'<rect x="{x+126}" y="{seat-90}" width="50" height="170" rx="24" fill="#5CC6C0" stroke="{K}" stroke-width="8"/>')

# ---------------------------------------------------------------------------------
def actor3(c,expr,arms,legs,tt,m=0.0,uid="a",cx=0,top=0,blink_off=0.0,shake=0.0,sq=(1.0,1.0),bob=True,breath=1.0):
    C=CHARS[c]; b,hands,jy=rig.body(c,0,322,arms,legs)
    if C.get("robot"): m=mnum(m)
    hx,hy=0,C["hyo"]
    bl=((tt+blink_off)%3.6)<0.09 and expr not in("shocked","pop")
    behind=C["acc"](hx,hy,expr,False) if C["acc"] else ""
    f=rig.face(c,expr,hx,hy,m,uid,back=False,blink=bl)
    pr=rig.props(c,hands,arms,322,0)
    extra=''
    if c=="stickbot" and "phone" in arms[1]:
        px,py=hands[1]
        g=0.5+0.5*math.sin(tt*30) if tapping(tt) else 0.3
        extra=(f'<g transform="rotate(-12 {px} {py})"><rect x="{px-30}" y="{py-96}" width="60" height="104" rx="12" fill="#222" stroke="{K}" stroke-width="7"/>'
               f'<rect x="{px-22}" y="{py-86}" width="44" height="80" rx="6" fill="#59C1FF" opacity="{0.5+0.5*g:.2f}"/>'
               f'<path d="M{px-8},{py-60} l18,14 -18,14z" fill="#FFFFFF"/></g>'+rig._hand(px,py,C["skin"]))
    sx=shake*math.sin(tt*57)
    yb=(-3*math.sin(tt*2.4+blink_off)*breath-3*mnum(m)) if bob else 0
    sqx,sqy=sq; foot=544
    inner=f'<g transform="translate(0,{jy})">{behind}{b}{pr}{extra}{f}</g>'
    return f'<g transform="translate({cx+sx:.1f},{top+yb:.1f}) scale({SC}) translate(0,{foot}) scale({sqx:.3f},{sqy:.3f}) translate(0,{-foot})">{inner}</g>'
def tapping(tt): return S("tap")<=tt<T_of("tap")["t1"]

def confetti(tt,t0,n=40):
    k=tt-t0
    if k<0 or k>2.2: return ''
    rr=random.Random(3); o=[]
    cols=["#FF4F7A","#FFE04A","#59C1FF","#7BC26A","#B48CFF"]
    for j in range(n):
        x=rr.uniform(120,960)+40*math.sin(k*3+j); y=560+rr.uniform(-80,40)+k*(480+rr.uniform(0,260))
        if y>FLOOR: continue
        o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="18" height="10" rx="2" fill="{cols[j%5]}" transform="rotate({(k*400+j*37)%360:.0f} {x:.0f} {y:.0f})" opacity="{max(0,1-k/2.2):.2f}"/>')
    return "".join(o)
def plus_ones(tt):
    if not tapping(tt): return ''
    o=[]; a=S("tap")
    for j in range(10):
        p=((tt-a)*2.2+j*0.1)%1.0
        x=lerp(BX-40,558,p)+30*math.sin(j*1.7); y=lerp(1200,760,p)
        o.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-family="Archivo Black" font-size="{34+10*(1-p):.0f}" fill="#FF4F7A" stroke="{K}" stroke-width="2" opacity="{(1-p):.2f}">+1</text>')
    return "".join(o)
def phone_drop(tt):
    a=S("react",0.25)
    if tt<a: return ''
    k=min(1,(tt-a)/0.4); x=LX+105+20*k; y=lerp(TOP_STAND+SC*240,FLOOR-20,k*k); rot=k*200
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f})"><rect x="-26" y="-46" width="52" height="92" rx="10" fill="#222" stroke="{K}" stroke-width="7"/>'
            f'<rect x="-18" y="-38" width="36" height="72" rx="5" fill="#59C1FF"/></g>')

def screen_content(tt):
    sid=seg_at(tt)["id"]; sx0,sy0,sw,sh=SCR; cx=sx0+sw/2
    v=views_at(tt); o=[]
    if sid in("l5","beat","l6","react") and tt>=S("l5",0.6):
        # painel de análise
        o.append(f'<text x="{cx}" y="{sy0+62}" text-anchor="middle" font-family="Archivo Black" font-size="34" fill="#59C1FF">ANALYTICS</text>'
                 f'<text x="{sx0+40}" y="{sy0+136}" font-family="Poppins" font-weight="800" font-size="40" fill="#FFFFFF">VIEWS: {fmt(v)}</text>'
                 f'<text x="{sx0+40}" y="{sy0+204}" font-family="Poppins" font-weight="800" font-size="40" fill="#FFE04A">VIEWERS: 1</text>')
        if tt>=S("l6"):
            # avatar do StickBot como único espectador
            o.append(f'<g transform="translate({cx},{sy0+275})"><circle r="38" fill="#C9D2DD" stroke="#FFFFFF" stroke-width="5"/>'
                     f'<rect x="-22" y="-12" width="44" height="20" rx="6" fill="#121826"/><circle cx="-10" cy="-2" r="5" fill="#59C1FF"/><circle cx="10" cy="-2" r="5" fill="#59C1FF"/>'
                     f'<path d="M0,-38 v-14" stroke="#FFFFFF" stroke-width="5"/></g>'
                     f'<text x="{cx+60}" y="{sy0+288}" font-family="Poppins" font-weight="800" font-size="30" fill="#FFFFFF">= YOU-KNOW-WHO</text>' if False else
                     f'<g transform="translate({cx},{sy0+275})"><circle r="38" fill="#C9D2DD" stroke="#FFFFFF" stroke-width="5"/>'
                     f'<rect x="-22" y="-12" width="44" height="20" rx="6" fill="#121826"/><circle cx="-10" cy="-2" r="5" fill="#59C1FF"/><circle cx="10" cy="-2" r="5" fill="#59C1FF"/></g>')
        return "".join(o),"#121826"
    if sid=="cta":
        k=0.5+0.5*math.sin(tt*9)
        o.append(f'<text x="{cx}" y="{sy0+120}" text-anchor="middle" font-family="Archivo Black" font-size="56" fill="#FFFFFF">BE VIEWER</text>'
                 f'<text x="{cx}" y="{sy0+214}" text-anchor="middle" font-family="Archivo Black" font-size="96" fill="#FFE04A">#2</text>'
                 f'<g transform="translate({cx},{sy0+275}) scale({1+0.06*k:.3f})"><rect x="-120" y="-34" width="240" height="68" rx="34" fill="#E2232E" stroke="#FFFFFF" stroke-width="5"/>'
                 f'<text x="0" y="16" text-anchor="middle" font-family="Archivo Black" font-size="40" fill="#FFFFFF">FOLLOW</text></g>')
        return "".join(o),"#1A0F2E"
    big=v>=1000000
    col="#FF4F5E" if v<1000 else ("#FFE04A" if not big else "#4CD964")
    pulse=1+0.05*math.sin(tt*14) if (tapping(tt) or big) else 1.0
    fs=88 if v<1000000 else 74
    o.append(f'<text x="{cx}" y="{sy0+70}" text-anchor="middle" font-family="Archivo Black" font-size="34" fill="#FFFFFF" opacity=".85">LEXI LIKES · NEW VIDEO</text>'
             f'<g transform="translate({cx},{sy0+190}) scale({pulse:.3f})"><text x="0" y="0" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="bold" font-size="{fs}" fill="{col}">{fmt(v)}</text></g>'
             f'<text x="{cx}" y="{sy0+260}" text-anchor="middle" font-family="Archivo Black" font-size="44" fill="#FFFFFF">VIEWS</text>')
    if v<1000:
        o.append(f'<text x="{cx}" y="{sy0+312}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="28" fill="#FF8A80">(sad)</text>')
    return "".join(o),"#121826"

def camera(content,fx,fy,z=1.0,shake=0.0,tt=0.0):
    z=max(1.0,min(1.05,z)); vw,vh=W/z,H/z
    x0=min(max(fx-vw/2,0),W-vw); y0=min(max(fy-vh/2,0),H-vh)
    m=(W-vw)/2; sx=max(-m,min(m,shake*math.sin(tt*61))) if z>1.001 else 0; sy=max(-m,min(m,shake*math.cos(tt*47))) if z>1.001 else 0
    x0=min(max(x0+sx,0),W-vw); y0=min(max(y0+sy,0),H-vh)
    return f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="{x0:.1f} {y0:.1f} {vw:.1f} {vh:.1f}">{content}</svg>'

def olive_pos(tt):
    """Olive entra pela porta (aparece no vão) e anda até ao lugar."""
    a=S("door",0.15); b=S("l4",0.55)
    if tt<a: return None
    k=ease((tt-a)/(b-a)); x=lerp(DOORX,OX_END+10,k)
    walking=tt<b
    return x,walking,k

def scene(tt):
    T=seg_at(tt); sid=T["id"]; lt=tt-T["t0"]; dur=T["t1"]-T["t0"]; k=lt/max(dur,1e-6)
    uid="u"
    svg,bgc=screen_content(tt)
    dooro=0.0
    if tt>=S("door"): dooro=ease((tt-S("door"))/0.3)
    if tt>=S("l4",0.8): dooro=1-ease((tt-S("l4",0.8))/0.35)
    W_=[studio_bg(tt,uid,{"svg":svg,"bg":bgc,"door":dooro,"ring":0.5+0.5*math.sin(tt*2)}),floor_bg(uid)]
    # ---- StickBot no sofá (direita)
    exB,armsB=state("stickbot",tt); mB=mouth_at(T,"stickbot",tt) if sid in("l2","l5","l6") else 0.0
    if mB and armsB[0] in("talk","down"): armsB=(arms_mix("talk","down",0.5+0.5*math.sin(tt*6)),armsB[1])
    shB=3 if tapping(tt) else 0
    W_.append(sofa_back(BX)+actor3("stickbot",exB,armsB,"sit",tt,mB,"sb",BX,TOP_SIT,1.3,shake=shB)+sofa_front(BX))
    # ---- Olive (entra pela porta)
    op=olive_pos(tt)
    if op:
        x,walking,kk=op
        exO,armsO=state("olive",tt); mO=mouth_at(T,"olive",tt) if sid=="l4" else 0.0
        legs="stand"
        if walking:
            ph=(tt*1.9)%1.0; legs=walk_legs(ph); armsO=walk_arms(ph); exO="neutral" if sid!="l4" else exO
        if mO and not walking: armsO=(armsO[0],arms_mix("talk","cross",0.5+0.5*math.sin(tt*6)))
        W_.append(f'<ellipse cx="{x:.0f}" cy="{FLOOR+12}" rx="120" ry="16" fill="#00000030"/>'+actor3("olive",exO,armsO,legs,tt,mO,"ol",x,TOP_STAND,0.7,bob=not walking))
    # ---- Lexi (centro, de pé)
    exL,armsL=state("lexi",tt); mL=mouth_at(T,"lexi",tt) if sid in("l1","l3") else 0.0
    legs="stand"; y=TOP_STAND; sq=(1.0,1.0); shL=0
    if sid=="l1": shL=3*(1-k)
    if sid=="l3":
        p=min(1,lt/0.7); legs="jump" if 0.1<p<0.9 else "stand"
        y=TOP_STAND-150*math.sin(math.pi*p); sq=(0.92,1.1) if 0.1<p<0.35 else ((1.1,0.9) if p>=0.9 and lt<0.85 else (1,1))
    if sid=="tap":
        # dança: passos no lugar (pernas com joelho), saltinhos e balanço lateral bem visível
        ph=(tt*2.2)%1.0; legs=walk_legs(ph,stride=44,lift=34)
        y=TOP_STAND-34*abs(math.sin(tt*2.2*math.pi))
        sq=(1.04,0.96) if abs(math.sin(tt*2.2*math.pi))<0.15 else (1,1)
    if sid=="react": shL=6 if lt<0.4 else 0; sq=(1.06,0.94) if lt<0.12 else (1,1)
    xL=LX+(48*math.sin(tt*1.1*math.pi) if sid=="tap" else 0)
    W_.append(f'<ellipse cx="{xL:.0f}" cy="{FLOOR+12}" rx="125" ry="16" fill="#00000030"/>'+actor3("lexi",exL,armsL,legs,tt,mL,"lx",xL,y,0.0,shake=shL,sq=sq))
    if sid=="react" or sid=="cta": W_.append(phone_drop(tt))
    # ---- efeitos
    W_.append(plus_ones(tt))
    W_.append(confetti(tt,S("l3",-0.02)))
    # luz: punchline — desliga a luz quente, foco frio na Lexi
    if sid in("react","cta"):
        kk=ease((tt-S("react"))/0.15)
        W_.append(f'<rect width="{W}" height="{H}" fill="#1B1F3A" opacity="{0.28*kk:.2f}"/>'
                  f'<ellipse cx="{LX}" cy="{FLOOR-260}" rx="300" ry="420" fill="#BFD7FF" opacity="{0.10*kk:.2f}"/>')
    W_.append(f'<rect width="{W}" height="{H}" fill="url(#vg{uid})"/>')
    return "".join(W_),T,sid,lt,dur,k

def frame(f):
    tt=f/FPS; world,T,sid,lt,dur,k=scene(tt)
    P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW]
    cams={"l1":(LX,1150,1.0+0.03*ease(k),0),"l2":(BX-140,1150,1.02,0),"tap":(560,1000,1.0+0.03*ease(k),2),"l3":(LX,1000,1.02,4*(1-min(1,lt/0.4))),
          "door":(400,1150,1.0,0),"l4":(380,1150,1.02,0),"l5":(700,1000,1.0+0.02*ease(k),0),"beat":(600,1000,1.03,0),"l6":(BX-120,1100,1.04,0),
          "react":(LX,1150,1.05,6*(1-min(1,lt/0.4))),"cta":(560,960,1.0,0)}
    fx_,fy_,z,sh=cams.get(sid,(540,960,1.0,0))
    P.append(camera(world,fx_,fy_,z,sh,tt))
    cap=T.get("en"); bottom=110
    if cap:
        c_,bottom=caption(cap,1.0 if T['id']=='l1' else lt); P.append(c_)
    tag={"l1":"lexi","l2":"stickbot","l3":"lexi","l4":"olive","l5":"stickbot","l6":"stickbot"}.get(sid)
    if tag: P.append(name_tag(tag,lt,70,bottom+14))
    if sid=="tap":
        P.append(f'<g transform="translate(540,{bottom+70 if False else 230}) rotate(-3)"><rect x="-300" y="-56" width="600" height="112" rx="28" fill="#FFE04A" stroke="{K}" stroke-width="9"/>'
                 f'<text x="0" y="22" text-anchor="middle" font-family="Archivo Black" font-size="58" fill="#E2232E">REPLAY ×{min(999999,views_at(tt)-3):,}</text></g>')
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
    # quadros-chave a meio de cada beat; animatic = quadros fixos sobre o áudio final
    keys=[]
    for T in timeline:
        keys.append((T["t0"]+min(0.35,(T["t1"]-T["t0"])*0.5),T["id"]))
    keys[0]=(0.0,keys[0][1])
    sb=os.path.join(OUT,'sb'); os.makedirs(sb,exist_ok=True)
    for j,(t_,i) in enumerate(keys):
        p=os.path.join(sb,f'k{j:02d}.svg'); open(p,'w').write(frame(int(t_*FPS)))
        subprocess.run(['rsvg-convert','-w','540','-h','960',p,'-o',os.path.join(sb,f'k{j:02d}.png')],check=True)
    n=len(keys)
    # folha de contacto com o tempo de cada quadro
    lab=";".join(f"[{j}:v]drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='{keys[j][0]:.1f}s {keys[j][1]}':x=12:y=12:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.7[v{j}]" for j in range(n))
    ins=sum((['-i',os.path.join(sb,f'k{j:02d}.png')] for j in range(n)),[])
    cols=6; rows=math.ceil(n/cols)
    lay="|".join(f"{(j%cols)*540}_{(j//cols)*960}" for j in range(n))
    subprocess.run(['ffmpeg','-y','-loglevel','error',*ins,'-filter_complex',lab+";"+"".join(f"[v{j}]" for j in range(n))+f"xstack=inputs={n}:layout={lay}:fill=white,scale=iw/2:-1",os.path.join(OUT,'storyboard.png')],check=True)
    if MODO=='animatic':
        lst=os.path.join(sb,'list.txt')
        with open(lst,'w') as L:
            times=[k_[0] for k_ in keys]+[DUR]
            starts=[T["t0"] for T in timeline]+[DUR]
            for j in range(n):
                L.write(f"file 'k{j:02d}.png'\nduration {starts[j+1]-starts[j]:.3f}\n")
            L.write(f"file 'k{n-1:02d}.png'\n")
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-i',os.path.join(OUT,'mix.wav'),
                        '-vf','fps=30,scale=540:960,format=yuv420p','-c:v','libx264','-crf','23','-c:a','aac','-b:a','160k','-shortest',os.path.join(OUT,'S06_animatic.mp4')],check=True)
    sys.exit()
if MODO=='tudo': render(0,NFR)
nome='Palitoons_S06_StickBot_Got_Me_1M_Views'
final=os.path.join(OUT,nome+'.mp4')
V5="highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,acompressor=threshold=-26dB:ratio=4:attack=4:release=80:makeup=3,volume=13dB,alimiter=limit=0.8:attack=0.5:release=40:level=false,asoftclip=type=tanh:threshold=0.8"
G=float(os.environ.get("MASTER_GAIN","0"))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',os.path.join(OUT,'mix.wav'),'-af',(f"volume={G}dB," if G else "")+V5,'-ar','48000',os.path.join(OUT,'master.wav')],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',os.path.join(FR,'f%04d.png'),'-i',os.path.join(OUT,'master.wav'),
 '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',final],check=True)
def ts(x): h=int(x//3600); m_=int(x%3600//60); s_=x%60; return f"{h:02d}:{m_:02d}:{int(s_):02d},{int((s_%1)*1000):03d}"
with open(os.path.join(OUT,'Palitoons_S06_legendas_PT.srt'),'w') as S_, open(os.path.join(OUT,'Palitoons_S06_legendas_EN.srt'),'w') as SE:
    n=1
    for T in timeline:
        if not T.get("en"): continue
        S_.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['pt']}\n\n"); SE.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['en']}\n\n"); n+=1
print("DUR",round(DUR,2),"frames",NFR,final)
