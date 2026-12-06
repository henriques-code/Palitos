# Palitoons — sons novos do Episódio 6 (sintetizados em código; direitos 100% do Palitoons).
# Uso: python3 sintetizar_ep06.py <pasta_cartoon>
import sys, os, numpy as np, wave
SR = 44100
OUT = sys.argv[1] if len(sys.argv) > 1 else "cartoon"; os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(66)
def save(name, s):
    p = np.max(np.abs(s)) or 1; s = s / p * 0.708          # pico −3 dBFS
    with wave.open(os.path.join(OUT, name + ".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s * 32767).astype(np.int16).tobytes())
def lp(x, k): return np.convolve(x, np.ones(k) / k, mode="same")
def fade(n, a=0.01, r=0.06):
    e = np.ones(n); na, nr = int(a * SR), int(r * SR); e[:na] = np.linspace(0, 1, na); e[-nr:] = np.linspace(1, 0, nr); return e
# sirene de bombeiros (duas notas, 1,2 s)
n = int(1.2 * SR); t = np.arange(n) / SR
f = 700 + 420 * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 1.6 * t)))
ph = 2 * np.pi * np.cumsum(f) / SR
save("sirene_bombeiros", (np.sin(ph) + 0.35 * np.sin(2 * ph)) * fade(n, 0.02, 0.1))
# fogueira a crepitar (1,6 s): ruído de fundo + estalidos
n = int(1.6 * SR); base = lp(rng.standard_normal(n), 25) * 0.25; s = base.copy()
for _ in range(34):
    i = rng.integers(0, n - 800); L = rng.integers(60, 400); k = rng.uniform(15, 50)
    s[i:i + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / SR * 900 * k / 30) * rng.uniform(0.4, 1.0)
save("fogueira_crepitar", s * fade(n, 0.05, 0.15))
# pássaros a fugir (1,1 s): chilreios rápidos
n = int(1.1 * SR); s = np.zeros(n)
for c in range(7):
    i = int(c * 0.13 * SR) + rng.integers(0, 800); d = int(0.09 * SR); tt = np.arange(d) / SR
    f0 = rng.uniform(2800, 4200); b = np.sin(2 * np.pi * np.cumsum(f0 + 1500 * tt / 0.09 * (1 if c % 2 else -1)) / SR) * np.hanning(d)
    s[i:i + d] += b[:n - i]
save("passaros_fuga", s)
# jato de água / mangueira (1,2 s)
n = int(1.2 * SR); e = np.minimum(1, np.arange(n) / (0.08 * SR)) * np.linspace(1, 0.6, n)
w = (lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 40)) * e
save("agua_jato", w * (0.8 + 0.2 * np.sin(2 * np.pi * 14 * np.arange(n) / SR)))
# apito de bombeiro/pole slide metálico (0,5 s): escorregar a descer
n = int(0.5 * SR); tt = np.arange(n) / SR
save("varao_escorregar", (np.sin(2 * np.pi * np.cumsum(1500 - 900 * tt / 0.5) / SR) * 0.5 + lp(rng.standard_normal(n), 4) * 0.3) * fade(n, 0.01, 0.08))
