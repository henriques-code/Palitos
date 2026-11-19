# Vozes oficiais do Palitoons (v2) — Kokoro-82M (Apache 2.0) via kokoro-onnx + efeitos ffmpeg.
# Precisa de kokoro-v1.0.onnx e voices-v1.0.bin (releases de thewh1teagle/kokoro-onnx) na pasta atual.
import soundfile as sf, subprocess, os, sys
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
out=sys.argv[1] if len(sys.argv)>1 else 'vozes'; os.makedirs(out,exist_ok=True)
def P(r): return f"asetrate=24000*{r},aresample=24000,atempo={1/r:.4f}"
VELHO="highpass=f=160,equalizer=f=250:t=q:w=1:g=-4,lowpass=f=6000,equalizer=f=3000:t=q:w=1:g=-2,tremolo=f=5.5:d=0.15"
NASAL="highpass=f=250,equalizer=f=1400:t=q:w=1.2:g=7,equalizer=f=3200:t=q:w=1:g=4"
# ficheiro, voz, velocidade, sotaque, frase típica, efeitos
VOZES=[
("01_Fosforo","am_fenrir",1.1,"en-us","I'm totally calm. This is my calm face. ... OKAY, I'M NOT CALM!",P(1.06)),
("02_Azeitona","bf_isabella",0.95,"en-gb","Wow. Bold choice. Wrong, but bold.",None),
("03_Avo","bm_lewis",0.8,"en-gb","Back in my day... we didn't have Wi-Fi. We had sticks. And we liked it!",P(0.9)+","+VELHO),   # v2: opção F aprovada
("04_Bufas","am_eric",0.9,"en-us","Nobody panic... but I ate the gas station burrito.",P(0.94)),
("05_Palito_IA","am_echo",1.0,"en-us","Processing... Done! I have made it worse by four hundred percent.","flanger=delay=1:depth=1.5:speed=6"),
("06_Gamer","am_puck",1.2,"en-us","Real life is so laggy. Where's the respawn button?",P(1.08)),
("07_Influencer","af_nova",1.2,"en-us","Oh my gosh, you guys! Wait, wait, do that again, but for the content!",P(1.15)+","+NASAL),  # v2: opção C aprovada
]
def falar(nome,texto,ficheiro):
    for n,v,s,l,_,f in VOZES:
        if n==nome or n.endswith(nome):
            a,sr=k.create(texto,voice=v,speed=s,lang=l); sf.write('_tmp.wav',a,sr)
            af=(f+',' if f else '')+'highpass=f=120,equalizer=f=200:t=q:w=1:g=-2,loudnorm=I=-14:TP=-1.5'
            subprocess.run(['ffmpeg','-y','-loglevel','error','-i','_tmp.wav','-af',af,'-ar','44100','-ac','1','-b:a','160k',ficheiro],check=True); return
    raise ValueError(nome)
if __name__=='__main__':
    for n,_,_,_,t,_ in VOZES: falar(n,t,f'{out}/{n}.mp3')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t','0.6','-b:a','160k','_sil.mp3'],check=True)
    with open('_l.txt','w') as L:
        for n,*_ in VOZES: L.write(f"file '{os.path.abspath(out)}/{n}.mp3'\nfile '{os.path.abspath('_sil.mp3')}'\n")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','_l.txt','-ac','1','-b:a','160k',f'{out}/00_Todas_as_vozes.mp3'],check=True)
    print(sorted(os.listdir(out)))
