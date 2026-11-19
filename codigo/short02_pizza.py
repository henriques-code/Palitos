# Short 02 — "3 AM Comment War" (Matchy, Olive, StickBot, Grandpa Stick). 1080x1920, 30 fps.
# Uso (na pasta com kokoro-v1.0.onnx e voices-v1.0.bin):  python3 short02_pizza.py <pasta_saida> [so_audio|frames ini fim|final]
import os, sys, subprocess, math, random, json
import numpy as np, soundfile as sf
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from premium import defs, K
import rig
from rig import character, RINGGLOW, _hand, CHARS
import rig2  # regista as expressões "sleep" e "determined"

rig.POSE_DEF["type"]=("front","front","stand",None)   # a escrever no telemóvel com as duas mãos

OUT=sys.argv[1] if len(sys.argv)>1 else 'short02'; os.makedirs(OUT,exist_ok=True)
MODO=sys.argv[2] if len(sys.argv)>2 else 'tudo'
FR=os.path.join(OUT,'frames'); os.makedirs(FR,exist_ok=True)
FPS=30; W,H=1080,1920; SR=44100; GAP=0.22

# ---------------------------------------------------------------------------------
# Guião: (id, cena, quem fala, texto falado, legenda EN, legenda PT, duração se não houver fala)
SEGS=[
 ("clock","clock",None,None,None,None,0.9),
 ("l1","matchy","01_Fosforo","Pineapple does NOT belong on pizza!","Pineapple does NOT belong on pizza!","O ananás NÃO pertence à pizza!",None),
 ("l2","olive","02_Azeitona","Who are you fighting?","Who are you fighting?","Com quem estás a discutir?",None),
 ("l3","matchy","01_Fosforo","Some idiot called... StickBot forty-two.","Some idiot called... StickBot42.","Um idiota chamado... StickBot42.",None),
 ("pan","pan",None,None,None,None,0.45),
 ("l4","stickbot","05_Palito_IA","Some idiot called... Matchy Fire.","Some idiot called... Matchy_Fire.","Um idiota chamado... Matchy_Fire.",None),
 ("war","split2",None,None,None,None,1.6),
 ("join","phone_join",None,None,"Grandpa_1952 joined the chat.","Grandpa_1952 entrou no chat.",1.7),
 ("slow","split3",None,None,None,None,2.0),
 ("dawn","dawn",None,None,None,None,2.0),
 ("l8","phone_msg","03_Avo","Pineapple is fine. Go to sleep.","PINEAPPLE IS FINE. GO TO SLEEP.","ANANÁS ESTÁ BEM. VÃO DORMIR.",None),
 ("l9","okay","both","Okay.","...Okay.","...Ok.",None),
 ("snore","okay_sleep",None,None,None,None,0.9),
 ("trophy","phone_trophy",None,None,None,None,1.5),
 ("l10","final","03_Avo","Forty-eight.","Forty-eight.","Quarenta e oito.",None),
 ("hold","final_hold",None,None,None,None,0.6),
 ("cta","cta",None,None,None,None,1.5),
]
import gerar_vozes as GV
RHUBARB=os.environ.get("RHUBARB","/home/claude/rhubarb_dl/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb")
def lipsync(mp3,texto,off=0.0):
    """Rhubarb Lip Sync (MIT): cues A-H/X com o texto do guião; junta cues com menos de 2 fotogramas."""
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
def envelope(a):
    n=SR//FPS; env=np.array([np.sqrt(np.mean(a[j:j+n]**2)) for j in range(0,len(a),n)]); return np.clip(env/(np.percentile(env,95)+1e-9),0,1)

