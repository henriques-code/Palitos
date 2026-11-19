# Short 01 — "Password Expired" (Grandpa Stick + StickBot). 1080x1920, 30 fps.
# Uso (na pasta com kokoro-v1.0.onnx e voices-v1.0.bin):  python3 short01_password.py <pasta_saida>
import os, sys, subprocess, math, random
import numpy as np, soundfile as sf
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from premium import defs, K
from rig import character, RINGGLOW
import gerar_vozes as GV

OUT=sys.argv[1] if len(sys.argv)>1 else 'short01'; os.makedirs(OUT,exist_ok=True)
FR=os.path.join(OUT,'frames'); os.makedirs(FR,exist_ok=True)
FPS=30; W,H=1080,1920; SR=44100
GAP=0.28
# (quem, texto falado, legenda EN, legenda PT, expressão, pose, ecrã do computador)
LINES=[
 ("stickbot","Your password has expired.","Your password has expired.","A tua palavra-passe expirou.","neutral","talk",("PASSWORD EXPIRED","#FF4F5E")),
 ("grandpa","Expired? It's a password, not a yogurt!","Expired?! It's a password, not a yogurt!","Expirou?! É uma palavra-passe, não é um iogurte!","surprised","point",None),
 ("grandpa","Fine. Grandpa.","Fine. \"Grandpa\".","Pronto. \"Grandpa\".","suspicious","idle",("PASSWORD: Grandpa","#34E7FF")),
 ("stickbot","Must contain a number.","Must contain a number.","Tem de ter um número.","happy","talk",("MUST CONTAIN A NUMBER","#FFB52E")),
 ("grandpa","Grandpa one.","\"Grandpa1\".","\"Grandpa1\".","neutral","talk",("PASSWORD: Grandpa1","#34E7FF")),
 ("stickbot","Must contain a capital letter, a symbol, and the blood of a dragon.","Must contain a capital letter, a symbol... and the blood of a dragon.","Tem de ter uma maiúscula, um símbolo... e sangue de dragão.","happy","talk",("+ CAPITAL + SYMBOL + DRAGON BLOOD","#FFB52E")),
 ("grandpa","Back in my day, the password was knocking twice!","Back in my day, the password was knocking TWICE!","No meu tempo, a palavra-passe era bater DUAS vezes à porta!","angry","crossed",None),
 ("stickbot","Password accepted!","Password accepted!","Palavra-passe aceite!","happy","talk",("ACCEPTED","#4CFF7A")),
 (None,None,None,None,None,None,None),   # Avô a festejar (sem fala)
 ("stickbot","Your password has","Your password has—","A tua palavra-passe—","neutral","talk",("PASSWORD EXP","#FF4F5E")),
]
# --- vozes --------------------------------------------------------------------
NAME={"grandpa":"03_Avo","stickbot":"05_Palito_IA"}
cwd=os.getcwd(); timeline=[]; t=0.0; audio=np.zeros(int(SR*40),np.float32)
def load(path):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(a,np.float32)
for i,L in enumerate(LINES):
    who=L[0]
    if who is None:
        timeline.append(dict(i=i,who=None,t0=t,t1=t+1.1)); t+=1.1; continue
    mp3=os.path.join(OUT,f'l{i:02d}.mp3'); GV.falar(NAME[who],L[1],mp3); a=load(mp3)
    if i==len(LINES)-1: a=a[:int(len(a)*0.97)]
    s=int(t*SR); audio[s:s+len(a)]+=a*0.9
    n=SR//FPS; env=np.array([np.sqrt(np.mean(a[j:j+n]**2)) for j in range(0,len(a),n)]); env=env/(np.percentile(env,95)+1e-9)
    timeline.append(dict(i=i,who=who,t0=t,t1=t+len(a)/SR,env=np.clip(env,0,1))); t+=len(a)/SR+(GAP if i<len(LINES)-1 else 0.0)
DUR=t
# --- SFX sintetizados (sem direitos de autor) ----------------------------------
def tone(f,d,v=0.25,typ='sine'):
    x=np.arange(int(SR*d))/SR; w=np.sin(2*np.pi*f*x) if typ=='sine' else np.sign(np.sin(2*np.pi*f*x))*0.5
    return (w*np.exp(-x*6)*v).astype(np.float32)
def add(sig,at): s=int(at*SR); audio[s:s+len(sig)]+=sig[:max(0,len(audio)-s)]
def clicks(at,n=6):
    for k in range(n): add((np.random.randn(int(SR*0.025))*np.exp(-np.arange(int(SR*0.025))/120)*0.18).astype(np.float32),at+k*0.09+random.random()*0.03)
