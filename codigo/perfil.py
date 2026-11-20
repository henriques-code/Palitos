# Palitoons — foto de perfil 800x800 (YouTube, Instagram, TikTok), com o Matchy da Bíblia v1 (rig).
# As 3 plataformas recortam em círculo: tudo o que importa fica dentro do círculo central (raio ~360).
# Uso: python3 perfil.py saida.png [expressão]   (por omissão: angry)
import os, sys, math, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from premium import defs, K
from rig import character, RINGGLOW

W = H = 800

def perfil_svg(expr="angry"):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', defs(), RINGGLOW]
    o.append('<defs><radialGradient id="pf" cx="400" cy="420" r="560" gradientUnits="userSpaceOnUse">'
             '<stop offset="0" stop-color="#FFF6D6"/><stop offset=".55" stop-color="#FFD23F"/><stop offset="1" stop-color="#F2A21E"/></radialGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#pf)"/>')
    for k in range(20):   # raios de banda desenhada
        a = k * math.pi / 10; a2 = a + math.pi / 20
        o.append(f'<path d="M400,420 L{400+900*math.cos(a)},{420+900*math.sin(a)} L{400+900*math.cos(a2)},{420+900*math.sin(a2)}Z" fill="#FFFFFF" opacity=".22"/>')
    # Matchy: cabeça grande no centro, ombros em baixo (cabeça em top+150, ry=125, chama por cima)
    sc = 1.45; top = 545 - 150 * sc
    o.append(f'<g transform="translate(400,{top}) scale({sc})">{character("matchy", expr, "idle", 0, 0, 0.0, "pf")}</g>')
    o.append('</svg>')
    return "".join(o)

def perfil(out, expr="angry"):
    svg = out.rsplit(".", 1)[0] + ".svg"
    open(svg, "w", encoding="utf-8").write(perfil_svg(expr))
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), "-o", out, svg], check=True)
    os.remove(svg)

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    perfil(a[0] if a else "perfil.png", a[1] if len(a) > 1 else "angry")
