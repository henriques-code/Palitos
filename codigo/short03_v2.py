# Short 03 — "Unexpected Item" (Matchy, StickBot como caixa self-checkout, Olive). 1080x1920, 30 fps.
# Uso (na pasta com kokoro-v1.0.onnx e voices-v1.0.bin):
#   python3 short03_checkout.py <pasta_saida> [so_audio|still <s>|frames ini fim|final]
import os, sys, subprocess, math, random, json
import numpy as np, soundfile as sf
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from premium import defs, K
import rig
from rig import character, RINGGLOW, _hand, CHARS, E
import rig2
from rig2 import pose2
from cenarios import fundo, frente

OUT=sys.argv[1] if len(sys.argv)>1 else 'short03'; os.makedirs(OUT,exist_ok=True)
MODO=sys.argv[2] if len(sys.argv)>2 else 'tudo'
FR=os.path.join(OUT,'frames'); os.makedirs(FR,exist_ok=True)
FPS=30; W,H=1080,1920; SR=44100; GAP=0.16
SONS=os.environ.get("SONS",os.path.join(AQUI,'..','sons'))

# expressão só deste episódio: "calma falsa" do Matchy (sorriso forçado, olhos arregalados, veia)
E["fakecalm"]=dict(open=1.08,lid=0.05,pup=(0,0),ps=0.5,brow=(20,-12),mouth="smile",fx=["vein","sweat"])
# chama do Matchy: tamanho e tremor controlados por cena
FL=dict(boost=1.0,t=0.0)
_orig_flame=rig._flame
def _flame_live(hx,hy,e):
    base=_orig_flame(hx,hy,"angry" if e=="fakecalm" else e)
    if e=="embarrassed": return base
    k=FL["boost"]*(1+0.06*math.sin(FL["t"]*31)+0.04*math.sin(FL["t"]*17))
    return f'<g transform="translate({hx},{hy-118}) scale({k:.3f}) translate({-hx},{-(hy-118)})">{base}</g>'
rig._flame=_flame_live

# ---------------------------------------------------------------------------------
# Guião: (id, cena, voz, texto falado, legenda EN, legenda PT, duração se não houver fala)
SEGS=[
 ("l1","screen","05_Palito_IA","Unexpected item in bagging area.","Unexpected item in bagging area.","Artigo inesperado na zona de ensacamento.",None),
 ("l2","matchy","01_Fosforo","There's NOTHING in the bagging area!","There's NOTHING in the bagging area!","NÃO HÁ NADA na zona de ensacamento!",None),
 ("l3","bag","05_Palito_IA","Unexpected item in bagging area.","Unexpected item in bagging area.","Artigo inesperado na zona de ensacamento.",None),
 ("l4","attitude","05_Palito_IA","Unexpected... attitude, in bagging area.","Unexpected ATTITUDE in bagging area.","ATITUDE inesperada na zona de ensacamento.",None),
 ("l5","calm","01_Fosforo","I'm totally calm. This is my calm face.","I'm totally calm. This is my calm face.","Estou calmíssimo. Esta é a minha cara calma.",None),
 ("wait","wait",None,None,"Please wait for assistance...","Aguarde por assistência...",2.3),
 ("walk","olive_walk",None,None,None,None,0.85),
 ("scan","scan",None,None,"BEEP!","BIP!",1.35),
 ("l6","olive","02_Azeitona","Problem solved. Two cents. Overpriced.","Problem solved. Two cents. Overpriced.","Problema resolvido. Dois cêntimos. Caro.",None),
 ("l7","thanks","05_Palito_IA","Thank you for shopping with us!","Thank you for shopping with us!","Obrigado pela sua compra!",None),
 ("melt","melt",None,None,None,None,1.25),
 ("l8","fire","05_Palito_IA","Unexpected... FIRE, in bagging area.","Unexpected FIRE in bagging area.","FOGO inesperado na zona de ensacamento.",None),
 ("hold","fire_hold",None,None,None,None,0.75),
 ("cta","cta",None,None,None,None,1.4),
]
KEY={"01_Fosforo":"matchy","02_Azeitona":"olive","05_Palito_IA":"stickbot"}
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
def envelope(a):
    n=SR//FPS; env=np.array([np.sqrt(np.mean(a[j:j+n]**2)) for j in range(0,len(a),n)]); return np.clip(env/(np.percentile(env,95)+1e-9),0,1)

