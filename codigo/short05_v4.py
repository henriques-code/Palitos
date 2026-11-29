# Short 05 v4 (29/11/2026: gancho sem spoiler, meio mais curto com acting, twist "source: Olive", loop RETAKE, tudo acima de y=1600) — "The quietest exam ever" (Gassy Gus + Olive + StickBot). 1080x1920, 30 fps.
# v3: cenário inteiro no ecrã, corpo inteiro, alunos sentados, zoom máx. 5%, reações exageradas.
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
 ("l2","bot","05_Palito_IA","Silence: perfect.","Silence: PERFECT.","Silêncio: perfeito.",None),
 ("rum","rumble",None,None,None,None,1.05),
 ("sq","squeak",None,None,None,None,0.85),
 ("l3","chair","05_Palito_IA","Source: chair.","Source: chair.","Origem: cadeira.",None),
 ("cnt","count",None,None,None,None,1.2),
 ("l4","over","05_Palito_IA","Exam over.","Exam over.","Fim do exame.",None),
 ("l5","didit","04_Bufas","I did it!","I DID IT!","CONSEGUI!",None),
 ("toot","toot",None,None,None,None,0.75),
 ("l6","fail","05_Palito_IA","Sound detected. Everyone fails.","Sound detected. EVERYONE fails.","Som detetado. Chumbam TODOS.",None),
 ("l7","blame","05_Palito_IA","Correction. Source: Olive.","Correction... source: OLIVE.","Correção... origem: OLIVE.",None),
 ("l8","olive","02_Azeitona","Wow.","...Wow.","...Uau.",None),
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
        if sid=="l8": a=a*0.8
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
        if i=="l5": add(apito,a+0.05,0.35); add(whoosh,T["talk1"]-0.05,0.5); add(lib('cadeiras/fs232232_chair12_wav.wav'),a,0.45)
        if i=="toot": add(whoopee,a,1.0); add(toot,a+0.08,0.55); add(gasp,a+0.25,0.30)
        if i=="l6": add(alarm(min(1.2,b-a)),a,0.55); [add(flip[k%2],a+0.25+k*0.18,0.5) for k in range(5)]
        if i=="l7": add(tone(520,0.12,0.18,dec=12),a,1.0); add(tone(390,0.18,0.18,dec=10),a+0.14,1.0); add(whoosh,T["talk1"]-0.1,0.4)
        if i=="l8": add(grilos[:int(SR*(b-a))],a,0.2)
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

# =================================================================================
# v3 (23/11/2026) — "mais profissional": cenário desenhado para caber INTEIRO no 9:16,
# bonecos de corpo inteiro (~27% da altura), alunos sentados em carteiras de braço,
# gestos com transição suave, squash & stretch, reações exageradas, zoom máx. 5%.
# =================================================================================
SC=0.95
FLOOR=1570                       # y onde assentam pés e cadeiras
OX,GX,BX=215,545,875             # Olive (sentada), Gus (sentado), StickBot (de pé)
rig.LEGS["sit"]=[((-32,0),(-56,24),(-52,92)),((32,0),(56,24),(52,92))]
rig.ARMS["write"]=[(0,0),(48,46),(92,80)]          # mão no tampo da carteira (lado de fora)
rig.ARMS["nose"]=[(0,0),(18,-6),(-62,-118)]         # mão a tapar o nariz
rig.ARMS["fist_up"]=rig.ARMS["fist_up"]
rig.FRONT.update({"clench","nose"})
E["pop"]=dict(open=1.5,lid=0.0,pup=(0,0),ps=0.42,brow=(-32,-34),mouth="o",fx=["sweat"])
E["deadpan"]=dict(open=0.62,lid=0.42,pup=(0,0),ps=1.0,brow=(0,0),mouth="flat",fx=[])
E["side"]=dict(open=0.8,lid=0.35,pup=(13,2),ps=0.55,brow=(10,-6),mouth="flat",fx=[])

def lerp(a,b,t): return a+(b-a)*t
_mixn=[0]
def arms_mix(a,b,t):
    """Interpola dois braços do rig (transição suave entre gestos)."""
    if t<=0.001 or a==b: return a
    if t>=0.999: return b
    A,B=rig.ARMS[a],rig.ARMS[b]
    key=f"mx_{a}_{b}_{int(t*20)}"
    if key not in rig.ARMS:
        rig.ARMS[key]=[(lerp(p[0],q[0],t),lerp(p[1],q[1],t)) for p,q in zip(A,B)]
        if a in rig.FRONT or b in rig.FRONT:
            if t>0.5 and b in rig.FRONT or t<=0.5 and a in rig.FRONT: rig.FRONT.add(key)
    return key

def T_of(i): return [x for x in timeline if x["id"]==i][0]
def seg_at(tt):
    cur=timeline[0]
    for T in timeline:
        if tt>=T["t0"]: cur=T
    return cur
def tleft(tt):
    t_over=T_of("l4")["t0"]; t0=T_of("l1")["t0"]
    N=max(5,round(t_over-t0)); k=max(0,min(1,(tt-t0)/(t_over-t0))); return f"0:{math.ceil(N*(1-k)):02d}"
def tstart():
    return f"0:{max(5,round(T_of('l4')['t0']-T_of('l1')['t0'])):02d}"