TL=os.path.join(OUT,'timeline.json')
if MODO in('tudo','so_audio'):
    audio=np.zeros(int(SR*45),np.float32); t=0.0; timeline=[]
    for S in SEGS:
        sid,scene,who,txt,en,pt,dur=S
        if who is None:
            timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+dur,en=en,pt=pt)); t+=dur; continue
        if who=="both":
            a1=load_m=None
            GV.falar("01_Fosforo","Okay.",os.path.join(OUT,'l9a.mp3')); GV.falar("05_Palito_IA","Okay.",os.path.join(OUT,'l9b.mp3'))
            a1=load(os.path.join(OUT,'l9a.mp3')); a2=load(os.path.join(OUT,'l9b.mp3')); off=int(0.06*SR)
            a=np.zeros(max(len(a1),len(a2)+off),np.float32); a[:len(a1)]+=a1*0.75; a[off:off+len(a2)]+=a2*0.75
            env={"matchy":envelope(a1).tolist(),"stickbot":envelope(np.concatenate([np.zeros(off,np.float32),a2])).tolist()}
            vis={"matchy":lipsync(os.path.join(OUT,'l9a.mp3'),"Okay."),"stickbot":lipsync(os.path.join(OUT,'l9b.mp3'),"Okay.",off/SR)}
        else:
            mp3=os.path.join(OUT,f'{sid}.mp3'); GV.falar(who,txt,mp3); a=load(mp3)
            key={"01_Fosforo":"matchy","02_Azeitona":"olive","05_Palito_IA":"stickbot","03_Avo":"grandpa"}[who]
            env={key: envelope(a).tolist()}; vis={key: lipsync(mp3,txt)}
        s=int((t+0.08)*SR); audio[s:s+len(a)]+=a*0.9
        d=len(a)/SR+0.08
        timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+d+GAP,talk0=t+0.08,env=env,vis=vis,en=en,pt=pt)); t+=d+GAP
    DUR=t
    # ---------------- SFX sintetizados (sem direitos de terceiros) ----------------
    random.seed(7); np.random.seed(7)
    def tone(f,d,v=0.25,typ='sine',dec=6):
        x=np.arange(int(SR*d))/SR
        w={'sine':np.sin(2*np.pi*f*x),'sq':np.sign(np.sin(2*np.pi*f*x))*0.5,'saw':2*((f*x)%1)-1}[typ]
        return (w*np.exp(-x*dec)*v).astype(np.float32)
    def add(sig,at,g=1.0):
        s=int(at*SR);
        if s<0 or s>=len(audio): return
        n=min(len(sig),len(audio)-s); audio[s:s+n]+=sig[:n]*g
    def click(v=0.16): n=int(SR*0.02); return (np.random.randn(n)*np.exp(-np.arange(n)/90)*v).astype(np.float32)
    def typing(a,b,rate=11,v=0.14):
        x=a
        while x<b: add(click(v),x); x+=1/rate*(0.6+random.random()*0.8)
    def whoosh(at,d=0.45,v=0.35):
        n=int(SR*d); x=np.random.randn(n).astype(np.float32); env=np.sin(np.linspace(0,np.pi,n))**2
        # filtro passa-banda deslizante (aprox.): média móvel variável
        y=np.convolve(x,np.ones(6)/6,'same')*env*v; add(y.astype(np.float32),at)
    def ding(at): add(np.concatenate([tone(1175,0.12,0.22),tone(1568,0.35,0.22,dec=5)]),at)
    def rooster(at):
        segs=[(0.18,520,760),(0.16,760,700),(0.22,700,980),(0.5,980,620)]; x0=at
        for d,f0,f1 in segs:
            n=int(SR*d); tt=np.arange(n)/SR; f=np.linspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/SR
            w=(np.sign(np.sin(ph))*0.35+np.sin(ph*2)*0.3+np.sin(ph*3)*0.15)*np.minimum(1,tt*30)*np.minimum(1,(d-tt)*12)
            vib=1+0.15*np.sin(2*np.pi*28*tt); add((w*vib*0.22).astype(np.float32),x0); x0+=d+0.02
    def crickets(a,b,v=0.035):
        x=a
        while x<b:
            for k in range(3): add(tone(4200,0.03,v,dec=60),x+k*0.045)
            x+=0.55+random.random()*0.5
    def chime(at): add(np.concatenate([tone(2093,0.08,0.12),tone(2637,0.08,0.12),tone(3136,0.35,0.14,dec=4)]),at)
    def fanfare(at):
        for k,f in enumerate((523,659,784,1047)): add(tone(f,0.22 if k<3 else 0.5,0.16,'sq',dec=4),at+k*0.11)
    def snore(at):
        n=int(SR*0.7); tt=np.arange(n)/SR; w=np.random.randn(n)*0.3+np.sign(np.sin(2*np.pi*70*tt))*0.5
        env=np.sin(np.linspace(0,np.pi,n)); add((np.convolve(w,np.ones(30)/30,'same')*env*0.25).astype(np.float32),at)
    for T in timeline:
        i=T["id"]; a,b=T["t0"],T["t1"]
        if i in("clock",): typing(0.0,b+0.2,12,0.15); crickets(0.1,b)
        if i=="l1": typing(a,b,12,0.16); crickets(a,b)
        if i=="l2": add(tone(140,0.25,0.25,dec=10),a)   # porta
        if i=="l3": typing(a+0.3,b,9,0.13)
        if i=="pan": whoosh(a,0.45)
        if i=="l4": typing(a,b,10,0.13)
        if i=="war": typing(a,b,26,0.17); typing(a+0.02,b,24,0.14)
        if i in("join","slow","dawn"):   # tique-taque do relógio: o tempo a passar (sem silêncios mortos)
            x=a+0.5
            while x<b: add(tone(2400 if int(x*2)%2 else 1900,0.04,0.12,dec=80),x); x+=0.5
        if i=="join": ding(a+0.1)
        if i=="slow":
            for k in range(4): add(click(0.22),a+0.25+k*0.48)
            crickets(a,b)
        if i=="dawn": rooster(b-1.15)
        if i=="l8": typing(a,a+0.4,8,0.1)
        if i=="snore": snore(a+0.1)
        if i=="trophy": fanfare(a+0.1)
        if i=="l10": chime(T["t1"]-0.25)
        if i=="cta": add(tone(660,0.08,0.2,'sq',dec=20),a+0.05); add(tone(990,0.12,0.2,'sq',dec=12),a+0.12); add(click(0.3),a+0.75); add(np.concatenate([tone(1320,0.08,0.18),tone(1760,0.25,0.18,dec=6)]),a+0.8)
    audio=audio[:int(DUR*SR)+1]
    sf.write(os.path.join(OUT,'mix.wav'),np.clip(audio,-1,1),SR)
    json.dump(dict(timeline=timeline,DUR=DUR),open(TL,'w'))
    print("DUR",round(DUR,2))
    if MODO=='so_audio': sys.exit()

D=json.load(open(TL)); timeline=D["timeline"]; DUR=D["DUR"]

# ---------------------------------------------------------------------------------
# Visual
def esc(s): return s.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
def caption(en):
    if not en: return ''
    rows=[[]]
    for w_ in en.split():
        if len(" ".join(rows[-1]+[w_]))>24 and rows[-1]: rows.append([])
        rows[-1].append(w_)
    fs=52 if len(rows)<=2 else 46; lh=fs*1.25; hgt=60+lh*len(rows)
    o=[f'<rect x="70" y="110" width="940" height="{hgt}" rx="30" fill="#fff" stroke="{K}" stroke-width="8"/>']
    for k,r in enumerate(rows): o.append(f'<text x="540" y="{110+30+fs*0.95+k*lh}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{K}">{esc(" ".join(r))}</text>')
    return "".join(o)

