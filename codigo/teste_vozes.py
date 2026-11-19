# Teste de vozes: cada personagem v2 diz a sua frase com boca animada pelo volume do áudio.
import sys, os, subprocess, numpy as np
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
src=open(os.path.join(AQUI,'charsheet.py')).read().split('\nCH=[')[0]
g={}; exec(compile(src,'charsheet','exec'),g)
K=g['K']; defs=g['defs']
VOZ='/mnt/user-data/outputs/vozes'; FPS=30; W,H=1080,1920
# nome, card, fundo, mp3, frase, hy offset, info da boca
C=[("FÓSFORO",g['card_fosforo'],"#FFE9D6","01_Fosforo","I'm totally calm. This is my calm face... OKAY, I'M NOT CALM!",150,dict(dy=66,cov="#E3402F",crx=46,cry=20)),
 ("AZEITONA",g['card_azeitona'],"#EEF3DC","02_Azeitona","Wow. Bold choice. Wrong, but bold.",170,dict(dy=72,cov="#7FA03A",crx=56,cry=26)),
 ("AVÔ",g['card_avo'],"#F3EADB","03_Avo","Back in my day... we didn't have Wi-Fi. We had sticks. And we liked it!",160,dict(dy=104,cov=None,crx=0,cry=0)),
 ("O BUFAS",g['card_bufas'],"#EEF0D6","04_Bufas","Nobody panic... but I ate the gas station burrito.",160,dict(dy=72,cov="#C3CD80",crx=68,cry=20)),
 ("PALITO IA",g['card_ia'],"#E3EEF8","05_Palito_IA","Processing... Done! I have made it worse by 400%.",160,dict(dy=40,cov="#14202E",crx=40,cry=18,led=True)),
 ("GAMER",g['card_gamer'],"#EAE2F7","06_Gamer","Real life is so laggy. Where's the respawn button?",160,dict(dy=75,cov="#F1D2A2",crx=40,cry=14)),
 ("INFLUENCER",g['card_influ'],"#FCE4EF","07_Influencer","Oh my gosh, you guys! Wait, wait, do that again, but for the content!",160,dict(dy=72,cov="#F2CE98",crx=40,cry=22))]
PRE,POST=0.5,0.7
def env(mp3):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',mp3,'-ac','1','-ar','24000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(a,np.int16).astype(float)/32768; n=24000//FPS
    r=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x),n)])
    r=r/(np.percentile(r,95)+1e-9); r=np.convolve(r,[.25,.5,.25],'same')
    return np.clip(r,0,1)
def mouth(hx,hy,m,o):
    y=hy+m['dy']; s=[]
    if m['cov']: s.append(f'<ellipse cx="{hx}" cy="{y-4}" rx="{m["crx"]+8}" ry="{m["cry"]+10}" fill="{m["cov"]}"/>' if not m.get('led') else f'<rect x="{hx-48}" y="{y-22}" width="96" height="40" fill="{m["cov"]}"/>')
    if m.get('led'):
        for i,dx in enumerate((-30,-15,0,15,30)):
            h=6+o*30*(1-abs(dx)/45)*(0.8+0.2*((i*7)%3)/2)
            s.append(f'<rect x="{hx+dx-5}" y="{y-h/2}" width="10" height="{h}" rx="4" fill="#34E7FF"/>')
        return "".join(s)
    if o<0.12:
        s.append(f'<path d="M{hx-30},{y} q30,{12} 60,0" stroke="{K}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    else:
        rx=24+o*10; ry=6+o*26
        s.append(f'<ellipse cx="{hx}" cy="{y+ry*0.3}" rx="{rx}" ry="{ry}" fill="#3A1A16" stroke="{K}" stroke-width="8"/>')
        if ry>14: s.append(f'<ellipse cx="{hx}" cy="{y+ry*0.3+ry*0.55}" rx="{rx*0.55}" ry="{ry*0.32}" fill="#E0566A"/>')
    return "".join(s)
os.makedirs('fr',exist_ok=True); f=0; lst=open('a.txt','w')
for idx,(nome,fn,bg,mp3,txt,hyo,m) in enumerate(C):
    e=env(f'{VOZ}/{mp3}.mp3'); dur=len(e)/FPS; nfr=int((PRE+dur+POST)*FPS)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i',f'anullsrc=r=44100:cl=mono','-t',str(PRE),f'p{idx}.wav'])
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{VOZ}/{mp3}.mp3','-ar','44100','-ac','1','-af',f'apad=pad_dur={POST}',f'v{idx}.wav'])
    lst.write(f"file 'p{idx}.wav'\nfile 'v{idx}.wav'\n")
    for k in range(nfr):
        t=k/FPS-PRE; o=e[int(t*FPS)] if 0<=t<dur else 0
        o=0 if o<0.12 else (0.45 if o<0.5 else 1.0)  # 3 posições, estilo cartoon
        bob=-6*o; cx,top=0,0; hx,hy=cx,top+hyo
        body=fn(cx,top)+mouth(hx,hy,m,o)
        sc=1.65; ty=640+bob
        cap=txt if len(txt)<36 else txt
        # quebra a legenda em 2 linhas
        wds=txt.split(); l1=[];l2=[]
        for w_ in wds: (l1 if len(" ".join(l1+[w_]))<=30 and not l2 else l2).append(w_)
        svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),
             '<defs><filter id="ringglow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',
             f'<rect width="{W}" height="{H}" fill="{bg}"/>',
             f'<ellipse cx="540" cy="{640+600*sc}" rx="230" ry="26" fill="#000" opacity=".08"/>',
             f'<g transform="translate(540,{ty}) scale({sc})">{body}</g>',
             f'<rect x="80" y="110" width="920" height="170" rx="28" fill="#fff" stroke="{K}" stroke-width="8"/>',
             f'<text x="540" y="{185 if l2 else 215}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="46" fill="{K}">{" ".join(l1)}</text>',
             (f'<text x="540" y="245" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="46" fill="{K}">{" ".join(l2)}</text>' if l2 else ''),
             f'<text x="540" y="1790" text-anchor="middle" font-family="Archivo Black" font-size="78" fill="{K}">{nome}</text>',
             f'<text x="540" y="1850" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#6B625A">voz {idx+1}/7 · teste</text>','</svg>']
        open('t.svg','w').write("".join(svg).replace('&','&amp;') if False else "".join(svg))
        subprocess.run(['rsvg-convert','-w',str(W),'-h',str(H),'t.svg','-o',f'fr/f{f:04d}.png'],check=True); f+=1
lst.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','a.txt','-c:a','pcm_s16le','audio.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i','fr/f%04d.png','-i','audio.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-af','loudnorm=I=-14:TP=-1.5','-shortest','/mnt/user-data/outputs/Palitoons_teste_vozes.mp4'],check=True)
print('frames',f)