def belly_at(tt):
    if tt>=T_of("cta")["t0"]: return 0.35+0.4*ease((tt-T_of("cta")["t0"])/1.0)
    if tt>=T_of("toot")["t0"]+0.08: return 0.12
    t_over=T_of("l4")["t0"]; t0=T_of("l1")["t0"]
    return 0.35+0.65*ease((tt-t0)/(t_over-t0))+0.06*math.sin(tt*9)

# ---------------------------------------------------------------------------------
# Agenda de cada personagem: (início do beat, expressão, braços (esq,dir)) — os braços
# fazem a transição em 0,2 s; durante a fala alternam com um gesto (talk).
def S(i,dt=0.0): return T_of(i)["t0"]+dt
def agenda():
    A={}
    A["olive"]=[(0,"suspicious",("write","point")),(S("l2"),"side",("write","down")),(S("rum"),"side",("write","down")),
        (S("sq"),"pop",("write","down")),(S("sq",0.3),"angry",("write","point")),(S("l3"),"suspicious",("cross","cross")),
        (S("cnt"),"neutral",("write","down")),(S("l4"),"happy",("down","talk")),(S("l5"),"surprised",("down","down")),
        (S("toot"),"pop",("down","down")),(S("toot",0.3),"sick",("nose","down")),(S("l6"),"angry",("nose","facepalm")),
        (S("l7"),"pop",("down","down")),(S("l7",0.5),"deadpan",("cross","cross")),(S("l8"),"deadpan",("cross","cross")),(S("cta"),"suspicious",("write","down"))]
    A["gus"]=[(0,"strain",("clench","clench")),(S("rum"),"scared",("clench","clench")),(S("sq"),"pop",("clench","clench")),
        (S("sq",0.35),"embarrassed",("shrug","shrug")),(S("l3",0.35),"happy",("down","down")),(S("cnt"),"strain",("clench","clench")),
        (S("cnt",1.0),"sick",("clench","clench")),(S("l4"),"surprised",("down","down")),(S("l5"),"laugh",("fist_up","fist_up")),
        (S("toot"),"pop",("down","down")),(S("toot",0.35),"embarrassed",("down","down")),(S("l6"),"embarrassed",("shrug","shrug")),
        (S("l7"),"surprised",("down","down")),(S("l7",0.6),"happy",("point","down")),(S("l8"),"proud",("down","down")),(S("cta"),"strain",("clench","clench"))]
    A["stickbot"]=[(0,"neutral",("down","hip")),(S("l2"),"happy",("talk","hip")),(S("rum"),"suspicious",("down","hip")),
        (S("sq"),"surprised",("down","down")),(S("sq",0.3),"suspicious",("down","point")),(S("l3"),"neutral",("talk","hip")),
        (S("cnt"),"neutral",("down","hip")),(S("l4"),"happy",("wave","hip")),(S("l5"),"neutral",("down","hip")),
        (S("toot"),"surprised",("down","down")),(S("l6"),"angry",("point","fist_up")),(S("l7"),"suspicious",("point","hip")),(S("l8"),"neutral",("down","hip")),(S("cta"),"neutral",("down","hip"))]
    for c in A: A[c].insert(0,(-99,A[c][0][1],A[c][0][2]))
    return A
AG=None
def state(c,tt):
    i=max(j for j,(t0,_,_) in enumerate(AG[c]) if tt>=t0)
    t0,ex,arms=AG[c][i]; prev=AG[c][i-1][2] if i>0 else arms
    k=ease((tt-t0)/0.2)
    return ex,(arms_mix(prev[0],arms[0],k),arms_mix(prev[1],arms[1],k))