TL=os.path.join(OUT,'timeline.json')
if MODO in('tudo','so_audio'):
    audio=np.zeros(int(SR*45),np.float32); t=0.0; timeline=[]
    for S in SEGS:
        sid,scene,who,txt,en,pt,dur=S
        if who is None:
            timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+dur,en=en,pt=pt)); t+=dur; continue
        mp3=os.path.join(OUT,f'{sid}.mp3'); GV.falar(who,txt,mp3); a=load(mp3)
        lead=0.05 if sid=="l1" else 0.08
        key=KEY[who]; env={key: envelope(a).tolist()}; vis={key: lipsync(mp3,txt)}
        s=int((t+lead)*SR); audio[s:s+len(a)]+=a*0.9
        d=len(a)/SR+lead
        timeline.append(dict(id=sid,scene=scene,t0=t,t1=t+d+GAP,talk0=t+lead,talk1=t+d,env=env,vis=vis,en=en,pt=pt)); t+=d+GAP
    DUR=t
    # ---------------- SFX: biblioteca PALITOS\sons (CC0 / sintetizados) + síntese ----------------
    random.seed(3); np.random.seed(3)
    def lib(rel):
        x,sr=sf.read(os.path.join(SONS,rel),dtype='float32')
        if x.ndim>1: x=x.mean(1)
        if sr!=SR: x=np.interp(np.arange(0,len(x),sr/SR),np.arange(len(x)),x).astype(np.float32)
        return x
    def add(sig,at,g=1.0):
        s=int(at*SR)
        if s<0 or s>=len(audio): return
        n=min(len(sig),len(audio)-s); audio[s:s+n]+=sig[:n]*g
    def tone(f,d,v=0.25,typ='sine',dec=6):
        x=np.arange(int(SR*d))/SR
        w={'sine':np.sin(2*np.pi*f*x),'sq':np.sign(np.sin(2*np.pi*f*x))*0.5}[typ]
        return (w*np.exp(-x*dec)*v).astype(np.float32)
    def scanner_beep(): # bip de leitor de código de barras (sintetizado)
        x=np.arange(int(SR*0.16))/SR; w=np.sin(2*np.pi*2700*x)*0.6+np.sin(2*np.pi*5400*x)*0.15
        env=np.minimum(1,x*400)*np.minimum(1,(0.16-x)*120); return (w*env*0.35).astype(np.float32)
    def kiosk_error(): # "ding-dong" grave da máquina antes da voz
        return np.concatenate([tone(988,0.13,0.2,dec=9),tone(659,0.32,0.22,dec=6)])
    # ambiente de loja: zumbido fluorescente + murmúrio distante + carrinhos (contínuo: não há silêncios mortos)
    n=len(audio); x=np.arange(n)/SR
    hum=(np.sin(2*np.pi*100*x)*0.5+np.sin(2*np.pi*200*x)*0.3+np.sin(2*np.pi*300*x)*0.12)*0.010
    pink=np.cumsum(np.random.randn(n)).astype(np.float32); pink-=np.convolve(pink,np.ones(2000)/2000,'same'); pink/=np.abs(pink).max()+1e-9
    murm=np.convolve(np.random.randn(n),np.ones(60)/60,'same'); murm*= (0.6+0.4*np.sin(2*np.pi*0.37*x)); murm/=np.abs(murm).max()+1e-9
    audio+= (hum+pink*0.012+murm*0.020).astype(np.float32)
    whoosh=lib('cartoon/whoosh_rapido.wav'); bonk=lib('impactos_pancadas/impact_punch_heavy_001.wav')
    err=[lib(f'telemovel_interface/error_00{k}.wav') for k in (2,4,6)]
    rustle=[lib(f'objetos/cloth_{k}.wav') for k in (1,2,3,4)]
    flame_up=lib('cartoon/chama_acende.wav'); tick=lib('cartoon/tique_taque.wav'); sigh=lib('multidao/fs124996_aww.wav')
    steps=[lib(f'passos/footstep_concrete_00{k}.wav') for k in range(5)]
    coins=lib('objetos/handle_coins.wav'); conf=lib('telemovel_interface/confirmation_002.wav')
    sizzle=lib('ambiente_cozinha/fs593182_bacon_sizzling.wav'); alarm=lib('telemovel_interface/fs615471_border_alarm.wav')
    gasp=lib('multidao/fs763993_crwdreac_crowd_gasping_in_surprise_voice.wav'); pop=lib('cartoon/pop.wav'); notif=lib('cartoon/notificacao.wav')
    zipb=lib('cartoon/zip.wav'); boing=lib('cartoon/boing.wav')
    for T in timeline:
        i=T["id"]; a,b=T["t0"],T["t1"]
        if i=="l1": add(bonk,0.0,0.55); add(kiosk_error(),0.0,0.25)
        if i=="l2": add(flame_up,a+0.05,0.35); add(err[0],b-0.25,0.25)
        if i=="l3":
            for k in range(4): add(rustle[k%4],a+0.05+k*0.42,0.5)
        if i=="l4": add(flame_up,a+0.15,0.45); add(whoosh,a,0.25)
        if i=="l5": add(err[1],T["talk1"]+0.02,0.2)
        if i=="wait":
            add(tick[:int(SR*2.3)],a,0.45); add(sigh,a+0.9,0.30)
            for k in range(8): add(tone(1800 if k%2 else 2300,0.03,0.08,dec=90),a+0.1+k*0.28)
        if i=="walk":
            for k in range(3): add(steps[k],a+0.05+k*0.27,0.45)
        if i=="scan": add(whoosh,a+0.15,0.3); add(scanner_beep(),a+0.72,1.0); add(rustle[1],a+1.0,0.4)
        if i=="l6": add(coins,T["talk1"]-0.6,0.35)
        if i=="l7": add(conf,a+0.02,0.35); add(zipb,T["talk1"]-0.35,0.35); add(rustle[2],T["talk1"]-0.2,0.45)
        if i=="melt":
            add(sizzle[:int(SR*1.6)],a,0.30)
            for k in range(4): add(steps[(k+2)%5],a+0.08+k*0.3,0.35)
        if i=="l8":
            al=alarm[:int(SR*(b-a+0.8))]; add(al,a,0.12); add(sizzle[:int(SR*(b-a))],a,0.22); add(flame_up,a,0.5)
        if i=="hold": add(gasp,a+0.0,0.32); add(boing,a+0.05,0.30)
        if i=="cta": add(pop,a+0.03,0.55); add(notif,a+0.78,0.45); add(tone(1320,0.08,0.12),a+0.82)
    audio=audio[:int(DUR*SR)+1]
    sf.write(os.path.join(OUT,'mix.wav'),np.clip(audio,-1,1),SR)
    json.dump(dict(timeline=timeline,DUR=DUR),open(TL,'w'))
    print("DUR",round(DUR,2))
    for T in timeline: print(T["id"],round(T["t0"],2),round(T["t1"],2))
    if MODO=='so_audio': sys.exit()

D=json.load(open(TL)); timeline=D["timeline"]; DUR=D["DUR"]

# ---------------------------------------------------------------------------------
# Lip sync (Rhubarb A–H/X) — formas de boca iguais às do S02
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
    if isinstance(m,str) and CHARS[c].get("robot"): m=VNUM.get(m,0.0)
    return _orig_face(c,expr,hx,hy,m,uid,back,blink)
