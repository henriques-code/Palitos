import numpy as np, wave
SR=44100; D=13.0; out=np.zeros(int(SR*D)); rng=np.random.default_rng(3)
def env(n,a=0.005,r=0.05):
    e=np.ones(n); na=min(int(a*SR),n//3); nr=min(int(r*SR),n//2)
    if na: e[:na]=np.linspace(0,1,na)
    if nr: e[-nr:]=np.linspace(1,0,nr)
    return e
def add(t,s,g=1.0):
    i=int(t*SR); n=min(len(s),len(out)-i)
    if n>0: out[i:i+n]+=s[:n]*g
def tone(f0,f1,d,kind="sine",vib=0):
    n=int(d*SR); tt=np.arange(n)/SR; f=np.linspace(f0,f1,n)*(1+vib*np.sin(2*np.pi*6*tt))
    ph=2*np.pi*np.cumsum(f)/SR
    s={"sine":np.sin(ph),"sq":np.sign(np.sin(ph))*.5,"saw":2*((ph/(2*np.pi))%1)-1}[kind]
    return s*env(n)
def noise(d,k=1):
    s=rng.standard_normal(int(d*SR))
    if k>1: s=np.convolve(s,np.ones(k)/k,mode="same")
    return s*env(len(s),0.002,0.04)
def chord(t,fs,d,g):
    for f in fs: add(t,tone(f,f,d)*np.exp(-np.arange(int(d*SR))/SR*2.5),g)
# lofi bed with soft keys
beat=60/88
prog=[(220,277,330),(196,247,294),(175,220,262),(196,247,330)]
for b in range(int(13/beat)):
    t=b*beat
    if b%2==0: chord(t,prog[(b//4)%4],beat*2,0.05)
    add(t,tone(55,48,0.22),0.22 if b%2==0 else 0.12)
    add(t+beat/2,noise(0.03),0.03)
# duck music during shock/scream & yell
m=np.ones_like(out)
for a,b in ((3.6,6.3),(10.5,12.0)): m[int(a*SR):int(b*SR)]=0.15
out*=m
# blinks/clock tick in scene A
for k in range(int(3.5/0.5)): add(0.2+k*0.5,tone(1800,1800,0.015),0.04)
# eye twitch boings
for k in range(6): add(2.55+k*0.17,tone(600,900,0.06),0.12)
add(2.6,tone(2000,1400,0.25),0.06)
# shock: hit
add(3.6,tone(880,880,0.6)*np.exp(-np.arange(int(.6*SR))/SR*6),0.35); add(3.6,noise(0.15,4),0.25)
# 99 -> 98 boop down
add(4.1,tone(500,300,0.18,"sq"),0.15)
# error buzz
add(4.6,tone(110,110,0.5,"sq"),0.3)
# scream (vibrato saw formant-ish)
s=tone(260,420,1.5,"saw",vib=0.04)+tone(520,840,1.5,"saw",vib=0.04)*.4
add(4.65,np.convolve(s,np.ones(6)/6,mode="same"),0.22)
# whoosh transition
w=noise(0.45,30)*np.linspace(0,1,int(.45*SR))**2; add(5.95,w,0.6)
# router beeps scene B
for k in range(6): add(6.6+k*0.25,tone(1500,1500,0.05),0.05)
# grandma laughs (short chirps)
for k in range(10): add(6.5+k*0.42,tone(700,560,0.09,"saw"),0.07)
# side-eye slide
add(8.5,tone(300,700,0.35),0.15)
# yell 2
s=tone(240,360,1.4,"saw",vib=0.05)+tone(480,720,1.4,"saw",vib=0.05)*.4
add(10.5,np.convolve(s,np.ones(6)/6,mode="same"),0.22)
# end sting
chord(12.1,(523,659,784),1.0,0.12)
out=out/np.max(np.abs(out))*0.9
w_=wave.open("sfx2.wav","wb"); w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((out*32767).astype(np.int16).tobytes()); w_.close()
