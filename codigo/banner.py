# Palitoons — banner do canal YouTube, 2560x1440, feito com as personagens da Bíblia v1 (rig) e a rua de Stickville (cenarios).
# Zonas do YouTube: TV vê tudo; computador vê a faixa y=508–931 em toda a largura; telemóvel vê só 1546x423 ao centro (x 507–2053).
# Telemóvel: título + as 7 caras. Computador: + frases dos lados. TV: + rua completa.
# Uso: python3 banner.py saida.png [--guias]
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from premium import defs, K
from rig import character, RINGGLOW
from cenarios import fundo, frente

W, H = 2560, 1440
SZ = (507, 508, 2053, 931)          # zona segura (telemóvel)
S_RUA, TX_RUA, TY_RUA = 4 / 3, 560, -780   # rua 1920 de largura -> 2560
SC = 0.75                          # escala das personagens
HEAD_Y = 815                       # centro das cabeças (dentro da zona segura)
ELENCO = [  # da esquerda para a direita: (personagem, expressão, pose)
    ("grandpa", "happy", "idle"), ("lagzilla", "neutral", "idle"), ("olive", "suspicious", "crossed"),
    ("matchy", "angry", "idle"), ("stickbot", "happy", "wave"), ("lexi", "happy", "idle"), ("gus", "sick", "idle")]
HYO = {"matchy": 150, "olive": 170}

def esc(s): return s.replace("&", "&amp;")

def texto(x, y, s, size, fill="#FFFFFF", stroke=K, sw=14, anchor="middle", font="Archivo Black"):
    s = esc(s)
    return (f'<text x="{x+6}" y="{y+8}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" fill="{K}" opacity=".35">{s}</text>'
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round">{s}</text>'
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" fill="{fill}">{s}</text>')

def pill(cx, cy, w, h, fill, linhas, cor_txt, size):
    o = f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{h/2 if len(linhas)==1 else 34}" fill="{fill}" stroke="{K}" stroke-width="9"/>'
    n = len(linhas); y0 = cy - (n - 1) * size * 0.62 + size * 0.36
    for i, l in enumerate(linhas):
        o += f'<text x="{cx}" y="{y0 + i*size*1.24}" text-anchor="middle" font-family="Archivo Black" font-size="{size}" fill="{cor_txt}">{esc(l)}</text>'
    return o

def banner_svg(guias=False):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', defs(), RINGGLOW]
    rua = fundo("rua", noite=0.0, dx=0, uid="bn")   # sem o caixote do lixo do primeiro plano
    o.append(f'<g transform="translate({TX_RUA},{TY_RUA}) scale({S_RUA})">{rua}</g>')
    # véu suave na faixa central para destacar caras e título
    o.append(f'<defs><linearGradient id="veu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6E0" stop-opacity="0"/>'
             f'<stop offset=".35" stop-color="#FFF6E0" stop-opacity=".55"/><stop offset=".75" stop-color="#FFF6E0" stop-opacity=".35"/><stop offset="1" stop-color="#FFF6E0" stop-opacity="0"/></linearGradient></defs>'
             f'<rect x="0" y="470" width="{W}" height="520" fill="url(#veu)"/>')
    # personagens (sombra no chão + rig)
    n = len(ELENCO); passo = 208; x0 = W / 2 - passo * (n - 1) / 2
    for i, (c, e, p) in enumerate(ELENCO):
        cx = x0 + i * passo; top = HEAD_Y - HYO.get(c, 160) * SC
        feet = top + 547 * SC
        o.append(f'<ellipse cx="{cx}" cy="{feet+6}" rx="{90*SC*1.4}" ry="16" fill="#00000030"/>')
        o.append(f'<g transform="translate({cx},{top}) scale({SC})">{character(c, e, p, 0, 0, 0.0, f"bn{c}")}</g>')
    # título (telemóvel)
    o.append(texto(W/2, 625, "PALITOONS", 132, fill="#FFFFFF", sw=22))
    # frases dos lados (computador e TV)
    o.append(pill(260, 650, 420, 190, "#FFD23F", ["ANIMATED", "COMEDY", "UNIVERSE"], K, 46))
    o.append(pill(2300, 650, 420, 190, "#E3402F", ["NEW SHORTS", "EVERY WEEK"], "#FFFFFF", 46))
    o.append(pill(2300, 800, 400, 76, "#FFFFFF", ["@PalitoonsTV"], K, 40))
    o.append(pill(260, 800, 400, 76, "#FFFFFF", ["STICKVILLE"], K, 40))
    if guias:
        x1, y1, x2, y2 = SZ
        o.append(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" fill="none" stroke="#00E5FF" stroke-width="6" stroke-dasharray="24 14"/>'
                 f'<rect x="0" y="{y1}" width="{W}" height="{y2-y1}" fill="none" stroke="#FF00AA" stroke-width="4" stroke-dasharray="10 10"/>')
    o.append('</svg>')
    return "".join(o)

def banner(out, guias=False):
    svg = out.rsplit(".", 1)[0] + ".svg"
    open(svg, "w", encoding="utf-8").write(banner_svg(guias))
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), "-o", out, svg], check=True)
    os.remove(svg)

if __name__ == "__main__":
    banner(sys.argv[1] if len(sys.argv) > 1 else "banner.png", "--guias" in sys.argv)
