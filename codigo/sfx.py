import numpy as np, wave
SR=44100; D=10.0; out=np.zeros(int(SR*D))
def add(t,sig,g=1.0):
    i=int(t*SR); n=min(len(sig),len(out)-i); out[i:i+n]+=sig[:n]*g
def env(n,a=0.005,r=0.05):
    e=np.ones(n); na=min(int(a*SR),n//3); nr=min(int(r*SR),n//2)
    e[:na]=np.linspace(0,1,na); e[-nr:]=np.linspace(1,0,nr); return e
def tone(f0,f1,dur,kind="sine"):
    n=int(dur*SR); f=np.linspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/SR
    s=np.sin(ph) if kind=="sine" else np.sign(np.sin(ph))*0.6
    return s*env(n)
def noise(dur,lp=1.0):
    n=int(dur*SR); s=np.random.randn(n)
    if lp<1: 
        k=int(1/lp); s=np.convolve(s,np.ones(k)/k,mode="same")
    return s*env(n,0.002,0.03)
# lofi bed: soft bass + hats, ducked during freezes
bpm=100; beat=60/bpm
for b in range(int(D/beat)):
    t=b*beat
    add(t,tone(55 if b%4<2 else 65,50,0.25),0.25)
    add(t+beat/2,noise(0.04,1),0.05)
mask=np.ones_like(out)
for a,bb in ((1.45,3.9),):
    mask[int(a*SR):int(bb*SR)]=0.0
out*=mask
# squeaks during runs
for t0 in (0,4.6,6.6):
    for k in range(5): add(t0+k*0.16,tone(2400,3200,0.05),0.12)
    add(t0+0.95,tone(300,900,0.18),0.25)   # jump whoosh
# freeze: hard silence then spinner whirr
for k in range(int((3.9-1.6)/0.08)): add(1.6+k*0.08,tone(900,900,0.02),0.05)
# rubber band zzzt
for t0 in (3.9,6.05):
    add(t0,tone(120,60,0.28,"sq")*(0.6+0.4*np.sign(np.sin(np.arange(int(.28*SR))*2*np.pi*30/SR))),0.35)
    add(t0+0.25,tone(1500,400,0.08),0.2)
# teleport pop + dangling creak + cricket
add(7.7,tone(1200,200,0.12),0.5); add(7.72,noise(0.08,0.3),0.4)
for k in range(3): add(8.6+k*0.35,tone(4200,4200,0.06),0.08)
out=out/np.max(np.abs(out))*0.85
pcm=(out*32767).astype(np.int16)
w=wave.open("sfx.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
