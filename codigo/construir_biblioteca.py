# Palitoons — constrói a biblioteca de sons com registo de licenças.
# Uso: python3 construir_biblioteca.py <pasta_raw_kenney> <pasta_cartoon_sintetizada> <saida>
import sys, os, csv, subprocess, re, shutil
RAW, CART, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)

PACKS = {
    "kenney-impact-sounds-for-godot": ("Kenney — Impact Sounds", "https://kenney.nl/assets/impact-sounds"),
    "kenney-rpg-audio-for-godot":     ("Kenney — RPG Audio", "https://kenney.nl/assets/rpg-audio"),
    "kenney-interface-sounds":        ("Kenney — Interface Sounds", "https://kenney.nl/assets/interface-sounds"),
    "kenney-ui-audio":                ("Kenney — UI Audio", "https://kenney.nl/assets/ui-audio"),
}
REGRAS = [  # (regex sobre o nome, categoria)
    (r"door|creak|latch", "portas"),
    (r"glass", "vidros"),
    (r"footstep", "passos"),
    (r"punch|soft", "impactos_pancadas"),
    (r"impact_(wood|plank)", "impactos_madeira"),
    (r"impact_(metal|tin|plate|bell|mining)|metal_pot|metal_click", "impactos_metal"),
    (r"impact_generic|^drop", "impactos_quedas"),
    (r"book|cloth|belt|handle|knife|chop|scratch|leather", "objetos"),
    (r"confirmation|error|question|select|switch|toggle|tick|rollover|scroll|maximize|minimize|glitch|mouse|click|back|close|open|bong|pluck", "telemovel_interface"),
]
def categoria(nome):
    for rx, c in REGRAS:
        if re.search(rx, nome): return c
    return "outros"

def ffmpeg(src, dst):
    # WAV 44,1 kHz 16-bit mono, pico normalizado a −3 dBFS (o volume final é acertado no master a −14 LUFS)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "44100", "-af",
                    "loudnorm=I=-16:TP=-3:LRA=11", "-c:a", "pcm_s16le", dst], check=True)

rows = []
for pack, (fonte, url) in PACKS.items():
    for root, _, files in os.walk(os.path.join(RAW, pack)):
        for f in sorted(files):
            if not f.endswith((".ogg", ".wav")): continue
            base = os.path.splitext(f)[0].lower()
            cat = categoria(base)
            d = os.path.join(OUT, cat); os.makedirs(d, exist_ok=True)
            dst = os.path.join(d, f"{base}.wav")
            if os.path.exists(dst): dst = os.path.join(d, f"{base}_{pack.split('-')[1]}.wav")
            ffmpeg(os.path.join(root, f), dst)
            rows.append([os.path.relpath(dst, OUT).replace("\\", "/"), cat, fonte, "Kenney (kenney.nl)", "CC0 1.0", url, "Não", f])
d = os.path.join(OUT, "cartoon"); os.makedirs(d, exist_ok=True)
for f in sorted(os.listdir(CART)):
    shutil.copy(os.path.join(CART, f), os.path.join(d, f))
    rows.append([f"cartoon/{f}", "cartoon", "Sintetizado em código (sintetizar_cartoon.py)", "Palitoons", "Próprio (todos os direitos)", "—", "Não", f])

with open(os.path.join(OUT, "sons_licencas.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["ficheiro", "categoria", "fonte", "autor", "licenca", "url_fonte", "atribuicao_obrigatoria", "nome_original"])
    w.writerows(rows)
print(len(rows), "sons")
from collections import Counter; print(Counter(r[1] for r in rows))
