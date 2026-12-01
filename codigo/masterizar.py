# Masterização de áudio para Shorts: -12 LUFS integrado, pico verdadeiro <= -1.0 dBTP (regra 22/11/2026). Limitador 0,87 (≈ -1,2 dBTP) aprovado 24/11/2026.
import subprocess, json, re, sys
def medir(path):
    r=subprocess.run(['ffmpeg','-i',path,'-af','loudnorm=I=-12:TP=-1.0:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    J=json.loads(re.findall(r'\{[^{}]*\}',r)[-1]); return float(J['input_i']),float(J['input_tp'])
def masterizar(wav_in,wav_out,alvo=-12.0):
    g=0.0
    for _ in range(6):   # ganho + limitador, repetido até acertar (6 passagens, OK volume 24/11/2026)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',wav_in,'-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.87:attack=3:release=60:level=false,aresample=48000','-ar','48000',wav_out],check=True)
        I,TP=medir(wav_out)
        if abs(I-alvo)<0.4: break
        g+=alvo-I
    return I,TP
if __name__=='__main__': print(masterizar(sys.argv[1],sys.argv[2]))