rig.face=_face_vis; rig2.face=_face_vis
def mnum(m): return VNUM.get(m,0.0) if isinstance(m,str) else m
def mouth_at(T,key,tt):
    if "vis" in T and key in T["vis"]:
        rt=tt-T.get("talk0",T["t0"])
        for a,b,v in T["vis"][key]:
            if a<=rt<b: return v
        return 0.0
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
        line=" ".join(r)
        # palavras em MAIÚSCULAS a vermelho (ênfase)
        parts=[];
        for w_ in r:
            col="#E2232E" if (w_.strip("!.,").isupper() and len(w_.strip("!.,"))>2) else K
            parts.append(f'<tspan fill="{col}">{esc(w_)}</tspan>')
        o.append(f'<text x="540" y="{110+30+fs*0.95+j*lh}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{K}">{" ".join(parts)}</text>')
    o.append('</g>')
    return "".join(o)

NOMES={"matchy":("MATCHY","#E3402F"),"olive":("OLIVE","#7FA03A"),"stickbot":("STICKBOT","#5A7BD6")}
def name_tag(who,lt,x=60,y=1640):
    nm,col=NOMES[who]; k=eout(lt/0.25)
    w=len(nm)*50+90
    return (f'<g transform="translate({x-(w+x)*(1-k)},{y})"><rect x="0" y="0" width="{w}" height="104" rx="22" fill="#FFFFFF" stroke="{K}" stroke-width="8"/>'
            f'<rect x="0" y="0" width="34" height="104" rx="14" fill="{col}" stroke="{K}" stroke-width="8"/>'
            f'<text x="56" y="72" font-family="Archivo Black" font-size="58" fill="{K}">{nm}</text></g>')
def panel_tag(who,y):
    nm,cc=NOMES[who]; w=len(nm)*40+90
    return (f'<rect x="24" y="{y+22}" width="{w}" height="84" rx="20" fill="#FFFFFF" stroke="{K}" stroke-width="6"/><rect x="24" y="{y+22}" width="26" height="84" rx="12" fill="{cc}" stroke="{K}" stroke-width="6"/>'
            f'<text x="66" y="{y+82}" font-family="Archivo Black" font-size="46" fill="{K}">{nm}</text>')

# ---------------------------------------------------------------------------------
# A máquina de self-checkout (com a cara do StickBot no ecrã)
SCX,SCY=880,830   # centro do ecrã
def kiosk(tt,mode="face",expr="neutral",m=0.0,alert=False,receipt=0.0,uid="k",beacon=False):
    o=[]
    # torre
    o.append(f'<rect x="720" y="640" width="320" height="860" rx="26" fill="#3E4A5C" stroke="{K}" stroke-width="10"/>'
             f'<rect x="742" y="664" width="276" height="16" rx="8" fill="#5D6B80"/>')
    # luz de aviso (farol) no topo
    on=(alert and int(tt*6)%2==0) or beacon
    o.append(f'<rect x="845" y="590" width="70" height="56" rx="16" fill="{"#FF2D2D" if on else "#7A2A2A"}" stroke="{K}" stroke-width="8"/>')
    if on: o.append(f'<circle cx="880" cy="612" r="120" fill="#FF3B3B" opacity=".25"/>')
    # ecrã
    o.append(f'<clipPath id="sc{uid}"><rect x="745" y="700" width="270" height="260" rx="18"/></clipPath>')
    bg="#14202E" if mode!="wait" else "#1E3A5F"
    o.append(f'<rect x="745" y="700" width="270" height="260" rx="18" fill="{bg}" stroke="{K}" stroke-width="8"/>')
    o.append(f'<g clip-path="url(#sc{uid})">')
    if mode in("face","receipt"):
        s=0.62 if mode=="face" else 0.42; fy=SCY+12 if mode=="face" else SCY-30
        o.append(f'<g transform="translate({SCX},{fy}) scale({s}) translate({-SCX},{-fy})">{rig.face("stickbot",expr,SCX,fy,m,"sb"+uid)}</g>')
        if mode=="receipt":
            o.append(f'<rect x="760" y="880" width="240" height="64" rx="10" fill="#FFFFFF"/><text x="772" y="922" font-family="DejaVu Sans Mono" font-weight="bold" font-size="25" fill="{K}">1x MATCH €0.02</text>')
    elif mode=="wait":
        o.append(f'<text x="880" y="760" text-anchor="middle" font-family="Archivo Black" font-size="26" fill="#FFFFFF">PLEASE WAIT</text>'
                 f'<text x="880" y="792" text-anchor="middle" font-family="Archivo Black" font-size="26" fill="#FFFFFF">FOR ASSISTANCE</text>')
        a=tt*400
        o.append(f'<g transform="translate(880,875) rotate({a})"><path d="M-30,-44 h60 l-30,44 l30,44 h-60 l30,-44z" fill="#FFE04A" stroke="#FFFFFF" stroke-width="5"/></g>')
    if alert:
        bl=int(tt*6)%2==0
        o.append(f'<rect x="745" y="900" width="270" height="60" fill="{"#E2232E" if bl else "#9E1616"}"/><text x="880" y="941" text-anchor="middle" font-family="Archivo Black" font-size="21" fill="#FFFFFF">⚠ UNEXPECTED ITEM</text>')
    o.append('</g>')
    o.append(f'<rect x="745" y="700" width="270" height="260" rx="18" fill="none" stroke="{K}" stroke-width="8"/>')
    # reflexo no vidro
    o.append(f'<path d="M770,720 l60,0 l-40,80 l-40,0z" fill="#FFFFFF" opacity=".10"/>')
    # balcão + leitor + zona de ensacamento
    o.append(f'<rect x="460" y="1170" width="620" height="60" rx="14" fill="#8E9AAB" stroke="{K}" stroke-width="10"/>'
             f'<rect x="480" y="1230" width="580" height="270" fill="#5D6B80" stroke="{K}" stroke-width="10"/>'
             f'<path d="M520,1300 h500 M520,1360 h500" stroke="#4B576A" stroke-width="8"/>')
    o.append(f'<rect x="780" y="1150" width="220" height="34" rx="10" fill="#1A1E2A" stroke="{K}" stroke-width="7"/>'
             f'<rect x="796" y="1158" width="188" height="16" rx="6" fill="#FF3B3B" opacity="{0.55+0.45*math.sin(tt*9)**2:.2f}"/>')
    # suporte dos sacos (zona de ensacamento) — com etiqueta
    o.append(f'<path d="M500,1170 V990 M720,1170 V990 M490,990 H730" stroke="#B9C3D0" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M500,1170 V990 M720,1170 V990 M490,990 H730" stroke="{K}" stroke-width="4" fill="none" opacity=".5"/>'
             f'<rect x="520" y="1186" width="180" height="34" rx="8" fill="#FFE04A" stroke="{K}" stroke-width="5"/><text x="610" y="1211" text-anchor="middle" font-family="Archivo Black" font-size="20" fill="{K}">BAGGING AREA</text>')
    return "".join(o)