# ---------------------------------------------------------------------------------
# CENÁRIO — sala de aula pensada para 1080x1920: tudo cabe no ecrã, com margens.
def classroom_bg(tt,uid):
    o=[]
    # parede, rodapé de madeira e lambrim
    o.append(f'<defs><linearGradient id="wl{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6E9C9"/><stop offset="1" stop-color="#EBD9AE"/></linearGradient>'
             f'<linearGradient id="fl{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8915C"/><stop offset="1" stop-color="#A9713F"/></linearGradient>'
             f'<radialGradient id="vg{uid}" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></radialGradient></defs>')
    o.append(f'<rect width="{W}" height="1160" fill="url(#wl{uid})"/>')
    o.append(''.join(f'<rect x="{x}" y="0" width="45" height="1000" fill="#00000008"/>' for x in range(0,W,90)))
    o.append(f'<rect width="{W}" height="64" fill="#D8C29A"/><path d="M0,64 H{W}" stroke="{K}" stroke-width="7"/>')
    # candeeiros suspensos
    for lx in (300,780):
        o.append(f'<path d="M{lx},64 V92" stroke="{K}" stroke-width="5"/><path d="M{lx-46},120 Q{lx},74 {lx+46},120Z" fill="#F4D35E" stroke="{K}" stroke-width="6"/>'
                 f'<ellipse cx="{lx}" cy="124" rx="18" ry="8" fill="#FFF6C8"/>')
    # lambrim
    o.append(f'<rect y="1000" width="{W}" height="160" fill="#8FC1AE"/><path d="M0,1000 H{W}" stroke="{K}" stroke-width="9"/>'
             + ''.join(f'<rect x="{x}" y="1022" width="150" height="112" rx="8" fill="none" stroke="#6FA08C" stroke-width="6"/>' for x in range(28,W-100,176)))
    # janela (com céu, nuvens e cortinas) — esquerda, inteira
    wx,wy,ww,wh=70,372,190,330
    o.append(f'<defs><linearGradient id="sk{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7CC8FF"/><stop offset="1" stop-color="#D6F0FF"/></linearGradient></defs>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="10" fill="url(#sk{uid})" stroke="{K}" stroke-width="9"/>')
    cx_=wx+40+((tt*12)%150)
    o.append(f'<g clip-path="url(#wc{uid})"><defs><clipPath id="wc{uid}"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath></defs>'
             f'<ellipse cx="{cx_}" cy="{wy+70}" rx="44" ry="16" fill="#fff"/><ellipse cx="{cx_+26}" cy="{wy+58}" rx="26" ry="16" fill="#fff"/>'
             f'<path d="M{wx},{wy+wh-40} q60,-50 120,-10 q40,-30 70,0 V{wy+wh} H{wx}z" fill="#7BC26A" stroke="{K}" stroke-width="5"/></g>')
    o.append(f'<path d="M{wx+ww/2},{wy} v{wh} M{wx},{wy+wh/2} h{ww}" stroke="{K}" stroke-width="7"/>'
             f'<rect x="{wx-22}" y="{wy+wh-6}" width="{ww+44}" height="20" rx="6" fill="#F4F1E8" stroke="{K}" stroke-width="6"/>'
             f'<path d="M{wx-16},{wy-16} q22,{wh*0.5} 6,{wh+8} h30 q-18,{-wh*0.5} -6,{-wh-8}z M{wx+ww+16},{wy-16} q-22,{wh*0.5} -6,{wh+8} h-30 q18,{-wh*0.5} 6,{-wh-8}z" fill="#E86A5A" stroke="{K}" stroke-width="6"/>'
             f'<rect x="{wx-34}" y="{wy-30}" width="{ww+68}" height="14" rx="7" fill="#7A4E2F" stroke="{K}" stroke-width="5"/>')
    # vaso na janela
    o.append(f'<path d="M{wx+138},{wy+wh-6} l8,-44 h34 l8,44z" fill="#D9774A" stroke="{K}" stroke-width="5"/>'
             f'<path d="M{wx+163},{wy+wh-50} q-24,-40 -4,-70 M{wx+163},{wy+wh-50} q22,-36 8,-64" stroke="#3E8E41" stroke-width="9" fill="none" stroke-linecap="round"/>')
    # quadro de giz — inteiro, com escrita do exame
    bx0,by0,bw,bh=310,360,700,400
    o.append(f'<rect x="{bx0-18}" y="{by0-18}" width="{bw+36}" height="{bh+36}" rx="14" fill="#8A5A3C" stroke="{K}" stroke-width="9"/>'
             f'<rect x="{bx0}" y="{by0}" width="{bw}" height="{bh}" rx="6" fill="#2F5D4A"/>'
             f'<rect x="{bx0}" y="{by0}" width="{bw}" height="{bh}" rx="6" fill="#FFFFFF" opacity=".04"/>')
    ch="#F4F1E8"
    o.append(f'<text x="{bx0+bw/2}" y="{by0+82}" text-anchor="middle" font-family="Archivo Black" font-size="62" fill="{ch}" letter-spacing="4">FINAL EXAM</text>'
             f'<path d="M{bx0+150},{by0+102} H{bx0+bw-150}" stroke="{ch}" stroke-width="6" opacity=".8" stroke-linecap="round"/>'
             f'<text x="{bx0+60}" y="{by0+190}" font-family="Poppins" font-weight="700" font-size="46" fill="{ch}">1) 2 + 2 = ?</text>'
             f'<text x="{bx0+60}" y="{by0+258}" font-family="Poppins" font-weight="700" font-size="46" fill="{ch}">2) Spell "silence"</text>'
             f'<text x="{bx0+50}" y="{by0+335}" font-family="Archivo Black" font-size="40" fill="#FFD36B">NO TALKING!</text>'
             f'<text x="{bx0+bw-50}" y="{by0+335}" text-anchor="end" font-family="Archivo Black" font-size="40" fill="#FF8A80">NO SOUNDS!!</text>'
             f'<path d="M{bx0+590},{by0+170} q30,-40 60,0 q-30,40 -60,0z" fill="none" stroke="{ch}" stroke-width="5" opacity=".7"/>')
    o.append(f'<rect x="{bx0-10}" y="{by0+bh+14}" width="{bw+20}" height="18" rx="6" fill="#7A4E2F" stroke="{K}" stroke-width="5"/>'
             f'<rect x="{bx0+90}" y="{by0+bh+4}" width="54" height="14" rx="4" fill="#F4F1E8" stroke="{K}" stroke-width="3"/>'
             f'<rect x="{bx0+520}" y="{by0+bh}" width="90" height="22" rx="5" fill="#3A3A3A" stroke="{K}" stroke-width="4"/>')
    # luz do sol pela janela, a atravessar o chão
    o.append(f'<path d="M{wx+ww},{wy+40} L{wx+ww+520},{FLOOR+260} L{wx+ww+120},{FLOOR+340} L{wx},{wy+wh}z" fill="#FFF3C4" opacity=".16"/>')
    return "".join(o)

