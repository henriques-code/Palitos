# Palitoons — sons de desenho animado sintetizados em código (direitos 100% do Palitoons).
# Uso: python3 sintetizar_cartoon.py <pasta_saida>
import sys, os, numpy as np, wave
SR = 44100
OUT = sys.argv[1] if len(sys.argv) > 1 else "cartoon"; os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)

def env(n, a=0.005, r=0.05):
    e = np.ones(n); na = min(int(a*SR), n//3); nr = min(int(r*SR), n//2)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] = np.linspace(1, 0, nr)
    return e

def sweep(f0, f1, d, kind="sine", curve="lin", vib=0.0, vibf=6):
    n = int(d*SR); t = np.arange(n)/SR
    f = np.geomspace(f0, f1, n) if curve == "exp" else np.linspace(f0, f1, n)
    f = f*(1+vib*np.sin(2*np.pi*vibf*t))
    ph = 2*np.pi*np.cumsum(f)/SR
    s = {"sine": np.sin(ph), "sq": np.sign(np.sin(ph))*.6, "tri": 2/np.pi*np.arcsin(np.sin(ph)),
         "saw": 2*((ph/(2*np.pi)) % 1)-1}[kind]
    return s

def noise(d, lp=1):
    s = rng.standard_normal(int(d*SR))
    if lp > 1: s = np.convolve(s, np.ones(lp)/lp, mode="same")
    return s

def dec(n, k): return np.exp(-np.arange(n)/SR*k)

def save(name, s, gain=1.0):
    s = s*gain; p = np.max(np.abs(s)) or 1; s = s/p*0.708  # pico −3 dBFS
    with wave.open(os.path.join(OUT, name+".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((s*32767).astype(np.int16).tobytes())

def cat(*xs): return np.concatenate(xs)

# 1 boing (mola)
n = int(0.7*SR); t = np.arange(n)/SR
save("boing", np.sin(2*np.pi*np.cumsum(180+120*np.sin(2*np.pi*9*t)*np.exp(-t*3))/SR)*dec(n, 4.5))
# 2-3 apito (slide whistle)
save("apito_sobe", sweep(500, 1900, 0.55, vib=0.012)*env(int(0.55*SR), 0.02, 0.08))
save("apito_desce", sweep(1900, 350, 0.7, vib=0.012)*env(int(0.7*SR), 0.02, 0.1))
# 4-5 whoosh (rápido / lento)
for nm, d in (("whoosh_rapido", 0.35), ("whoosh_lento", 0.8)):
    m = int(d*SR); e = np.sin(np.linspace(0, np.pi, m))**2
    s = noise(d, 6)*e; s2 = noise(d, 18)*e
    save(nm, s*0.6+s2*0.8)
# 6 pop
m = int(0.09*SR); save("pop", sweep(900, 180, 0.09, curve="exp")*dec(m, 40) + noise(0.09, 3)*dec(m, 90)*0.3)
# 7 bonk (pancada na cabeça)
m = int(0.5*SR); save("bonk", (sweep(420, 300, 0.5)*0.8 + sweep(1260, 900, 0.5)*0.3)*dec(m, 9) + noise(0.5, 4)*dec(m, 60)*0.5)
# 8 splat
m = int(0.4*SR); save("splat", noise(0.4, 10)*dec(m, 12) + sweep(200, 60, 0.4)*dec(m, 15)*0.6)
# 9 zip / fugir a correr
save("zip", sweep(300, 2400, 0.25, kind="saw", curve="exp")*env(int(0.25*SR), 0.005, 0.05)*0.5)
# 10 brilho mágico (sparkle)
s = np.zeros(int(0.9*SR))
for k, f in enumerate((1568, 1976, 2349, 2637, 3136, 3520)):
    i = int(k*0.09*SR); b = sweep(f, f, 0.35)*dec(int(0.35*SR), 9); s[i:i+len(b)] += b[:len(s)-i]
save("brilho", s)
# 11 tique-taque (5 s)
s = np.zeros(int(5*SR))
for k in range(10):
    f = 2200 if k % 2 == 0 else 1700; b = sweep(f, f, 0.03)*dec(int(0.03*SR), 120); i = int(k*0.5*SR); s[i:i+len(b)] += b
save("tique_taque", s)
# 12 grilos (silêncio constrangedor, 3 s)
s = np.zeros(int(3*SR))
for c in range(0, 3*SR - SR//4, int(0.45*SR)):
    for k in range(3):
        b = sweep(4200, 4200, 0.04)*env(int(0.04*SR), 0.005, 0.01); i = c+int(k*0.06*SR); s[i:i+len(b)] += b
save("grilos", s)
# 13 queda (assobio a descer + pancada)
save("queda", cat(sweep(1500, 300, 0.8, vib=0.01)*0.6, (noise(0.3, 6)*dec(int(0.3*SR), 18)+sweep(90, 50, 0.3)*dec(int(0.3*SR), 10))))
# 14 escorregar
save("escorregar", sweep(300, 900, 0.18, kind="tri")*0.7 + noise(0.18, 3)*0.15)
# 15 gulp (engolir em seco)
m = int(0.3*SR); save("gulp", cat(np.zeros(int(0.03*SR)), sweep(320, 140, 0.15, curve="exp")*dec(int(0.15*SR), 18), sweep(200, 90, 0.12)*dec(int(0.12*SR), 25)))
# 16 bufa cartoon (trompete abafado, nunca nojento)
m = int(0.6*SR); t = np.arange(m)/SR
base = sweep(110, 75, 0.6, kind="saw", vib=0.08, vibf=28)
save("bufa_cartoon", np.convolve(base, np.ones(12)/12, "same")*env(m, 0.02, 0.15))
# 17 batida de bateria (rimshot de piada)
k = cat(sweep(160, 50, 0.12)*dec(int(0.12*SR), 25), np.zeros(int(0.12*SR)))
sn = noise(0.2, 2)*dec(int(0.2*SR), 25); cy = noise(0.9, 1)*dec(int(0.9*SR), 4)*0.4
s = np.zeros(int(1.3*SR)); s[:len(k)] += k; i = int(0.18*SR); s[i:i+len(sn)] += sn; i = int(0.4*SR); s[i:i+len(cy)] += cy
save("ba_dum_tss", s)
# 18 risco de disco (record scratch)
save("risco_disco", sweep(1200, 200, 0.12, kind="saw")*0.4 + noise(0.12, 2)*0.5 + 0)
# 19 buzina cartoon
save("buzina", (sweep(440, 440, 0.25, kind="sq")+sweep(554, 554, 0.25, kind="sq"))*env(int(0.25*SR), 0.01, 0.04))
# 20 chama a acender (Fósforo)
m = int(0.6*SR); e = np.minimum(1, np.arange(m)/(0.05*SR))*dec(m, 3)
save("chama_acende", noise(0.6, 4)*e + noise(0.6, 25)*e*1.5)
# 21 chama a apagar com fumo (Fósforo envergonhado)
m = int(0.8*SR); save("chama_apaga", noise(0.8, 3)*np.linspace(1, 0, m)**2*0.6 + sweep(600, 150, 0.8)*dec(m, 5)*0.15)
# 22 notificação de telemóvel
save("notificacao", cat(sweep(1319, 1319, 0.09)*dec(int(0.09*SR), 20), sweep(1976, 1976, 0.25)*dec(int(0.25*SR), 10)))
# 23 micro-ondas bip
b = sweep(2000, 2000, 0.18, kind="sq")*env(int(0.18*SR), 0.002, 0.01); g = np.zeros(int(0.15*SR))
save("microondas_bip", cat(b, g, b, g, b), 0.6)
# 24 surpresa (dun-dun-DUN)
save("surpresa", cat(sweep(196, 196, 0.25, kind="saw")*env(int(0.25*SR)), sweep(185, 185, 0.25, kind="saw")*env(int(0.25*SR)), sweep(147, 147, 0.9, kind="saw")*dec(int(0.9*SR), 2)))
print("ok", len(os.listdir(OUT)))