def bag_empty(x,y,ang=0,sc=1.0):
    return (f'<g transform="translate({x},{y}) rotate({ang}) scale({sc})">'
            f'<path d="M-70,-20 q-10,-60 20,-80 M70,-20 q10,-60 -20,-80" stroke="#E8ECF2" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<path d="M-70,-20 q-10,-60 20,-80 M70,-20 q10,-60 -20,-80" stroke="{K}" stroke-width="4" fill="none" opacity=".6"/>'
            f'<path d="M-80,-20 h160 l18,170 q-98,22 -196,0z" fill="#F7F9FB" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M-40,10 q-6,60 4,110 M30,0 q10,60 0,120" stroke="#C9D2DD" stroke-width="5" fill="none"/></g>')

# fila de clientes genéricos (figurantes cinzentos, não são personagens do elenco)
def extra(x,y,s,age=0.0,tint="#9AA6B5",uid="e"):
    hx,hy=x,y; r=58*s
    o=[f'<path d="M{x},{y+r} V{y+r+170*s} M{x},{y+r+60*s} l-50*s,0" stroke="{K}" stroke-width="{16*s}" stroke-linecap="round"/>'.replace('*s',''),]
    o=[f'<path d="M{x},{y+r} V{y+r+170*s}" stroke="{K}" stroke-width="{18*s}" stroke-linecap="round"/>',
       f'<path d="M{x},{y+r+170*s} l{-34*s},{110*s} M{x},{y+r+170*s} l{34*s},{110*s}" stroke="{K}" stroke-width="{16*s}" stroke-linecap="round"/>',
       f'<path d="M{x},{y+r+50*s} l{-40*s},{90*s} M{x},{y+r+50*s} l{40*s},{90*s}" stroke="{K}" stroke-width="{14*s}" stroke-linecap="round"/>',
       f'<ellipse cx="{hx}" cy="{hy+age*16*s}" rx="{r}" ry="{r*0.95}" fill="{tint}" stroke="{K}" stroke-width="{8*s}"/>']
    ey=hy+age*16*s-6*s
    for sd in (-1,1): o.append(f'<path d="M{hx+sd*20*s-9*s},{ey} h{18*s}" stroke="{K}" stroke-width="{7*s}" stroke-linecap="round"/>')
    o.append(f'<path d="M{hx-16*s},{ey+30*s} q{16*s},{-10*s} {32*s},0" stroke="{K}" stroke-width="{6*s}" fill="none" stroke-linecap="round"/>')
    if age>0.35:  # barba a crescer (o tempo a passar)
        L=(age-0.35)/0.65*120*s
        o.append(f'<path d="M{hx-30*s},{ey+44*s} q{30*s},{L*0.4+20*s} {60*s},0 l{-10*s},{L} q{-20*s},{20*s} {-40*s},0z" fill="#F4F4F4" stroke="{K}" stroke-width="{5*s}"/>')
    return "".join(o)

def cobweb(x,y,s,k):
    if k<=0: return ''
    o=[f'<g opacity="{min(1,k*1.5):.2f}" transform="translate({x},{y}) scale({s*k})">']
    for a in range(0,91,30): o.append(f'<path d="M0,0 L{120*math.cos(math.radians(a))},{120*math.sin(math.radians(a))}" stroke="#FFFFFF" stroke-width="4"/>')
    for rr in (40,80,115): o.append(f'<path d="M{rr},0 Q{rr*0.8},{rr*0.8} 0,{rr}" stroke="#FFFFFF" stroke-width="3" fill="none"/>')
    o.append('</g>'); return "".join(o)

def light(rim=0.25,alarm=0.0,tt=0.0,uid="L"):
    """Key fluorescente fria + rim verde do ecrã; na punchline, alarme laranja/vermelho a pulsar."""
    o=[f'<defs><radialGradient id="rg{uid}" cx="{SCX}" cy="{SCY}" r="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#5CFFB0" stop-opacity="{rim:.2f}"/><stop offset="1" stop-color="#5CFFB0" stop-opacity="0"/></radialGradient>'
       f'<linearGradient id="kg{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8FBFF" stop-opacity=".16"/><stop offset=".6" stop-color="#E8FBFF" stop-opacity="0"/><stop offset="1" stop-color="#2A3442" stop-opacity=".22"/></linearGradient></defs>',
       f'<rect x="-420" width="1920" height="{H}" fill="url(#kg{uid})"/><rect x="-420" width="1920" height="{H}" fill="url(#rg{uid})"/>']
    if alarm>0:
        p=0.5+0.5*math.sin(tt*14)
        o.append(f'<rect x="-420" width="1920" height="{H}" fill="#FF5A1E" opacity="{alarm*(0.18+0.22*p):.2f}"/>')
        o.append(f'<rect x="-420" width="1920" height="{H}" fill="#5A0A00" opacity="{alarm*0.25:.2f}"/>')
    return "".join(o)

