# Palitoons — molde de capa (thumbnail) para Shorts / TikTok / Reels. 1080x1920.
# Marca fixa (moldura, cores, fonte, logótipo no mesmo canto) + conteúdo variável (personagem, expressão, 2–4 palavras).
# Zona segura: o essencial fica entre y=260 e y=1660 (recorte 3:4 das grelhas do Instagram/TikTok) e fora das margens laterais.
# Uso: python3 capa.py saida.png <personagem> <expressão> "TEXTO GRANDE" ["texto pequeno"] [--glint]
import os, sys, math, subprocess
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from premium import defs, K
import rig
from rig import character, CHARS, RINGGLOW
import rig2  # expressões sleep/determined

W,H=1080,1920
COR={"matchy":"#E3402F","olive":"#7FA03A","grandpa":"#E0A458","gus":"#B7C25A","stickbot":"#5A7BD6","lagzilla":"#7B4FC9","lexi":"#FF7EB6"}

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('"','&quot;')

def capa_svg(who,expr,big,small=None,glint=False):
    col=COR[who]; o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW]
    o.append(f'<defs><radialGradient id="bg" cx="540" cy="900" r="1100" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFF4D6"/><stop offset=".45" stop-color="{col}"/><stop offset="1" stop-color="#1E1A18"/></radialGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    # raios de banda desenhada atrás da personagem
    for k in range(24):
        a=k*math.pi/12; a2=a+math.pi/24
        o.append(f'<path d="M540,900 L{540+1600*math.cos(a)},{900+1600*math.sin(a)} L{540+1600*math.cos(a2)},{900+1600*math.sin(a2)}Z" fill="#FFFFFF" opacity=".10"/>')
    # personagem em grande (cabeça e ombros)
    C=CHARS[who]; sc=2.55; hy=C["hyo"]; top=900-hy*sc
    o.append(f'<g transform="translate(540,{top}) scale({sc})">{character(who,expr,"idle",0,0,0.0,"capa"+who,False)}</g>')
    if glint:
        gx,gy=540-C["eye"][0]*sc if C.get("eye") else 470, 900+(C["eye"][1] if C.get("eye") else 0)*sc
        o.append(f'<g transform="translate({gx},{gy}) scale(1.6) rotate(15)"><path d="M0,-70 L12,-12 L70,0 L12,12 L0,70 L-12,12 L-70,0 L-12,-12Z" fill="#FFFFFF" stroke="{K}" stroke-width="5"/></g>')
    # faixa escura inferior para o texto ler bem
    o.append(f'<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></linearGradient></defs><rect x="0" y="1150" width="{W}" height="{H-1150}" fill="url(#fade)"/>')
    # TEXTO GRANDE (2–4 palavras), contorno grosso, ligeiramente inclinado
    fs=int(min(230,880/(0.78*max(1,len(big)))))
    o.append(f'<g transform="rotate(-4 540 1440)"><text x="540" y="1500" text-anchor="middle" font-family="Archivo Black" font-size="{fs}" fill="#FFE04A" stroke="{K}" stroke-width="26" paint-order="stroke" stroke-linejoin="round">{esc(big)}</text></g>')
    if small:
        o.append(f'<text x="540" y="1615" text-anchor="middle" font-family="Archivo Black" font-size="62" fill="#FFFFFF" stroke="{K}" stroke-width="14" paint-order="stroke" stroke-linejoin="round">{esc(small)}</text>')
    # marca fixa: logótipo no canto superior esquerdo (dentro da zona segura)
    o.append(f'<g transform="translate(60,290)"><rect x="0" y="0" width="390" height="96" rx="48" fill="#FFFFFF" stroke="{K}" stroke-width="9"/>'
             f'<rect x="26" y="20" width="18" height="56" rx="8" fill="#F2C98E" stroke="{K}" stroke-width="5"/>'
             f'<text x="62" y="68" font-family="Archivo Black" font-size="50" fill="{K}">PALITOONS</text></g>')
    # moldura fixa
    o.append(f'<rect x="14" y="14" width="{W-28}" height="{H-28}" rx="40" fill="none" stroke="{K}" stroke-width="28"/>')
    o.append(f'<rect x="34" y="34" width="{W-68}" height="{H-68}" rx="28" fill="none" stroke="#FFE04A" stroke-width="10"/>')
    o.append('</svg>'); return "".join(o)

def capa(out,who,expr,big,small=None,glint=False):
    svg=out[:-4]+'.svg'; open(svg,'w').write(capa_svg(who,expr,big,small,glint))
    subprocess.run(['rsvg-convert','-w',str(W),'-h',str(H),svg,'-o',out],check=True); os.remove(svg); return out

if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--')]
    capa(a[0],a[1],a[2],a[3],a[4] if len(a)>4 else None,'--glint' in sys.argv)
    print(a[0])