def floor_bg(uid):
    o=[f'<rect y="1160" width="{W}" height="{H-1160}" fill="url(#fl{uid})"/><path d="M0,1160 H{W}" stroke="{K}" stroke-width="10"/>']
    o.append(''.join(f'<path d="M{x},1160 L{540+(x-540)*2.2:.0f},{H}" stroke="#00000020" stroke-width="5"/>' for x in range(-180,1300,120)))
    o.append(''.join(f'<path d="M0,{y} H{W}" stroke="#00000012" stroke-width="4"/>' for y in (1260,1390,1560,1760)))
    return "".join(o)

def floor_props():
    # mochilas, caixote do lixo, livros no chão — tudo dentro do ecrã
    o=[]
    def backpack(x,y,col,rot):
        return (f'<g transform="translate({x},{y}) rotate({rot})"><ellipse cx="0" cy="58" rx="62" ry="12" fill="#00000030"/>'
                f'<path d="M-50,50 V-30 Q-50,-70 0,-70 Q50,-70 50,-30 V50z" fill="{col}" stroke="{K}" stroke-width="7"/>'
                f'<rect x="-34" y="0" width="68" height="40" rx="10" fill="#00000022" stroke="{K}" stroke-width="5"/><path d="M-20,-70 q20,-24 40,0" stroke="{K}" stroke-width="7" fill="none"/></g>')
    o.append(backpack(70,1640,"#4A7BD0",-6))
    o.append(backpack(388,1660,"#E36A3A",5))
    o.append(f'<ellipse cx="1010" cy="1655" rx="48" ry="10" fill="#00000030"/><path d="M968,1560 h84 l-10,94 h-64z" fill="#9AA6B5" stroke="{K}" stroke-width="7"/>'
             f'<path d="M985,1580 v60 M1010,1580 v62 M1035,1580 v60" stroke="#7A8696" stroke-width="5"/><circle cx="992" cy="1552" r="14" fill="#FFFFFF" stroke="{K}" stroke-width="4"/>')
    o.append(f'<g transform="translate(700,1700) rotate(-8)"><rect x="-60" y="-14" width="120" height="28" rx="4" fill="#D64545" stroke="{K}" stroke-width="5"/><rect x="-54" y="-40" width="110" height="26" rx="4" fill="#3E8E41" stroke="{K}" stroke-width="5"/></g>')
    return "".join(o)

# carteira de braço (cadeira + tampo lateral) — corpo inteiro visível
def chair_back(x,top):
    s=SC; hip=top+s*447; seat=hip+6
    return (f'<ellipse cx="{x}" cy="{FLOOR+10}" rx="{120*s:.0f}" ry="16" fill="#00000030"/>'
            f'<rect x="{x-92*s}" y="{top+s*292}" width="{184*s}" height="{s*120}" rx="{14*s}" fill="#3F6FB5" stroke="{K}" stroke-width="7"/>'
            f'<path d="M{x-80*s},{seat} L{x-88*s},{FLOOR} M{x+80*s},{seat} L{x+88*s},{FLOOR}" stroke="#55524B" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x-80*s},{seat} L{x-88*s},{FLOOR} M{x+80*s},{seat} L{x+88*s},{FLOOR}" stroke="#8C8A82" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="{x-110*s}" y="{seat-8}" width="{220*s}" height="{26*s}" rx="{10*s}" fill="#4A80CC" stroke="{K}" stroke-width="7"/>')
def chair_tablet(x,top,side=-1,paper=True,fly=0.0):
    s=SC; y=top+s*418; x0=x+side*80*s; x1=x+side*228*s
    a,b=min(x0,x1),max(x0,x1)
    o=(f'<path d="M{(a+b)/2},{y+20} L{x+side*95*s},{top+s*455}" stroke="#55524B" stroke-width="10"/>'
       f'<rect x="{a}" y="{y}" width="{b-a}" height="{24*s}" rx="{10*s}" fill="#C9763A" stroke="{K}" stroke-width="7"/>')
    if paper and fly<=0:
        o+=(f'<rect x="{a+14}" y="{y-12}" width="{b-a-34}" height="16" rx="3" fill="#FFFFFF" stroke="{K}" stroke-width="4" transform="rotate({-3*side} {(a+b)/2} {y})"/>'
            f'<path d="M{(a+b)/2+side*36},{y-18} l{side*-34},6" stroke="#F4C430" stroke-width="7" stroke-linecap="round"/>')
    return o

def teacher_spot(x):
    # tapete do professor + sombra do StickBot (de pé), sem móveis a tapar o corpo
    return f'<ellipse cx="{x}" cy="{FLOOR+12}" rx="140" ry="18" fill="#00000030"/>'