random.seed(3); np.random.seed(3)
for T in timeline:
    i=T["i"]
    if i in(0,9): add(np.concatenate([tone(330,0.12,0.22,'sq'),tone(220,0.22,0.22,'sq')]),T["t0"]-0.12 if T["t0"]>0.2 else 0.02)
    if i in(3,5): add(np.concatenate([tone(440,0.08,0.15,'sq'),tone(440,0.08,0.15,'sq')]),T["t0"]-0.1)
    if i in(2,4): clicks(T["t0"]+0.1,7)
    if i==6: add(np.concatenate([tone(80,0.12,0.4),tone(80,0.12,0.4)]),T["t1"]-0.5)   # bater duas vezes
    if i==7: add(np.concatenate([tone(880,0.12,0.2),tone(1320,0.3,0.2)]),T["t0"]-0.05)
    if i==8: add(np.concatenate([tone(523,0.1,0.2),tone(659,0.1,0.2),tone(784,0.25,0.2)]),T["t0"])
audio=audio[:int(DUR*SR)+1]
sf.write(os.path.join(OUT,'mix.wav'),np.clip(audio,-1,1),SR)
# --- cenário ---------------------------------------------------------------------
def room(screen_txt,screen_col,shake=0):
    o=[f'<rect width="{W}" height="{H}" fill="#E9D7B9"/>',
       ''.join(f'<rect x="{x}" y="0" width="60" height="{H}" fill="#E2CDA9"/>' for x in range(0,W,120)),
       f'<rect x="0" y="1380" width="{W}" height="{H-1380}" fill="#9C6B43"/>',
       ''.join(f'<path d="M0,{y} H{W}" stroke="#87593A" stroke-width="5"/>' for y in range(1440,H,90)),
       f'<rect x="0" y="1360" width="{W}" height="26" fill="#7A4E2F" stroke="{K}" stroke-width="6"/>',
       # quadro e relógio
       f'<rect x="70" y="330" width="170" height="210" rx="10" fill="#C79A5B" stroke="{K}" stroke-width="8"/><rect x="92" y="352" width="126" height="166" fill="#A8C9E0"/><path d="M92,470 l40,-50 l30,30 l25,-20 l31,58 Z" fill="#6E9A4E"/>',
       f'<circle cx="930" cy="420" r="70" fill="#FFF8EA" stroke="{K}" stroke-width="9"/><path d="M930,420 v-42 M930,420 l28,14" stroke="{K}" stroke-width="8" stroke-linecap="round"/>']
    # computador antigo (CRT) ao centro
    sx=W/2+shake
    o.append(f'<rect x="{sx-250}" y="380" width="500" height="380" rx="40" fill="#D8D2C2" stroke="{K}" stroke-width="10"/>')
    o.append(f'<rect x="{sx-205}" y="420" width="410" height="290" rx="26" fill="#0E1A12" stroke="{K}" stroke-width="8"/>')
    if screen_txt:
        rows=[screen_txt] if len(screen_txt)<=16 else [r.strip() for r in screen_txt.replace(' + ','\n+ ').split('\n')] if '+' in screen_txt else [screen_txt[:len(screen_txt)//2].rsplit(' ',1)[0], screen_txt[len(screen_txt[:len(screen_txt)//2].rsplit(' ',1)[0]):].strip()]
        fs=min(44,int(360/(max(len(r) for r in rows)*0.6)))
        y0=565-(len(rows)-1)*fs*0.6
        for k,r in enumerate(rows): o.append(f'<text x="{sx}" y="{y0+k*fs*1.2}" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="bold" font-size="{fs}" fill="{screen_col}">{r}</text>')
        o.append(f'<rect x="{sx-205}" y="420" width="410" height="290" rx="26" fill="url(#scan)" opacity=".25"/>')
    o.append(f'<rect x="{sx-70}" y="760" width="140" height="70" fill="#BDB6A4" stroke="{K}" stroke-width="8"/><rect x="{sx-170}" y="826" width="340" height="40" rx="12" fill="#D8D2C2" stroke="{K}" stroke-width="8"/>')
    return "".join(o)
SCAN='<defs><pattern id="scan" width="4" height="6" patternUnits="userSpaceOnUse"><rect width="4" height="3" fill="#000"/></pattern></defs>'
def caption(en,a=1.0):
    if not en: return ''
    rows=[[]]
    for w_ in en.split():
        if len(" ".join(rows[-1]+[w_]))>24 and rows[-1]: rows.append([])
        rows[-1].append(w_)
    def esc(s): return s.replace('&','&amp;').replace('"','&quot;')
    fs=52 if len(rows)<=2 else 46; lh=fs*1.25; hgt=60+lh*len(rows)
    o=[f'<g opacity="{a}"><rect x="70" y="110" width="940" height="{hgt}" rx="30" fill="#fff" stroke="{K}" stroke-width="8"/>']
    for k,r in enumerate(rows): o.append(f'<text x="540" y="{110+30+fs*0.95+k*lh}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="{fs}" fill="{K}">{esc(" ".join(r))}</text>')
    o.append('</g>'); return "".join(o)
# --- personagens: posição e estado por fotograma ---------------------------------
POS={"grandpa":(265,930),"stickbot":(815,930)}; SC=1.3
def state_at(tt):
    cur=None; last={"grandpa":("neutral","idle"),"stickbot":("neutral","idle")}
    for T in timeline:
        L=LINES[T["i"]]
        if tt>=T["t0"]:
            cur=T
            if L[0]: last[L[0]]=(L[4],L[5])
            if T["i"]==8: last["grandpa"]=("laugh","celebrate")
            if T["i"]>=8 and L[0] is None: last["stickbot"]=("happy","idle")
    # reações do ouvinte
    if cur:
        i=cur["i"]
        if i in(0,): last["grandpa"]=("suspicious","idle")
        if i in(3,5): last["grandpa"]=("sad","shrug") if i==5 else ("suspicious","idle")
        if i==6: last["stickbot"]=("scared","idle")
        if i==7: last["grandpa"]=("surprised","idle")
        if i==9: last["grandpa"]=("surprised","idle")
        if i in(1,2,4): last["stickbot"]=("neutral","idle")
    return cur,last
def screen_at(tt):
    s=(None,None)
    for T in timeline:
        L=LINES[T["i"]]
        if tt>=T["t0"] and L[6]: s=L[6]
    return s
nfr=int(DUR*FPS)
for f in range(nfr):
    tt=f/FPS; cur,st=state_at(tt); txt,col=screen_at(tt)
    sp=cur["who"] if cur else None
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW,SCAN]
    # "punch" de câmara no início de cada fala
    z=1.0; zx=W/2
    if cur:
        k=min(1,(tt-cur["t0"])/0.18); z=1+0.035*math.sin(k*math.pi/2)*(1 if sp else 0.6); zx=POS[sp][0] if sp else 265
    parts.append(f'<g transform="translate({zx},{H*0.62}) scale({z}) translate({-zx},{-H*0.62})">')
    shake=6*math.sin(tt*60) if (cur and cur["i"] in(0,9) and tt-cur["t0"]<0.35) else 0
    parts.append(room(txt,col,shake))
    for c in("grandpa","stickbot"):
        ex,po=st[c]; m=0.0
        if cur and sp==c and cur["t0"]<=tt<cur["t1"]:
            j=int((tt-cur["t0"])*FPS); v=cur["env"][min(j,len(cur["env"])-1)]
            m=0 if v<0.12 else (0.45 if v<0.5 else 1.0)
        bx,by=POS[c]; bob=-4*math.sin(tt*2.2+(0 if c=="grandpa" else 1.3)) - 6*m
        blink=((tt+(0.7 if c=="grandpa" else 0))%3.6)<0.1
        parts.append(f'<ellipse cx="{bx}" cy="{by+620}" rx="170" ry="22" fill="#000" opacity=".12"/>')
        parts.append(f'<g transform="translate({bx},{by+bob}) scale({SC})">{character(c,ex,po,0,0,m,f"{c}{f}",blink)}</g>')
    parts.append('</g>')
    en=None
    if cur and cur["who"]: en=LINES[cur["i"]][2]
    parts.append(caption(en))
    parts.append('</svg>')
    open(os.path.join(OUT,'f.svg'),'w').write("".join(parts))
    subprocess.run(['rsvg-convert','-w',str(W),'-h',str(H),os.path.join(OUT,'f.svg'),'-o',os.path.join(FR,f'f{f:04d}.png')],check=True)
final=os.path.join(OUT,'Palitoons_S01_Password_Expired.mp4')
# masterização: -14 LUFS, pico verdadeiro <= -1.5 dBTP (ver masterizar.py)
from masterizar import masterizar
masterizar(os.path.join(OUT,'mix.wav'),os.path.join(OUT,'master.wav'))
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',os.path.join(FR,'f%04d.png'),'-i',os.path.join(OUT,'master.wav'),
 '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',final],check=True)
# legendas PT (CC) em SRT para carregar no YouTube
def ts(x): h=int(x//3600); m_=int(x%3600//60); s_=x%60; return f"{h:02d}:{m_:02d}:{int(s_):02d},{int((s_%1)*1000):03d}"
with open(os.path.join(OUT,'Palitoons_S01_legendas_PT.srt'),'w') as S, open(os.path.join(OUT,'Palitoons_S01_legendas_EN.srt'),'w') as SE:
    n=1
    for T in timeline:
        L=LINES[T["i"]]
        if not L[0]: continue
        S.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{L[3]}\n\n"); SE.write(f"{n}\n{ts(T['t0'])} --> {ts(T['t1'])}\n{L[2]}\n\n"); n+=1
print("DUR",round(DUR,2),"frames",nfr,final)
