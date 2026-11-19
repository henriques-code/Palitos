import soundfile as sf, subprocess, os
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
out='/mnt/user-data/outputs/vozes'; os.makedirs(out,exist_ok=True)
C=[
("01_Fosforo","am_fenrir",1.1,"en-us","I'm totally calm. This is my calm face. ... OKAY, I'M NOT CALM!","asetrate=24000*1.06,aresample=24000,atempo=1/1.06"),
("02_Azeitona","bf_isabella",0.95,"en-gb","Wow. Bold choice. Wrong, but bold.",None),
("03_Avo","bm_george",0.8,"en-gb","Back in my day, we didn't have Wi-Fi. We had sticks. And we liked it.","asetrate=24000*0.93,aresample=24000,atempo=1/0.93,vibrato=f=5:d=0.25"),
("04_Bufas","am_eric",0.9,"en-us","Nobody panic... but I ate the gas station burrito.","asetrate=24000*0.94,aresample=24000,atempo=1/0.94"),
("05_Palito_IA","am_echo",1.0,"en-us","Processing... Done! I have made it worse by four hundred percent.","flanger=delay=2:depth=3:speed=8,aecho=0.8:0.6:12:0.4"),
("06_Gamer","am_puck",1.2,"en-us","Real life is so laggy. Where's the respawn button?","asetrate=24000*1.08,aresample=24000,atempo=1/1.08"),
("07_Influencer","af_bella",1.08,"en-us","Wait, wait! Do that again, but for the content!","asetrate=24000*1.05,aresample=24000,atempo=1/1.05"),
]
for n,v,s,l,t,f in C:
    a,sr=k.create(t,voice=v,speed=s,lang=l); raw=f'{n}.wav'; sf.write(raw,a,sr)
    af=(f+',' if f else '')+'loudnorm=I=-14:TP=-1.5'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af',af,'-ar','44100','-b:a','160k',f'{out}/{n}.mp3'],check=True)
# demo com todos
lst=open('l.txt','w')
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t','0.6','-b:a','160k','sil.mp3'],check=True)
for n,*_ in C: lst.write(f"file '{out}/{n}.mp3'\nfile '/home/claude/kok/sil.mp3'\n")
lst.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','l.txt','-ac','1','-b:a','160k',f'{out}/00_Todas_as_vozes.mp3'],check=True)
print(os.listdir(out))