# ---------------------------------------------------------------------------------
def actor3(c,expr,arms,legs,tt,m=0.0,uid="a",cx=0,top=0,blink_off=0.0,belly=0.0,shake=0.0,sq=(1.0,1.0),bob=True):
    C=CHARS[c]; b,hands,jy=rig.body(c,0,322,arms,legs)
    if C.get("robot"): m=mnum(m)
    hx,hy=0,C["hyo"]
    bl=((tt+blink_off)%3.6)<0.09 and expr not in("strain","pop")
    behind=C["acc"](hx,hy,expr,False) if C["acc"] else ""
    f=rig.face(c,expr,hx,hy,m,uid,back=False,blink=bl)
    pr=rig.props(c,hands,arms,322,0)
    bel=''
    if belly>0:
        r=55+90*belly; wob=4*belly*math.sin(tt*40)
        bel=(f'<ellipse cx="{wob}" cy="400" rx="{r*1.05:.1f}" ry="{r*0.85:.1f}" fill="{C["shirt"]}" stroke="{K}" stroke-width="11"/>'
             f'<path d="M{-r*0.6:.1f},{400-r*0.35:.1f} q{r*0.3:.1f},{-r*0.25:.1f} {r*0.7:.1f},{-r*0.2:.1f}" stroke="#FFFFFF" stroke-width="9" fill="none" opacity=".5" stroke-linecap="round"/>'
             f'<circle cx="{wob}" cy="{400+r*0.2:.1f}" r="9" fill="#E8D3A8" stroke="{K}" stroke-width="4"/>')
        if any(str(a_).startswith("clench") or "clench" in str(a_) for a_ in arms):
            bel+=rig._hand(-r*0.42,405,C["skin"])+rig._hand(r*0.42,405,C["skin"])
        if belly>0.6:
            bel+=''.join(f'<path d="M{(-1)**j*(r*1.0):.1f},{380+j*18} l{(-1)**j*26},{-8+j*6}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' for j in range(3))
    sx=shake*math.sin(tt*57); yb=(-3*math.sin(tt*2.4+blink_off)-3*mnum(m)) if bob else 0
    sqx,sqy=sq; foot=544
    inner=f'<g transform="translate(0,{jy})">{behind}{b}{bel}{pr}{f}</g>'
    return f'<g transform="translate({cx+sx:.1f},{top+yb:.1f}) scale({SC}) translate(0,{foot}) scale({sqx:.3f},{sqy:.3f}) translate(0,{-foot})">{inner}</g>'

def fx_marks(x,y,k,col="#E2232E"):
    if k<=0: return ''
    return ''.join(f'<path d="M{x+math.cos(a)*(90+40*k):.0f},{y+math.sin(a)*(90+40*k):.0f} l{math.cos(a)*36:.0f},{math.sin(a)*36:.0f}" stroke="{col}" stroke-width="10" stroke-linecap="round" opacity="{1-k*0.6:.2f}"/>' for a in (-2.6,-2.0,-1.1,-0.5))
def sweat_fly(x,y,tt,n=3):
    return ''.join(f'<path d="M{x+(-1)**j*(110+((tt*240+j*40)%80)):.0f},{y-30+((tt*300+j*50)%90):.0f} q8,-18 0,-30 q-8,12 0,30z" fill="#9FD8FF" stroke="{K}" stroke-width="4"/>' for j in range(n))
def speed_lines(x,y0,y1,k):
    return ''.join(f'<path d="M{x+dx},{y1} V{y1-(y1-y0)*k:.0f}" stroke="#FFFFFF" stroke-width="8" opacity=".7" stroke-linecap="round"/>' for dx in (-120,-60,60,120))

def timer_wall(txt,red=True,pulse=0.0,extra=''):
    col="#FF3B30" if red else "#4CD964"; s=1+0.06*pulse
    return (f'<g transform="translate(540,880) scale({s:.3f})"><path d="M-30,-70 L0,-96 L30,-70" stroke="{K}" stroke-width="5" fill="none"/>'
            f'<rect x="-150" y="-70" width="300" height="140" rx="24" fill="#151515" stroke="{K}" stroke-width="9"/>'
            f'<rect x="-136" y="-56" width="272" height="112" rx="16" fill="{col}" opacity=".08"/>'
            f'<text x="0" y="36" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="bold" font-size="96" fill="{col}">{txt}</text>{extra}</g>')

def gas3(x,y,k,tt,s=1.0):
    if k<=0: return ''
    o=[]
    for j,(dx,dy,r) in enumerate(((-80,10,62),(0,-26,80),(86,6,64),(36,52,54),(-36,48,50))):
        rr=r*s*(0.4+0.6*eout(k))*(1+0.06*math.sin(tt*6+j))
        o.append(f'<circle cx="{x+dx*s*(0.5+0.5*min(1,k)):.1f}" cy="{y+dy*s:.1f}" r="{rr:.1f}" fill="#C6E27E" stroke="#6E8C2E" stroke-width="6" opacity="{min(0.92,k*1.5):.2f}"/>')
    o.append(''.join(f'<path d="M{x-50*s+j*50*s:.1f},{y-100*s} q12,-20 0,-40 q-12,-20 0,-40" stroke="#6E8C2E" stroke-width="6" fill="none" opacity="{min(0.8,k):.2f}" stroke-linecap="round"/>' for j in range(3)))
    return "".join(o)
def paper3(x,y,rot,s=1.0,grade=None):
    o=(f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s})"><rect x="-60" y="-78" width="120" height="156" rx="6" fill="#FFFFFF" stroke="{K}" stroke-width="6"/>'
       + ''.join(f'<path d="M-42,{-52+i*24} h{84-(i%2)*26}" stroke="#9AA6B5" stroke-width="5"/>' for i in range(5)))
    if grade: o+=f'<text x="0" y="56" text-anchor="middle" font-family="Archivo Black" font-size="64" fill="#E2232E">{grade}</text>'
    return o+'</g>'