MINVW=float(os.environ.get('MINVW','940'))
def cam(content,cx,cy,vw,shake=0.0,tt=0.0,rot=0.0):
    if vw<MINVW and not NOWIDE[0]: cy=cy-(MINVW-vw)*0.15; cx=(cx+560)/2; vw=MINVW
    vh=vw*H/W; sx=shake*math.sin(tt*67); sy=shake*math.cos(tt*53)
    g=f'<g transform="rotate({rot} 540 960)">' if rot else '<g>'
    return f'{g}<svg x="0" y="0" width="{W}" height="{H}" viewBox="{cx-vw/2+sx:.1f} {cy-vh/2+sy:.1f} {vw:.1f} {vh:.1f}" preserveAspectRatio="xMidYMid slice">{content}</svg></g>'

CUR=[0.0]; NOWIDE=[False]
def placed(svg,cx,top,sc=1.35):
    t=CUR[0]; ph=cx*0.013
    sway=3.2*math.sin(t*2.3+ph)                       # balanço do corpo (graus), pivô nos pés
    sq=0.035*math.sin(t*4.6+ph)                       # squash & stretch a respirar
    hop=-14*max(0,math.sin(t*3.1+ph))**8              # saltinho periódico
    fy=437
    return (f'<g transform="translate({cx},{top+hop:.1f}) scale({sc})">'
            f'<g transform="translate(0,{fy}) rotate({sway:.2f}) scale({1-sq:.3f},{1+sq:.3f}) translate(0,{-fy})">{svg}</g></g>')

def matchy(expr,pose,tt,m=0.0,uid="m",cx=330,top=760,arms=None,legs="stand",blink_off=0.0):
    bob=-3*math.sin(tt*2.6)-4*mnum(m)
    bl=((tt+blink_off)%3.3)<0.09 and expr not in("fakecalm",)
    if arms:
        rig2.POSES2["_tmp"+uid]=dict(view="front",arms=arms,legs=legs,expr=expr)
        s=pose2("matchy","_tmp"+uid,expr,0,0,m,uid,blink=bl)
    else: s=character("matchy",expr,pose,0,0,m,uid,bl)
    return placed(s,cx,top+bob)

def world(tt,uid="w",kmode="face",kexpr="neutral",km=0.0,alert=False,extras_age=0.0,queue=True,dx=0.0):
    o=[fundo("supermercado",0.0,dx,uid)]
    if queue:
        for j,(x,y,s,tn) in enumerate(((-230,880,1.0,"#8E9AAB"),(-60,860,1.05,"#A7B2C0"),(110,900,0.95,"#9AA6B5"))):
            o.append(extra(x+6*math.sin(tt*1.3+j),y+3*math.sin(tt*2+j),s,extras_age*(1-0.25*j),tn,f"q{j}"))
            o.append(cobweb(x-60,y-40,0.9,max(0,extras_age-0.45)*2))
    o.append(kiosk(tt,kmode,kexpr,km,alert,uid=uid))
    return "".join(o)

# ---------------------------------------------------------------------------------
def seg_at(tt):
    cur=timeline[0]
    for T in timeline:
        if tt>=T["t0"]: cur=T
    return cur
def T_of(i): return [x for x in timeline if x["id"]==i][0]