ROOM={"matchy":dict(wall="#E9B9A0",blanket="#E3402F",blanket2="#B32A1F",poster="no"),
      "stickbot":dict(wall="#B8CCE0",blanket="#3E4A5C",blanket2="#2A3442",poster="yes"),
      "grandpa":dict(wall="#E3D2B4",blanket="#8A5A3C",blanket2="#6B4229",poster="photo")}
TOP=760; SC=1.35; CX=540

def pizza(x,y,r,pine=True):
    o=[f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F2B95C" stroke="{K}" stroke-width="7"/><circle cx="{x}" cy="{y}" r="{r*0.82}" fill="#E8553A"/>']
    for k in range(6):
        a=k*math.pi/3; o.append(f'<path d="M{x},{y} L{x+r*math.cos(a)},{y+r*math.sin(a)}" stroke="#D99A45" stroke-width="4"/>')
    for k in range(5):
        a=k*1.3+0.4; px,py=x+r*0.5*math.cos(a),y+r*0.5*math.sin(a)
        o.append(f'<rect x="{px-9}" y="{py-9}" width="18" height="18" rx="4" fill="#FFE04A" stroke="{K}" stroke-width="3"/>' if pine else f'<circle cx="{px}" cy="{py}" r="9" fill="#B5302A"/>')
    return "".join(o)

def room(who,sky=0.0,uid="r"):
    R=ROOM[who]; o=[]
    o.append(f'<rect x="-420" width="{W+840}" height="{H}" fill="{R["wall"]}"/>')
    o.append(''.join(f'<rect x="{x}" y="0" width="54" height="{H}" fill="#00000010"/>' for x in range(-432,W+432,108)))
    # janela com céu (noite -> nascer do sol)
    def mix(c1,c2,k):
        a=[int(c1[i:i+2],16) for i in (1,3,5)]; b=[int(c2[i:i+2],16) for i in (1,3,5)]
        return '#'+''.join(f'{int(a[j]+(b[j]-a[j])*k):02X}' for j in range(3))
    top_c=mix("#0B1030","#FF9A5A",sky); bot_c=mix("#1C2458","#FFE3A0",sky)
    o.append(f'<defs><linearGradient id="sky{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top_c}"/><stop offset="1" stop-color="{bot_c}"/></linearGradient></defs>')
    o.append(f'<rect x="80" y="430" width="270" height="330" rx="12" fill="url(#sky{uid})" stroke="{K}" stroke-width="10"/>')
    if sky<0.5: o.append(f'<circle cx="270" cy="510" r="38" fill="#FFF6C8" opacity="{1-sky*2}"/><circle cx="286" cy="500" r="34" fill="{top_c}" opacity="{1-sky*2}"/>')
    else:
        sy=760-(sky-0.5)*2*230; o.append(f'<circle cx="215" cy="{sy}" r="52" fill="#FFD84A" stroke="{K}" stroke-width="6"/>')
    o.append(f'<rect x="80" y="430" width="270" height="330" rx="12" fill="none" stroke="{K}" stroke-width="10"/><path d="M215,430 v330 M80,595 h270" stroke="{K}" stroke-width="8"/>')
    # poster / retrato
    if R["poster"] in("no","yes"):
        o.append(f'<rect x="740" y="420" width="260" height="320" rx="10" fill="#FFF8EA" stroke="{K}" stroke-width="9"/>')
        o.append(pizza(870,560,85))
        if R["poster"]=="no": o.append(f'<circle cx="870" cy="560" r="105" fill="none" stroke="#E2232E" stroke-width="16"/><path d="M796,486 L944,634" stroke="#E2232E" stroke-width="16"/>')
        else: o.append(f'<path d="M870,700 c-30,-28 -55,-40 -42,-62 c10,-16 32,-12 42,4 c10,-16 32,-20 42,-4 c13,22 -12,34 -42,62z" fill="#FF4F7A" stroke="{K}" stroke-width="5"/>')
        o.append(f'<text x="870" y="{728 if R["poster"]=="no" else 470}" text-anchor="middle" font-family="Archivo Black" font-size="34" fill="{K}">{"NO WAY" if R["poster"]=="no" else "YES WAY"}</text>')
    else:
        o.append(f'<rect x="760" y="440" width="220" height="270" rx="14" fill="#C79A5B" stroke="{K}" stroke-width="9"/><rect x="782" y="462" width="176" height="226" fill="#F3EADB"/>')
        o.append(f'<circle cx="840" cy="560" r="34" fill="#F3D9B5" stroke="{K}" stroke-width="5"/><circle cx="905" cy="565" r="32" fill="#E9B9C9" stroke="{K}" stroke-width="5"/><path d="M790,688 q50,-80 100,0 q40,-70 80,0" fill="#8A5A3C"/>')
    # cama: cabeceira
    o.append(f'<rect x="230" y="1010" width="620" height="520" rx="60" fill="#7A4E2F" stroke="{K}" stroke-width="10"/><rect x="262" y="1042" width="556" height="470" rx="40" fill="#8E5D38"/>')
    o.append(f'<ellipse cx="540" cy="1150" rx="230" ry="70" fill="#F7F3EA" stroke="{K}" stroke-width="8"/>')
    # mesa de cabeceira
    o.append(f'<rect x="880" y="1240" width="170" height="260" rx="10" fill="#9C6B43" stroke="{K}" stroke-width="9"/><path d="M880,1330 h170" stroke="{K}" stroke-width="6"/>')
    return "".join(o)

def blanket(who):
    R=ROOM[who]
    return (f'<path d="M150,1400 q120,-40 240,-6 q150,40 300,0 q120,-30 240,8 L1000,{H} L150,{H}Z" fill="{R["blanket"]}" stroke="{K}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M150,1400 q120,-40 240,-6 q150,40 300,0 q120,-30 240,8 L990,1450 q-120,-30 -240,0 q-150,40 -300,0 q-120,-34 -240,6Z" fill="{R["blanket2"]}"/>'
            f'<rect x="-420" y="1700" width="{W+840}" height="{H-1700}" fill="#4A3426"/>'
            f'<path d="M150,1700 h850" stroke="{K}" stroke-width="10"/>')

def phone(cx,cy,glow=1.0,typing=0.0,tt=0.0,uid="p"):
    o=[f'<g transform="translate({cx},{cy}) rotate(-6)"><rect x="-50" y="-80" width="100" height="160" rx="16" fill="#151515" stroke="{K}" stroke-width="7"/>'
       f'<rect x="-40" y="-68" width="80" height="128" rx="8" fill="#BFEAFF" opacity="{0.6+0.4*glow}"/>']
    for k in range(4): o.append(f'<rect x="-32" y="{-58+k*28}" width="{40+((k*37)%24)}" height="14" rx="7" fill="{"#5AA9FF" if k%2 else "#FFFFFF"}"/>')
    o.append('</g>')
    if typing>0:
        random.seed(int(tt*FPS*7)+hash(uid)%1000)
        for k in range(int(1+typing*3)):
            sx=cx+random.uniform(-60,60); sy=cy-random.uniform(80,150)
            o.append(f'<path d="M{sx},{sy} l{random.uniform(-14,14)},{-random.uniform(14,30)}" stroke="#FFF" stroke-width="6" stroke-linecap="round" opacity=".9"/>')
    return "".join(o)

def night(who,cx,cy,dark,uid,flame=False):
    """Luz: escuro azul com 'key light' do ecrã do telemóvel (e da chama do Matchy)."""
    if dark<=0.01: return ''
    o=[f'<defs><radialGradient id="nl{uid}" cx="{cx}" cy="{cy}" r="720" gradientUnits="userSpaceOnUse">'
       f'<stop offset="0" stop-color="#0A0F2A" stop-opacity="0"/><stop offset=".35" stop-color="#0A0F2A" stop-opacity="{0.25*dark}"/>'
       f'<stop offset="1" stop-color="#05081A" stop-opacity="{0.82*dark}"/></radialGradient>'
       f'<radialGradient id="pg{uid}" cx="{cx}" cy="{cy+120}" r="330" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#8FD8FF" stop-opacity="{0.35*dark}"/><stop offset="1" stop-color="#8FD8FF" stop-opacity="0"/></radialGradient>']
    if flame: o.append(f'<radialGradient id="fg{uid}" cx="{cx}" cy="{cy-250}" r="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FF9A3C" stop-opacity="{0.45*dark}"/><stop offset="1" stop-color="#FF9A3C" stop-opacity="0"/></radialGradient>')
    o.append('</defs>')
    o.append(f'<rect x="-420" width="{W+840}" height="{H}" fill="url(#nl{uid})"/><rect x="-420" width="{W+840}" height="{H}" fill="url(#pg{uid})"/>')
    if flame: o.append(f'<rect x="-420" width="{W+840}" height="{H}" fill="url(#fg{uid})"/>')
    return "".join(o)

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
_orig_face=rig.face
def _face_vis(c,expr,hx,hy,m=0.0,uid="x",back=True,blink=False):
    if isinstance(m,str) and CHARS[c].get("robot"): m=VNUM.get(m,0.0)   # o StickBot usa barras de som no visor
    return _orig_face(c,expr,hx,hy,m,uid,back,blink)
rig.face=_face_vis
def mnum(m): return VNUM.get(m,0.0) if isinstance(m,str) else m

def mouth_at(T,key,tt):
    """Visema do Rhubarb (A-H/X) quando existe; senão, envelope de volume."""
    if "vis" in T and key in T["vis"]:
        rt=tt-T.get("talk0",T["t0"])
        for a,b,v in T["vis"][key]:
            if a<=rt<b: return v
        return 0.0
    return mouth_env(T,key,tt)

def mouth_env(T,key,tt):
    if "env" not in T or key not in T["env"]: return 0.0
    env=T["env"][key]; j=int((tt-T.get("talk0",T["t0"]))*FPS)
    if j<0 or j>=len(env): return 0.0
    v=env[j]; return 0 if v<0.12 else (0.45 if v<0.5 else 1.0)

def bed_scene(who,expr,tt,m=0.0,typing=0.0,sky=0.0,dark=1.0,uid="b",extra_over=""):
    o=[room(who,sky,uid)]
    bob=-3*math.sin(tt*2.4)-5*mnum(m)
    o.append(f'<g transform="translate({CX},{TOP+bob}) scale({SC})">{character(who,expr,"type",0,0,m,f"{who}{uid}",((tt+0.4)%3.4)<0.1 and expr not in("sleep",))}')
    o.append(phone(0,382,1.0,0,tt,uid)); o.append(_hand(-35,439,CHARS[who]["skin"])); o.append(_hand(35,439,CHARS[who]["skin"]))
    o.append('</g>')
    o.append(blanket(who))
    if typing>0: o.append(phone_sparks(tt,typing,uid))
    o.append(extra_over)
    o.append(night(who,CX,TOP+330,dark*(1-0.75*sky),uid,flame=(who=="matchy" and expr!="sleep")))
    return "".join(o)

def phone_sparks(tt,typing,uid):
    random.seed(int(tt*FPS*13)+sum(map(ord,uid)))
    o=[]
    for k in range(int(1+typing*4)):
        sx=CX+random.uniform(-90,90); sy=TOP+SC*382-random.uniform(110,190)
        o.append(f'<path d="M{sx},{sy} l{random.uniform(-16,16)},{-random.uniform(16,34)}" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".95"/>')
    return "".join(o)

NOMES={"matchy":("MATCHY","#E3402F"),"olive":("OLIVE","#7FA03A"),"stickbot":("STICKBOT","#5A7BD6"),"grandpa":("GRANDPA STICK","#B07A3E")}
def name_tag(who,lt,x=60,y=1590):
    nm,col=NOMES[who]; k=min(1,max(0,lt/0.25)); k=1-(1-k)**3
    w=len(nm)*50+90
    return (f'<g transform="translate({x-(w+x)*(1-k)},{y})"><rect x="0" y="0" width="{w}" height="104" rx="22" fill="#FFFFFF" stroke="{K}" stroke-width="8"/>'
            f'<rect x="0" y="0" width="34" height="104" rx="14" fill="{col}" stroke="{K}" stroke-width="8"/>'
            f'<text x="56" y="72" font-family="Archivo Black" font-size="58" fill="{K}">{nm}</text></g>')

def panel(content,y,h,vb,label=None,col="#FFFFFF"):
    o=[f'<svg x="0" y="{y}" width="{W}" height="{h}" viewBox="{vb}" preserveAspectRatio="xMidYMid slice">{content}</svg>',
       f'<rect x="0" y="{y}" width="{W}" height="{h}" fill="none" stroke="{K}" stroke-width="12"/>']
    if label:
        who={"Matchy_Fire":"matchy","StickBot42":"stickbot","Grandpa_1952":"grandpa"}[label]; nm,cc=NOMES[who]
        w=max(len(nm)*38,len(label)*18)+100
        o.append(f'<rect x="24" y="{y+22}" width="{w}" height="104" rx="22" fill="#FFFFFF" stroke="{K}" stroke-width="6"/><rect x="24" y="{y+22}" width="26" height="104" rx="12" fill="{cc}" stroke="{K}" stroke-width="6"/>'
                 f'<text x="66" y="{y+70}" font-family="Archivo Black" font-size="44" fill="{K}">{nm}</text><text x="66" y="{y+108}" font-family="Poppins" font-weight="700" font-size="28" fill="#666">@{label}</text>')
    return "".join(o)

def chat_ui(msgs,typing_bubble=False,tt=0.0,scale=1.0,y_off=0.0,trophy=False,hl=None):
    """Telemóvel grande no centro com a conversa."""
    o=[f'<g transform="translate(540,{1140+y_off}) scale({scale}) translate(-540,-1140)">',
       f'<rect x="170" y="430" width="740" height="1420" rx="70" fill="#151515" stroke="{K}" stroke-width="12"/>',
       f'<rect x="200" y="470" width="680" height="1340" rx="44" fill="#F4F6FB"/>',
       f'<rect x="200" y="470" width="680" height="130" rx="44" fill="#5A7BD6"/><rect x="200" y="560" width="680" height="40" fill="#5A7BD6"/>',
       f'<text x="540" y="555" text-anchor="middle" font-family="Archivo Black" font-size="44" fill="#fff">#pizza-debate</text>']
    y=650
    if trophy:
        o.append(f'<circle cx="540" cy="840" r="150" fill="#FFE27A" opacity=".55"/>')
        o.append(f'<path d="M460,760 h160 v70 q0,90 -80,100 q-80,-10 -80,-100z" fill="#FFC531" stroke="{K}" stroke-width="9"/><path d="M460,780 q-60,0 -50,50 q10,40 60,40 M620,780 q60,0 50,50 q-10,40 -60,40" fill="none" stroke="{K}" stroke-width="9"/><rect x="515" y="930" width="50" height="50" fill="#FFC531" stroke="{K}" stroke-width="8"/><rect x="470" y="975" width="140" height="40" rx="8" fill="#8A5A3C" stroke="{K}" stroke-width="8"/>')
        o.append(f'<text x="540" y="1110" text-anchor="middle" font-family="Archivo Black" font-size="54" fill="{K}">Grandpa_1952</text>')
        wins=msgs
        o.append(f'<text x="540" y="1230" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="64" fill="#2E8B57">{wins} WINS</text>')
        o.append(f'<text x="540" y="1320" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="64" fill="#E2232E">0 LOSSES</text>')
        o.append(f'<text x="540" y="1440" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="#666">pizza debates since 2009</text>')
        o.append('</g>'); return "".join(o)
    for who,txt in msgs:
        if who=="sys":
            o.append(f'<rect x="250" y="{y}" width="580" height="70" rx="35" fill="#FFE9A8" stroke="{K}" stroke-width="5"/><text x="540" y="{y+47}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="32" fill="{K}">{esc(txt)}</text>')
            y+=100; continue
        col={"Matchy_Fire":"#FFD6CF","StickBot42":"#D6E4F5","Grandpa_1952":"#F3E2C2"}[who]
        rows=[[]]
        for w_ in txt.split():
            if len(" ".join(rows[-1]+[w_]))>(18 if who=="Grandpa_1952" else 21) and rows[-1]: rows.append([])
            rows[-1].append(w_)
        big=(who=="Grandpa_1952"); fs=52 if big else 44
        hgt=44+len(rows)*fs*1.2
        o.append(f'<text x="235" y="{y+30}" font-family="Poppins" font-weight="700" font-size="28" fill="#555">{who}</text>')
        o.append(f'<rect x="230" y="{y+44}" width="620" height="{hgt}" rx="30" fill="{col}" stroke="{K}" stroke-width="{8 if hl==who else 5}"/>')
        for k,r in enumerate(rows): o.append(f'<text x="262" y="{y+44+fs*1.05+k*fs*1.2}" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{K}">{esc(" ".join(r))}</text>')
        y+=hgt+75
    if typing_bubble:
        o.append(f'<text x="235" y="{y+30}" font-family="Poppins" font-weight="700" font-size="28" fill="#555">Grandpa_1952 is typing...</text>')
        o.append(f'<rect x="230" y="{y+44}" width="170" height="80" rx="40" fill="#F3E2C2" stroke="{K}" stroke-width="5"/>')
        for k in range(3):
            up=6*math.sin(tt*8-k*0.9); o.append(f'<circle cx="{272+k*43}" cy="{y+84+up}" r="13" fill="{K}"/>')
    o.append('</g>'); return "".join(o)

THREAD=[("Matchy_Fire","Pineapple does NOT belong on pizza!"),("StickBot42","Incorrect. Pineapple is fruit. Pizza is food."),("Matchy_Fire","WRONG!!!")]

def seg_at(tt):
    cur=timeline[0]
    for T in timeline:
        if tt>=T["t0"]: cur=T
    return cur

V2="-140 650 1360 995"     # recorte para 2 painéis (1080x790)
V3="-260 650 1600 778"     # recorte para 3 painéis (1080x525)

def frame(f):
    tt=f/FPS; T=seg_at(tt); sc=T["scene"]; lt=tt-T["t0"]; dur=T["t1"]-T["t0"]
    P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW]
    cap=T.get("en")
    if sc=="clock":
        P.append(f'<rect width="{W}" height="{H}" fill="#070A18"/>')
        P.append(f'<rect x="140" y="720" width="800" height="420" rx="50" fill="#1B1F2E" stroke="{K}" stroke-width="12"/>')
        P.append(f'<circle cx="540" cy="930" r="420" fill="#FF3B3B" opacity=".10"/>')
        z=1+0.08*lt
        P.append(f'<g transform="translate(540,930) scale({z}) translate(-540,-930)"><text x="540" y="1000" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="bold" font-size="210" fill="#FF4040">3:00</text>'
                 f'<text x="860" y="1080" text-anchor="end" font-family="DejaVu Sans Mono" font-weight="bold" font-size="60" fill="#FF4040">AM</text></g>')
    elif sc=="matchy":
        ex="angry"; m=mouth_at(T,"matchy",tt)
        z=1+0.04*min(1,lt/0.25)
        P.append(f'<g transform="translate(540,1150) scale({z}) translate(-540,-1150)">'+bed_scene("matchy",ex,tt,m,typing=(1 if T["id"]=="l1" else 0.4),uid="m")+'</g>')
        P.append(name_tag("matchy",lt))
    elif sc=="olive":
        m=mouth_at(T,"olive",tt)
        P.append(f'<rect width="{W}" height="{H}" fill="#0B1030"/>')
        P.append(f'<rect x="200" y="420" width="680" height="1340" fill="#FFD27A"/><rect x="200" y="420" width="680" height="1340" fill="none" stroke="{K}" stroke-width="14"/>')
        P.append(f'<path d="M880,420 l140,-60 v1460 l-140,-60z" fill="#7A4E2F" stroke="{K}" stroke-width="10"/>')
        P.append(f'<rect x="0" y="1760" width="{W}" height="{H-1760}" fill="#2A1E16"/>')
        P.append(f'<g transform="translate(540,{700-4*mnum(m)}) scale(1.3)">{character("olive","suspicious","crossed",0,0,m,"ol",((tt%3.1)<0.1))}</g>')
        P.append(f'<path d="M180,1760 L-200,{H} H1280 L900,1760z" fill="#FFD27A" opacity=".25"/>')
        P.append(name_tag("olive",lt,y=1600))
    elif sc=="pan":
        k=lt/dur; k=k*k*(3-2*k)
        a=bed_scene("matchy","angry",tt,0,0.4,uid="pm"); b=bed_scene("stickbot","suspicious",tt,0,0.4,uid="ps")
        P.append(f'<g transform="translate({-W*k},0)">{a}</g><g transform="translate({W*(1-k)},0)">{b}</g>')
        P.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF" opacity="{0.25*math.sin(k*math.pi)}"/>')
        P.append(''.join(f'<path d="M0,{y} H{W}" stroke="#FFFFFF" stroke-width="6" opacity="{0.35*math.sin(k*math.pi)}"/>' for y in range(300,1900,90)))
    elif sc=="stickbot":
        m=mouth_at(T,"stickbot",tt); z=1+0.04*min(1,lt/0.25)
        P.append(f'<g transform="translate(540,1150) scale({z}) translate(-540,-1150)">'+bed_scene("stickbot","suspicious",tt,m,typing=0.6,uid="s")+'</g>')
        P.append(name_tag("stickbot",lt))
    elif sc=="split2":
        shake=5*math.sin(tt*70)
        P.append(f'<rect width="{W}" height="{H}" fill="{K}"/>')
        P.append(f'<g transform="translate({shake},0)">'+panel(bed_scene("matchy","angry",tt,0,1.0,uid="w1"),330,790,V2,"Matchy_Fire","#FFD6CF")+'</g>')
        P.append(f'<g transform="translate({-shake},0)">'+panel(bed_scene("stickbot","angry",tt,0,1.0,uid="w2"),1130,790,V2,"StickBot42","#D6E4F5")+'</g>')
        random.seed(int(tt*6))
        for word in ("WRONG!","NO U","SOURCE?","WRONG!!"):
            if random.random()<0.6:
                x=random.uniform(230,850); y=random.uniform(420,1800); r=random.uniform(-14,14)
                P.append(f'<g transform="rotate({r} {x} {y})"><rect x="{x-len(word)*19-24}" y="{y-52}" width="{len(word)*38+48}" height="78" rx="20" fill="#FFF" stroke="{K}" stroke-width="7"/><text x="{x}" y="{y+6}" text-anchor="middle" font-family="Archivo Black" font-size="48" fill="#E2232E">{word}</text></g>')
        P.append(f'<rect x="70" y="110" width="940" height="170" rx="30" fill="#fff" stroke="{K}" stroke-width="8"/><text x="540" y="225" text-anchor="middle" font-family="Archivo Black" font-size="72" fill="#E2232E">3:07 AM</text>')
    elif sc=="phone_join":
        P.append(f'<rect width="{W}" height="{H}" fill="#0B1030"/>')
        msgs=THREAD+([("sys","Grandpa_1952 joined the chat")] if lt>0.1 else [])
        pop=1.0 if lt>0.25 else 0.9+0.4*math.sin(min(1,lt/0.25)*math.pi)*0.25
        P.append(chat_ui(msgs,False,tt,scale=pop*0.95,y_off=60))
    elif sc in("split3","dawn"):
        sky=0.0 if sc=="split3" else min(1,lt/(dur-0.4))
        P.append(f'<rect width="{W}" height="{H}" fill="{K}"/>')
        g_ex="determined"; o_ex="surprised" if sc=="split3" else ("neutral" if sky<0.5 else "sad")
        tap=0
        if sc=="split3":
            for k in range(4):
                if 0.25+k*0.48<=lt<0.25+k*0.48+0.12: tap=1
        P.append(panel(bed_scene("matchy",o_ex,tt,0,0,sky,uid="t1"),330,530,V3,"Matchy_Fire","#FFD6CF"))
        P.append(panel(bed_scene("stickbot",o_ex,tt,0,0,sky,uid="t2"),860,530,V3,"StickBot42","#D6E4F5"))
        gover=''
        if sc=="dawn":
            gover=f'<g transform="translate(700,1240)"><rect x="0" y="0" width="230" height="100" rx="50" fill="#F3E2C2" stroke="{K}" stroke-width="7"/>'+''.join(f'<circle cx="{58+k*57}" cy="{50+8*math.sin(tt*8-k)}" r="17" fill="{K}"/>' for k in range(3))+'</g>'
        P.append(panel(bed_scene("grandpa",g_ex,tt,0,tap*1.0,sky,uid="t3",extra_over=gover),1390,530,V3,"Grandpa_1952","#F3E2C2"))
        if sc=="split3":
            P.append(f'<rect x="70" y="110" width="940" height="170" rx="30" fill="#fff" stroke="{K}" stroke-width="8"/><text x="540" y="225" text-anchor="middle" font-family="Archivo Black" font-size="72" fill="{K}">3:08 AM</text>')
        else:
            hh=3+int(sky*3.2); mm=int((sky*3.2%1)*60) if sky<1 else 12
            P.append(f'<rect x="70" y="110" width="940" height="170" rx="30" fill="#fff" stroke="{K}" stroke-width="8"/><text x="540" y="225" text-anchor="middle" font-family="Archivo Black" font-size="72" fill="{K}">{hh}:{mm:02d} AM</text>')
    elif sc=="phone_msg":
        P.append(f'<rect width="{W}" height="{H}" fill="#2A2238"/>')
        P.append(f'<rect width="{W}" height="{H}" fill="#FFB36B" opacity=".35"/>')
        msgs=THREAD[1:]+[("sys","Grandpa_1952 joined the chat"),("Grandpa_1952","PINEAPPLE IS FINE. GO TO SLEEP.")]
        z=0.95+0.05*min(1,lt/0.3)
        P.append(chat_ui(msgs,False,tt,scale=z,y_off=60,hl="Grandpa_1952"))
    elif sc in("okay","okay_sleep"):
        P.append(f'<rect width="{W}" height="{H}" fill="{K}"/>')
        ex="embarrassed" if sc=="okay" else "sleep"
        if sc=="okay" and lt>dur-0.15: ex="sleep"
        m1=mouth_at(T,"matchy",tt); m2=mouth_at(T,"stickbot",tt)
        P.append(panel(bed_scene("matchy",ex,tt,m1,0,1.0,uid="k1"),330,790,V2,"Matchy_Fire","#FFD6CF"))
        P.append(panel(bed_scene("stickbot",ex,tt,m2,0,1.0,uid="k2"),1130,790,V2,"StickBot42","#D6E4F5"))
        if sc=="okay_sleep":
            P.append(f'<g font-family="Archivo Black" fill="#5A7BD6" stroke="{K}" stroke-width="3">'+''.join(f'<text x="{720+k*50}" y="{y0-k*55-20*math.sin(tt*3)}" font-size="{70-k*14}">Z</text>' for y0 in (640,1440) for k in range(3))+'</g>')
    elif sc=="phone_trophy":
        P.append(f'<rect width="{W}" height="{H}" fill="#2A2238"/><rect width="{W}" height="{H}" fill="#FFB36B" opacity=".45"/>')
        P.append(chat_ui(47,trophy=True,scale=0.95+0.05*min(1,lt/0.3),y_off=60))
    elif sc=="cta":
        content=bed_scene("grandpa","happy",tt,0,0,1.0,uid="cz")
        vw=600; vh=vw*H/W; vx=540-vw/2; vy=990-vh*0.58
        P.append(f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="{vx} {vy} {vw} {vh}" preserveAspectRatio="xMidYMid slice">{content}</svg>')
        P.append(f'<rect width="{W}" height="{H}" fill="#14102A" opacity=".55"/>')
        k=min(1,lt/0.22); pop=1+0.18*math.sin(k*math.pi) if k<1 else 1.0; pop*=k if k<1 else 1
        on=lt>0.8
        P.append(f'<g transform="translate(0,470) translate(540,960) scale({max(pop,0.01)}) translate(-540,-960)">'
                 f'<rect x="90" y="700" width="900" height="520" rx="50" fill="#FFFFFF" stroke="{K}" stroke-width="12"/>'
                 f'<text x="540" y="850" text-anchor="middle" font-family="Archivo Black" font-size="96" fill="{K}">FOLLOW</text>'
                 f'<text x="540" y="950" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="46" fill="#555">so Grandpa doesn\'t win again</text>'
                 f'<rect x="300" y="1010" width="480" height="140" rx="70" fill="{"#2E8B57" if on else "#E2232E"}" stroke="{K}" stroke-width="10"/>'
                 f'<text x="540" y="1102" text-anchor="middle" font-family="Archivo Black" font-size="62" fill="#fff">{"FOLLOWING" if on else "+ FOLLOW"}</text></g>')
        if k>=1:
            px=600+ (0 if lt>0.75 else (0.75-lt)*400); py=1110+(0 if lt>0.75 else (0.75-lt)*300); press=0.85 if 0.72<lt<0.88 else 1
            P.append(f'<g transform="translate({px},{py+470}) scale({press})"><path d="M0,0 l0,90 l24,-22 l18,40 l20,-9 l-18,-39 l32,-2z" fill="#fff" stroke="{K}" stroke-width="7" stroke-linejoin="round"/></g>')
    elif sc in("final","final_hold"):
        m=mouth_at(T,"grandpa",tt) if sc=="final" else 0
        # ECU no Avô: recorte apertado na cara, luz dourada do nascer do sol
        k=min(1,(tt-[x for x in timeline if x["id"]=="l10"][0]["t0"])/0.5)
        vw=1080-480*k*(k*(3-2*k)); vh=vw*H/W; vx=540-vw/2; vy=990-vh*0.58
        content=bed_scene("grandpa","happy",tt,m,0,1.0,uid="fz")
        P.append(f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="{vx} {vy} {vw} {vh}" preserveAspectRatio="xMidYMid slice">{content}</svg>')
        P.append(f'<rect width="{W}" height="{H}" fill="#FFB347" opacity=".18"/>')
        # brilho nos óculos (glint)
        gk=max(0,min(1,(tt-(T["t1"]-0.55 if sc=="final" else T["t0"]-0.55))/0.35)) if sc=="final" else 1.0
        if sc=="final_hold" or gk>0:
            s=1.0 if sc=="final_hold" else gk
            gx,gy=(473-vx)*W/vw,(983-vy)*H/vh
            P.append(f'<g transform="translate({gx},{gy}) scale({s}) rotate({tt*90})"><path d="M0,-70 L12,-12 L70,0 L12,12 L0,70 L-12,12 L-70,0 L-12,-12Z" fill="#FFFFFF" stroke="{K}" stroke-width="4"/></g>')
    if sc in("final","final_hold"): P.append(name_tag("grandpa",(tt-[x for x in timeline if x["id"]=="l10"][0]["t0"]),y=1700))
    P.append(caption(cap) if cap and sc not in("split2","split3","dawn") else '')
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
    f=int(float(sys.argv[3])*FPS); p=os.path.join(OUT,'still.svg'); open(p,'w').write(frame(f))
    subprocess.run(['rsvg-convert','-w','540','-h','960',p,'-o',os.path.join(OUT,f'still_{sys.argv[3]}.png')],check=True); sys.exit()
if MODO=='tudo': render(0,NFR)
# ---- final: masterização, vídeo e legendas ----
final=os.path.join(OUT,'Palitoons_S02_3AM_Comment_War.mp4')
from masterizar import masterizar
masterizar(os.path.join(OUT,'mix.wav'),os.path.join(OUT,'master.wav'))
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',os.path.join(FR,'f%04d.png'),'-i',os.path.join(OUT,'master.wav'),
 '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',final],check=True)
def ts(x): h=int(x//3600); m_=int(x%3600//60); s_=x%60; return f"{h:02d}:{m_:02d}:{int(s_):02d},{int((s_%1)*1000):03d}"
with open(os.path.join(OUT,'Palitoons_S02_legendas_PT.srt'),'w') as S, open(os.path.join(OUT,'Palitoons_S02_legendas_EN.srt'),'w') as SE:
    n=1
    for T in timeline:
        if not T.get("en"): continue
        S.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['pt']}\n\n"); SE.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['en']}\n\n"); n+=1
print("DUR",round(DUR,2),"frames",NFR,final)