def burst3(x,y,txt,s=1.0,col="#E2232E",rot=-8,fs=62):
    pts=" ".join(f"{(200 if j%2==0 else 140)*math.cos(j*math.pi/9):.0f},{(118 if j%2==0 else 84)*math.sin(j*math.pi/9):.0f}" for j in range(18))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.3f})"><polygon points="{pts}" fill="#FFE04A" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
            f'<text x="0" y="22" text-anchor="middle" font-family="Archivo Black" font-size="{fs}" fill="{col}" stroke="{K}" stroke-width="2">{txt}</text></g>')

def camera(content,fx,fy,z=1.0,shake=0.0,tt=0.0):
    """Zoom pequeno (máx. 5%), sempre dentro do quadro: nunca mostra fora do cenário."""
    z=max(1.0,min(1.05,z)); vw,vh=W/z,H/z
    x0=min(max(fx-vw/2,0),W-vw); y0=min(max(fy-vh/2,0),H-vh)
    m=(W-vw)/2; sx=max(-m,min(m,shake*math.sin(tt*61))) if z>1.001 else 0; sy=max(-m,min(m,shake*math.cos(tt*47))) if z>1.001 else 0
    x0=min(max(x0+sx,0),W-vw); y0=min(max(y0+sy,0),H-vh)
    return f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="{x0:.1f} {y0:.1f} {vw:.1f} {vh:.1f}">{content}</svg>'

TOP_SIT=FLOOR-SC*544+8          # sentado: pés no chão
TOP_STAND=FLOOR-SC*544