def frame(f):
    tt=f/FPS; CUR[0]=tt; T=seg_at(tt); sc=T["scene"]; NOWIDE[0]=sc in("fire","fire_hold","calm"); lt=tt-T["t0"]; dur=T["t1"]-T["t0"]; FL["t"]=tt; FL["boost"]=1.0
    P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW,f'<rect width="{W}" height="{H}" fill="{K}"/>']
    cap=T.get("en"); tag=None
    if sc=="screen":
        # gancho: punho do Matchy a bater no balcão + ecrã vermelho a piscar, zoom a sair do ecrã
        m=mouth_at(T,"stickbot",tt)
        w_=world(tt,"a",kmode="face",kexpr="angry" if lt>0.9 else "neutral",km=m,alert=True)
        w_+=matchy("angry","idle",tt,0,"ma")+light(0.35,0,tt,"a")
        vw=560+260*ease(lt/dur); shake=14*max(0,1-lt/0.3)
        P.append(cam(w_,470,SCY+120,vw,shake,tt))
        if lt<0.35:   # impacto do punho
            k=1-lt/0.35
            P.append(f'<g opacity="{k:.2f}"><path d="M300,1500 l60,-120 l40,90 l70,-110 l20,120 l90,-60 l-40,110z" fill="#FFE04A" stroke="{K}" stroke-width="8"/>'
                     f'<text x="380" y="1470" text-anchor="middle" font-family="Archivo Black" font-size="90" fill="#E2232E" stroke="{K}" stroke-width="4">BANG!</text></g>')
        tag="stickbot"
    elif sc=="matchy":
        m=mouth_at(T,"matchy",tt); FL["boost"]=1.0+0.25*ease(lt/0.4)
        w_=world(tt,"b",alert=True)+matchy("angry",None,tt,m,"mb",arms=("open","open"),legs="wide")+frente("supermercado",0,0)+light(0.25,0,tt,"b")
        P.append(cam(w_,420,1060,760+40*ease(lt/dur),5*max(0,1-lt/0.25),tt))
        tag="matchy"
    elif sc=="bag":
        m=mouth_at(T,"stickbot",tt)
        w_=world(tt,"c",kmode="face",kexpr="neutral",km=m,alert=True)
        w_+=matchy("angry",None,tt,0,"mc",arms=("hip","surrender"),legs="stand")
        # saco vazio a abanar na mão direita do Matchy (mão no ar)
        ang=22*math.sin(tt*16); hx=330+1.35*(70+50); hy=760+1.35*(322+22-85)
        w_+=bag_empty(hx+8,hy+40,ang,0.95)
        w_+=''.join(f'<path d="M{hx+120},{hy+k*40} l40,{-10+k*10}" stroke="{K}" stroke-width="8" stroke-linecap="round"/>' for k in range(3))
        w_+=light(0.3,0,tt,"c")
        P.append(cam(w_,610,1000,1000,0,tt))
        tag="stickbot"
    elif sc=="attitude":
        # ecrã dividido: em cima o StickBot no ecrã; em baixo push-in no Matchy com a chama a crescer
        m=mouth_at(T,"stickbot",tt); FL["boost"]=1.0+0.9*ease(lt/dur)
        top=world(tt,"d1",kmode="face",kexpr="suspicious",km=m,alert=False)+light(0.4,0,tt,"d1")
        P.append(f'<svg x="0" y="330" width="{W}" height="700" viewBox="{SCX-200} {SCY-130} 400 259" preserveAspectRatio="xMidYMid slice">{top}</svg>')
        P.append(f'<rect x="0" y="330" width="{W}" height="700" fill="none" stroke="{K}" stroke-width="12"/>')
        bot=world(tt,"d2")+matchy("angry","idle",tt,0,"md")+light(0.2,0,tt,"d2")
        vw=700-260*ease(lt/dur); vh=vw*890/1080
        P.append(f'<svg x="0" y="1030" width="{W}" height="890" viewBox="{330-vw/2} {930-vh/2-80*ease(lt/dur)} {vw} {vh}" preserveAspectRatio="xMidYMid slice">{bot}</svg>')
        P.append(f'<rect x="0" y="1030" width="{W}" height="890" fill="none" stroke="{K}" stroke-width="12"/>')
        P.append(panel_tag("stickbot",330)+panel_tag("matchy",1030))
    elif sc=="calm":
        m=mouth_at(T,"matchy",tt); FL["boost"]=1.9+0.15*math.sin(tt*9)
        twitch=(int(tt*FPS)%9)<2
        w_=world(tt,"e",alert=True)+matchy("fakecalm","idle",tt,m,"me")+light(0.2,0,tt,"e")
        vw=520-50*ease(lt/dur)
        P.append(cam(w_,330+3*math.sin(tt*40),1000,vw,3 if twitch else 0,tt))
        P.append(f'<rect width="{W}" height="{H}" fill="#FF6A2E" opacity="{0.05+0.04*math.sin(tt*9):.2f}"/>')
        tag="matchy"
    elif sc=="wait":
        k=lt/dur; FL["boost"]=1.5
        w_=world(tt,"f",kmode="wait",extras_age=k)+matchy("angry" if k<0.6 else "sad","idle",tt,0,"mf")+light(0.2,0,tt,"f")
        # luz da montra a passar de dia para noite e outra vez (time-lapse)
        P.append(cam(w_,470,960,1080,0,tt))
        P.append(f'<rect width="{W}" height="{H}" fill="#0A0F2A" opacity="{0.35*math.sin(k*math.pi*2)**2:.2f}"/>')
        # relógio de parede a girar
        P.append(f'<g transform="translate(860,1380)"><circle r="120" fill="#FFFFFF" stroke="{K}" stroke-width="10"/>'
                 f'<path d="M0,0 L{70*math.sin(tt*25)},{-70*math.cos(tt*25)}" stroke="{K}" stroke-width="10" stroke-linecap="round"/>'
                 f'<path d="M0,0 L{45*math.sin(tt*2)},{-45*math.cos(tt*2)}" stroke="#E2232E" stroke-width="12" stroke-linecap="round"/><circle r="10" fill="{K}"/></g>')
        P.append(f'<text x="540" y="1700" text-anchor="middle" font-family="Archivo Black" font-size="50" fill="#FFFFFF" stroke="{K}" stroke-width="3">{1+int(k*3)} HOURS LATER</text>')
    elif sc=="olive_walk":
        k=lt/dur; ox=-260+500*eout(k)
        ol=pose2("olive","a andar","suspicious",0,0,0,"ow",phase=tt*1.9)
        w_=world(tt,"g",alert=True,extras_age=1.0)+matchy("surprised","idle",tt,0,"mg")+placed(ol,ox,760)+frente("supermercado",0,0)+light(0.2,0,tt,"g")
        P.append(cam(w_,300,1060,1100,0,tt))
    elif sc=="scan":
        k=lt/dur
        # a Olive pega no Matchy (deitado) e passa-lhe a cabeça no leitor
        ol=pose2("olive","agachado" if False else "braços abertos","suspicious",0,0,0,"os")
        e_=ease((k-0.1)/0.5); mx=700+190*e_; my=1150-60*math.sin(e_*math.pi)
        mt=pose2("matchy","deitado","scared" if k<0.55 else "embarrassed",0,0,0,"ms"); ms_=1.2
        w_=world(tt,"h",kmode="face",kexpr="surprised",alert=False,extras_age=1.0)
        w_+=placed(ol,250,760)
        w_+=f'<g transform="translate({mx-150*ms_},{my-437*ms_}) scale({-ms_},{ms_})">{mt}</g>'
        if 0.5<k<0.7: w_+=f'<rect x="760" y="1080" width="260" height="90" fill="#FF3B3B" opacity=".55"/><path d="M780,1125 h220" stroke="#FFFFFF" stroke-width="6"/>'
        w_+=light(0.3,0,tt,"h")
        P.append(cam(w_,640,1060,1000,6 if 0.52<k<0.6 else 0,tt))
        if 0.52<k<0.85:
            p=eout((k-0.52)/0.12)
            P.append(f'<g transform="translate(800,620) scale({p:.2f}) rotate(-8)"><rect x="-190" y="-70" width="380" height="140" rx="30" fill="#FFFFFF" stroke="{K}" stroke-width="10"/><text x="0" y="36" text-anchor="middle" font-family="Archivo Black" font-size="96" fill="#2E8B57">BEEP!</text></g>')
        cap=None
    elif sc=="olive":
        m=mouth_at(T,"olive",tt)
        bl=((tt%3.1)<0.09)
        w_=world(tt,"i",kmode="receipt",kexpr="happy",extras_age=1.0)
        w_+=placed(character("olive","suspicious","crossed",0,0,m,"oi",bl),330,760-4*mnum(m))
        w_+=light(0.25,0,tt,"i")
        P.append(cam(w_,380,1000,620+30*ease(lt/dur),0,tt))
        tag="olive"
    elif sc=="thanks":
        m=mouth_at(T,"stickbot",tt); k=lt/dur
        top=world(tt,"j1",kmode="receipt",kexpr="happy",km=m)+light(0.4,0,tt,"j1")
        P.append(f'<svg x="0" y="330" width="{W}" height="700" viewBox="{SCX-200} {SCY-130} 400 259" preserveAspectRatio="xMidYMid slice">{top}</svg>')
        P.append(f'<rect x="0" y="330" width="{W}" height="700" fill="none" stroke="{K}" stroke-width="12"/>')
        # em baixo: o Matchy dentro do saco, e o saco a fechar-se por cima dele
        close=ease((k-0.45)/0.4); FL["boost"]=0.8
        bot=world(tt,"j2",kmode="receipt",kexpr="happy")
        mt=matchy("embarrassed","idle",tt,0,"mj",cx=610,top=760+260*close)
        bagsvg=(f'<path d="M470,1000 h280 l30,190 q-170,40 -340,0z" fill="#F7F9FB" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>'
                f'<path d="M500,1040 q-6,70 4,130 M700,1030 q10,70 0,140" stroke="#C9D2DD" stroke-width="6" fill="none"/>')
        hk=1-close
        handles=(f'<path d="M480,1005 q{-20*hk+60*close},{-120*hk-60*close} {120*hk+140*(close)},{-150*hk-80*close}" stroke="#F7F9FB" stroke-width="22" fill="none" stroke-linecap="round"/>'
                 f'<path d="M740,1005 q{20*hk-60*close},{-120*hk-60*close} {-120*hk-120*close},{-150*hk-80*close}" stroke="#F7F9FB" stroke-width="22" fill="none" stroke-linecap="round"/>')
        knot=f'<circle cx="610" cy="{925-0*close}" r="{26*close}" fill="#F7F9FB" stroke="{K}" stroke-width="6"/>' if close>0.6 else ''
        clip=f'<clipPath id="bc"><rect x="300" y="0" width="600" height="1010"/></clipPath>'
        bot+=clip+f'<g clip-path="url(#bc)">{mt}</g>'+bagsvg+handles+knot+light(0.25,0,tt,"j2")
        P.append(f'<svg x="0" y="1030" width="{W}" height="890" viewBox="300 720 620 511" preserveAspectRatio="xMidYMid slice">{bot}</svg>')
        P.append(f'<rect x="0" y="1030" width="{W}" height="890" fill="none" stroke="{K}" stroke-width="12"/>')
        P.append(panel_tag("stickbot",330)+panel_tag("matchy",1030))
    elif sc=="melt":
        k=lt/dur; ox=330+520*k
        ol=pose2("olive","a andar","neutral",0,0,0,"om",phase=tt*1.9)
        w_=world(tt,"k",kmode="face",kexpr="happy",extras_age=1.0,dx=120*k)
        # saco ao lado da Olive, a fumegar e a pingar
        bx=ox+150; by=1210
        smoke=''.join(f'<circle cx="{bx+20*math.sin(tt*5+j)}" cy="{by-170-j*55-30*((tt*1.5+j*0.3)%1)}" r="{22+j*10}" fill="#9A9A9A" opacity="{0.55-j*0.12:.2f}"/>' for j in range(4))
        drip=''.join(f'<path d="M{bx-50+j*45},{by+90} q6,{20+30*((tt*2+j*0.4)%1)} 0,{40+40*((tt*2+j*0.4)%1)}" stroke="#E8ECF2" stroke-width="10" stroke-linecap="round"/>' for j in range(3))
        bag=(f'<g transform="translate({bx},{by})"><path d="M-90,-110 h180 l20,200 q-110,26 -220,0z" fill="#F7F9FB" stroke="{K}" stroke-width="9"/>'
             f'<ellipse cx="0" cy="-20" rx="60" ry="50" fill="#FF8A3C" opacity="{0.35+0.25*k:.2f}"/><path d="M-60,-110 q60,-90 120,0" stroke="#F7F9FB" stroke-width="18" fill="none"/></g>')
        w_+=smoke+bag+drip+placed(ol,ox,760)+light(0.2,0.3*k,tt,"k")
        P.append(cam(w_,ox+60,1060,1000,0,tt))
    elif sc in("fire","fire_hold"):
        # ECU do saco em chamas; o Matchy espreita, envergonhado, com a chama ENORME. Luz de alarme.
        m=mouth_at(T,"stickbot",tt) if sc=="fire" else 0
        lt2=tt-T_of("l8")["t0"]
        FL["boost"]=2.6+0.3*math.sin(tt*11)
        bx,by=540,1250
        o=[f'<rect width="{W}" height="{H}" fill="#3A1A10"/>',fundo("supermercado",0.0,0,"z")]
        o.append(f'<rect x="-420" width="1920" height="{H}" fill="#2A0A00" opacity=".55"/>')
        pop=eout((lt2-0.35)/0.35)
        mt=matchy("embarrassed" if lt2>1.2 else "scared","idle",tt,0,"mz",cx=bx,top=by-560-220*pop)
        o.append(f'<clipPath id="fz"><rect x="0" y="0" width="1080" height="{by-120}"/></clipPath><g clip-path="url(#fz)">{mt}</g>')
        # labaredas
        for j in range(7):
            fx=bx-230+j*76; hgt=150+90*math.sin(tt*9+j*1.7)**2+120*pop
            o.append(f'<path d="M{fx-40},{by-110} q-10,{-hgt*0.6} 40,{-hgt} q50,{hgt*0.4} 40,{hgt}z" fill="#FF6A2E" stroke="{K}" stroke-width="7"/><path d="M{fx-14},{by-110} q0,{-hgt*0.4} 14,{-hgt*0.55} q20,{hgt*0.3} 14,{hgt*0.55}z" fill="#FFE27A"/>')
        o.append(f'<path d="M{bx-300},{by-130} h600 l40,420 q-340,60 -680,0z" fill="#F7F9FB" stroke="{K}" stroke-width="12" stroke-linejoin="round"/>')
        o.append(f'<path d="M{bx-260},{by-120} q40,30 20,90 q60,-40 120,10 q50,-50 120,-10 q40,-40 110,-10" stroke="#C9D2DD" stroke-width="8" fill="none"/>')
        o.append(f'<ellipse cx="{bx}" cy="{by+80}" rx="220" ry="140" fill="#FF8A3C" opacity=".35"/>')
        o.append(f'<text x="{bx}" y="{by+210}" text-anchor="middle" font-family="Archivo Black" font-size="54" fill="{K}" opacity=".85">THANK YOU!</text>')
        # faíscas
        random.seed(int(tt*FPS))
        for j in range(14):
            sx=bx+random.uniform(-380,380); sy=by-200-random.uniform(0,700)
            o.append(f'<circle cx="{sx}" cy="{sy}" r="{random.uniform(4,10):.1f}" fill="#FFE27A"/>')
        o.append(light(0,1.0,tt,"z"))
        z=1.0+0.06*ease(lt2/1.5)+(0.05*eout((lt2-T_of("l8")["t1"]+T_of("l8")["t0"])/0.2) if sc=="fire_hold" else 0)
        P.append(f'<g transform="translate(540,1100) scale({z:.3f}) translate(-540,-1100)">'+cam("".join(o),540,1000,1080,10 if lt2<0.4 else 3,tt)+'</g>')
        if sc=="fire_hold": cap=T_of("l8")["en"]
    elif sc=="cta":
        # cartão em forma de talão (liga à piada): "FOLLOW before the machine wins"
        P.append(f'<rect width="{W}" height="{H}" fill="#2A0A00"/><rect width="{W}" height="{H}" fill="#FF6A2E" opacity="{0.25+0.1*math.sin(tt*14):.2f}"/>')
        k=eout(lt/0.25); y0=1960-1200*k
        zz=''.join(f'l30,30 l30,-30 ' for _ in range(13))
        on=lt>0.8
        P.append(f'<g transform="translate(150,{y0}) rotate(-3)">'
                 f'<path d="M0,0 {zz} V1000 H0Z" fill="#FFFFFF" stroke="{K}" stroke-width="10" stroke-linejoin="round"/>'
                 f'<text x="390" y="150" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="bold" font-size="40" fill="{K}">STICKVILLE MARKET</text>'
                 f'<path d="M60,190 H720" stroke="{K}" stroke-width="5" stroke-dasharray="14 10"/>'
                 f'<text x="60" y="270" font-family="DejaVu Sans Mono" font-weight="bold" font-size="44" fill="{K}">1x FOLLOW</text><text x="720" y="270" text-anchor="end" font-family="DejaVu Sans Mono" font-weight="bold" font-size="44" fill="#2E8B57">FREE</text>'
                 f'<text x="390" y="420" text-anchor="middle" font-family="Archivo Black" font-size="110" fill="{K}">FOLLOW</text>'
                 f'<text x="390" y="500" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#555">before the machine wins 🔥</text>'
                 f'<rect x="150" y="560" width="480" height="140" rx="70" fill="{"#2E8B57" if on else "#E2232E"}" stroke="{K}" stroke-width="10"/>'
                 f'<text x="390" y="652" text-anchor="middle" font-family="Archivo Black" font-size="62" fill="#fff">{"FOLLOWING" if on else "+ FOLLOW"}</text>'
                 f'<path d="M60,760 H720" stroke="{K}" stroke-width="5" stroke-dasharray="14 10"/>'
                 + ''.join(f'<rect x="{90+i*22}" y="800" width="{8 if i%3 else 14}" height="120" fill="{K}"/>' for i in range(28)) +
                 '</g>')
        if k>=1:
            px=560+(0 if lt>0.75 else (0.75-lt)*400); py=y0+640+(0 if lt>0.75 else (0.75-lt)*300); press=0.85 if 0.72<lt<0.88 else 1
            P.append(f'<g transform="translate({px},{py}) scale({press})"><path d="M0,0 l0,90 l24,-22 l18,40 l20,-9 l-18,-39 l32,-2z" fill="#fff" stroke="{K}" stroke-width="7" stroke-linejoin="round"/></g>')
        cap=None
    if tag and sc not in("attitude","thanks"): P.append(name_tag(tag,lt))
    P.append(caption(cap,lt if sc!="fire_hold" else 1.0) if cap else '')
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
# ---- final: master v5 (−12 LUFS, pico −1 dBTP), vídeo e legendas ----
final=os.path.join(OUT,'Palitoons_S03_Unexpected_Item_v2.mp4')
V5="highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,acompressor=threshold=-26dB:ratio=4:attack=4:release=80:makeup=3,volume=13dB,alimiter=limit=0.8:attack=0.5:release=40:level=false,asoftclip=type=tanh:threshold=0.8"
G=float(os.environ.get("MASTER_GAIN","0"))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',os.path.join(OUT,'mix.wav'),'-af',(f"volume={G}dB," if G else "")+V5,'-ar','48000',os.path.join(OUT,'master.wav')],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',os.path.join(FR,'f%04d.png'),'-i',os.path.join(OUT,'master.wav'),
 '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',final],check=True)
def ts(x): h=int(x//3600); m_=int(x%3600//60); s_=x%60; return f"{h:02d}:{m_:02d}:{int(s_):02d},{int((s_%1)*1000):03d}"
with open(os.path.join(OUT,'Palitoons_S03_legendas_PT.srt'),'w') as S, open(os.path.join(OUT,'Palitoons_S03_legendas_EN.srt'),'w') as SE:
    n=1
    for T in timeline:
        if not T.get("en"): continue
        S.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['pt']}\n\n"); SE.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{T['en']}\n\n"); n+=1
print("DUR",round(DUR,2),"frames",NFR,final)