def scene(tt):
    """Constrói o mundo completo para o instante tt (cenário + 3 personagens + efeitos)."""
    T=seg_at(tt); sid=T["id"]; lt=tt-T["t0"]; dur=T["t1"]-T["t0"]; k=lt/max(dur,1e-6)
    uid="u"
    W_=[classroom_bg(tt,uid),floor_bg(uid),floor_props()]
    # relógio do exame (na parede, por cima do Gus)
    if sid in("l4","l5","toot","l6","l7","l8"): W_.append(timer_wall("0:00",False))
    elif sid=="cta": W_.append(timer_wall(tstart(),True,0.5+0.5*math.sin(tt*8),'<text x="0" y="-80" text-anchor="middle" font-family="Archivo Black" font-size="34" fill="#E2232E">RETAKE</text>'))
    elif sid!="flash":
        rt=tleft(tt); W_.append(timer_wall(rt,True,(0.5+0.5*math.sin(tt*10)) if int(rt[2:])<=10 else 0))
    else: W_.append(timer_wall(tstart(),True,0.5+0.5*math.sin(tt*14)))
    # ---- Olive (sentada, carteira à esquerda)
    exO,armsO=state("olive",tt); mO=mouth_at(T,"olive",tt) if sid in("l1","l8") else 0.0
    if mO and sid=="l1": armsO=(armsO[0],arms_mix("point","talk",0.5+0.5*math.sin(tt*7)))
    leanO=6*ease((tt-S("l2"))/0.3)*(1-ease((tt-S("sq"))/0.2)) if sid in("l2","rum") else 0
    if sid in("l7","l8"): leanO=-4
    W_.append(chair_back(OX,TOP_SIT)+f'<g transform="rotate({leanO:.2f} {OX} {FLOOR})">'+actor3("olive",exO,armsO,"sit",tt,mO,"ol",OX,TOP_SIT,0.7,shake=6 if exO=="pop" else 0)+'</g>'
              +chair_tablet(OX,TOP_SIT,-1,fly=1 if sid in("l6","l7","l8") else 0))
    # ---- StickBot (de pé, à direita)
    exB,armsB=state("stickbot",tt); mB=mouth_at(T,"stickbot",tt) if sid in("l2","l3","l4","l6","l7") else 0.0
    if mB and armsB[0] in("talk","down"): armsB=(arms_mix("talk","down",0.5+0.5*math.sin(tt*6)),armsB[1])
    W_.append(teacher_spot(BX)+actor3("stickbot",exB,armsB,"stand",tt,mB,"sb",BX,TOP_STAND,1.3,shake=5 if sid=="l6" else 0))
    # ---- Gus (sentado ao centro; salta no "I DID IT!" e aterra na cadeira)
    exG,armsG=state("gus",tt); mG=mouth_at(T,"gus",tt) if sid=="l5" else 0.0
    shG={"rum":7,"cnt":3+5*k,"flash":8,"warn":3,"l1":3,"l2":4,"cta":4}.get(sid,0)
    if sid=="l1": shG=2+2*k
    legs="sit"; y=TOP_SIT; sq=(1.0,1.0)
    if sid=="l5":
        p=min(1,k*1.15); legs="stand" if 0.08<p<0.92 else "sit"
        y=TOP_SIT-230*math.sin(math.pi*p)-(TOP_SIT-TOP_STAND)*(1 if legs=="stand" else 0)
        sq=(0.9,1.12) if 0.05<p<0.3 else ((1.12,0.86) if p<0.05 else (1,1))
    if sid in("l1","l2","rum","cta"): q=0.04*math.sin(tt*11); sq=(1+q,1-q)
    if sid=="toot":
        sq=(1.18,0.8) if lt<0.12 else ((1.08,0.9) if lt<0.24 else (1,1))
    gus=actor3("gus",exG,armsG,legs,tt,mG,"gs",GX,y,0,belly_at(tt),shG,sq)
    W_.append(chair_back(GX,TOP_SIT)+gus+chair_tablet(GX,TOP_SIT,-1,fly=1 if sid in("l6","l7","l8") else 0))
    # ---- efeitos por beat
    if sid in("rum","cnt","l1","l2","cta"): W_.append(sweat_fly(GX,TOP_SIT+SC*140,tt,3 if sid!="cnt" else 4))
    if sid=="sq" and lt<0.35:
        for x_ in (OX,GX,BX): W_.append(fx_marks(x_,TOP_SIT+SC*150,lt/0.35))
    if sid=="sq" and lt>0.3:
        W_.append(''.join(f'<path d="M{x_},{TOP_SIT+SC*110} L{lerp(x_,GX,0.32):.0f},{TOP_SIT+SC*130}" stroke="#E2232E" stroke-width="9" stroke-dasharray="14 12" opacity=".75"/>' for x_ in (OX+60,BX-60)))
    if sid in("l2","rum"):
        ang=math.sin(tt*3.2)*0.35; ex_,ey_=BX-20,TOP_STAND+SC*150; L=760
        tx1,ty1=ex_-L*math.cos(ang-0.12),ey_+L*math.sin(0.25+ang); tx2,ty2=ex_-L*math.cos(ang+0.12),ey_+L*math.sin(0.45+ang)
        W_.append(f'<path d="M{ex_},{ey_} L{tx1:.0f},{ty1:.0f} L{tx2:.0f},{ty2:.0f}Z" fill="#5AD8FF" opacity="{0.16+0.08*math.sin(tt*20):.2f}"/>'
                  f'<circle cx="{BX}" cy="{TOP_STAND+SC*20}" r="16" fill="{"#FF3B30" if int(tt*6)%2 else "#FFE04A"}" stroke="{K}" stroke-width="4"/>')
    if sid=="l7":
        kk=eout(lt/0.35); ex_,ey_=BX-30,TOP_STAND+SC*150; ox,oy=OX+10,TOP_SIT+SC*130
        W_.append(f'<path d="M{ex_},{ey_} L{lerp(ex_,ox,kk):.0f},{lerp(ey_,oy,kk):.0f}" stroke="#FF3B30" stroke-width="10" stroke-linecap="round" opacity=".85"/>'
                  f'<circle cx="{lerp(ex_,ox,kk):.0f}" cy="{lerp(ey_,oy,kk):.0f}" r="{14+6*math.sin(tt*20):.0f}" fill="#FF3B30" opacity=".8"/>')
        if lt>0.35: W_.append(f'<circle cx="{OX}" cy="{TOP_SIT+SC*200}" r="{185+8*math.sin(tt*9):.0f}" fill="none" stroke="#FF3B30" stroke-width="10" stroke-dasharray="26 16" opacity=".9"/>')
    if sid=="l5": W_.append(speed_lines(GX,TOP_SIT+SC*560,TOP_SIT+SC*900,min(1,k*2)))
    if sid=="toot": W_.append(gas3(GX,FLOOR-150,lt/0.5,tt,1.1))
    if sid=="l6":
        W_.append(gas3(GX-60-60*k,FLOOR-180-40*k,1.0,tt,1.1))
        rr=random.Random(7)
        W_.append(''.join(paper3(rr.uniform(60,1020)+50*math.sin(tt*3+j),FLOOR-60-1100*((k*1.15+j*0.14)%1.15),rr.uniform(-40,40)+tt*110*(1 if j%2 else -1),0.8,"F" if j%3==0 else None) for j in range(10)))
    if sid in("l7","l8"): W_.append(gas3(OX+165-40*min(1,(tt-S("l7"))/1.5),TOP_SIT+SC*400,0.8,tt,0.5))
    # luz: alarme vermelho / tom verde da bufa / vinheta
    red={"flash":1.0,"l6":0.7}.get(sid,0.0)
    if red: p=0.5+0.5*math.sin(tt*14); W_.append(f'<rect width="{W}" height="{H}" fill="#FF3B30" opacity="{red*(0.08+0.14*p):.2f}"/>')
    if sid in("toot","l6","l7","l8"): W_.append(f'<rect width="{W}" height="{H}" fill="#B6E06A" opacity="{0.08 if sid!="toot" else 0.12*min(1,lt/0.3):.2f}"/>')
    W_.append(f'<rect width="{W}" height="{H}" fill="url(#vg{uid})"/>')
    return "".join(W_),T,sid,lt,dur,k

def frame(f):
    tt=f/FPS; world,T,sid,lt,dur,k=scene(tt)
    P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW]
    # câmara: zooms pequenos e suaves (1,00–1,05), foco no que importa
    cams={"flash":(GX,1250,1.02+0.03*k,6),"l1":(GX-40,1150,1.0+0.03*ease(k),0),"l2":(BX-120,1150,1.03,0),"rum":(GX,1300,1.02+0.03*ease(k),5),
          "sq":(540,1100,1.0,0),"l3":(BX-150,1150,1.03,0),"cnt":(GX,1000,1.02+0.03*ease(k),3),"l4":(700,1100,1.02,0),
          "l5":(GX,1000,1.0,0),"toot":(GX,1250,1.03,9*(1-min(1,lt/0.4))),"l6":(540,1100,1.02,4),"l7":(OX+260,1150,1.04,0),"l8":(OX+120,1250,1.05,0),"cta":(GX,1250,1.02+0.03*ease(k),3),"l2":(BX-160,1150,1.04,0)}
    fx_,fy_,z,sh=cams.get(sid,(540,960,1.0,0))
    P.append(camera(world,fx_,fy_,z,sh,tt))
    cap=T.get("en"); tag={"l1":"olive","l2":"stickbot","l3":"stickbot","l4":"stickbot","l5":"gus","l6":"stickbot","l7":"stickbot","l8":"olive"}.get(sid)
    # sobreposições (fora do mundo)
    if sid=="flash":
        P.append(f'<g transform="translate(540,1700)"><text x="0" y="-40" text-anchor="middle" font-family="Archivo Black" font-size="56" fill="#FFFFFF" stroke="{K}" stroke-width="3">BELLY PRESSURE {int(60+39*eout(k/0.8))}%</text>'
                 f'<rect x="-380" y="-10" width="760" height="64" rx="32" fill="#222" stroke="{K}" stroke-width="8"/><rect x="-374" y="-4" width="{748*(0.6+0.4*eout(k/0.8)):.0f}" height="52" rx="26" fill="#E2232E"/></g>')
        P.append(f'<text x="540" y="250" text-anchor="middle" font-family="Archivo Black" font-size="100" fill="#FFE04A" stroke="{K}" stroke-width="5" opacity="{0.55+0.45*((tt*6)%1<0.5)}">⚠ WARNING ⚠</text>')
        if lt>dur-0.2: P.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF" opacity="{(lt-(dur-0.2))/0.2*0.9:.2f}"/>')
    if sid=="l1" and k<0.7:
        a=1-ease((k-0.55)/0.15)
        P.append(f'<g opacity="{a:.2f}" transform="translate(540,1004) rotate(-2)"><rect x="-470" y="-50" width="940" height="100" rx="26" fill="#FFE04A" stroke="{K}" stroke-width="9"/>'
                 f'<text x="0" y="17" text-anchor="middle" font-family="Archivo Black" font-size="46" fill="#E2232E">ONE SOUND = EVERYONE FAILS</text></g>')
    if sid=="rum": P.append(burst3(545,1430,"GRRRUMBLE",eout(lt/0.2)*(1-0.1*k),"#5A3A8A",-5,56)); cap=None
    if sid=="sq":
        if lt<0.5: P.append(burst3(560,1440,"SQUEAK!",eout(lt/0.12)*0.9,"#E2232E",6))
        cap=None
    if sid=="cnt": cap=None
    if sid=="toot": P.append(burst3(700,1330,"PFFRRRT!",1.0*eout(lt/0.15),"#3E7A1E",-6,62)); cap=None
    if sid=="cta":
        kk=eout(lt/0.2)
        P.append(burst3(545,1380,"GRRRUMBLE",eout(lt/0.2),"#5A3A8A",-5,56))
        P.append(f'<g transform="translate(540,{205-260*(1-kk):.0f})"><rect x="-470" y="-95" width="940" height="190" rx="40" fill="#FFE04A" stroke="{K}" stroke-width="10"/>'
                 f'<text x="0" y="-12" text-anchor="middle" font-family="Archivo Black" font-size="62" fill="{K}">WHO REALLY DID IT?</text>'
                 f'<text x="0" y="62" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="50" fill="#E2232E">COMMENT: GUS or OLIVE</text></g>')
        cap=None
    if sid=="l1" and k<0.6: tag=None
    if tag and cap: P.append(f'<g transform="translate(70,0) scale(0.72) translate(-70,0)">'+name_tag(tag,lt,70,int((110+60+(56*1.25 if len(cap)<=24 else 56*1.25*2)+18)/0.72))+'</g>')
    if cap: P.append(caption(cap,1.0 if T['id']=='l1' else lt))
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
if MODO=='tudo': render(0,NFR)
nome=f'Palitoons_S05_v4_The_Quietest_Exam_Ever_gancho_{HOOK}'
final=os.path.join(OUT,nome+'.mp4')
V5="highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,acompressor=threshold=-26dB:ratio=4:attack=4:release=80:makeup=3,volume=13dB,alimiter=limit=0.8:attack=0.5:release=40:level=false,asoftclip=type=tanh:threshold=0.8"
G=float(os.environ.get("MASTER_GAIN","0"))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',os.path.join(OUT,'mix.wav'),'-af',(f"volume={G}dB," if G else "")+V5,'-ar','48000',os.path.join(OUT,'master.wav')],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',os.path.join(FR,'f%04d.png'),'-i',os.path.join(OUT,'master.wav'),
 '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',final],check=True)
def ts(x): h=int(x//3600); m_=int(x%3600//60); s_=x%60; return f"{h:02d}:{m_:02d}:{int(s_):02d},{int((s_%1)*1000):03d}"
with open(os.path.join(OUT,f'Palitoons_S05_v4_gancho_{HOOK}_legendas_PT.srt'),'w') as S, open(os.path.join(OUT,f'Palitoons_S05_v4_gancho_{HOOK}_legendas_EN.srt'),'w') as SE:
    n=1
    for T in timeline:
        if not T.get("en"): continue
        S.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['pt']}\n\n"); SE.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['en']}\n\n"); n+=1
print("DUR",round(DUR,2),"frames",NFR,final)
