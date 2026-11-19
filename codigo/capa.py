# Palitoons — molde de capa (thumbnail) para Shorts / TikTok / Reels. 1080x1920.
# Marca fixa (moldura, cores, fonte, logótipo no mesmo canto) + conteúdo variável (personagem, expressão, 2–4 palavras).
# Zona segura: o essencial fica entre y=260 e y=1660 (recorte 3:4 das grelhas do Instagram/TikTok) e fora das margens laterais.
# Uso: python3 capa.py saida.png <personagem> <expressão> "TEXTO GRANDE" ["texto pequeno"] [--glint] [--grito] [--raiva]
import os, sys, math, subprocess
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from premium import defs, K
import rig
from rig import character, CHARS, RINGGLOW
import rig2  # expressões sleep/determined
# expressão extra só para capas: fúria máxima (olhos arregalados, pupilas pequenas, sobrancelhas a pique)
rig.E["rage"]=dict(open=1.1,lid=0.18,pup=(0,2),ps=0.5,brow=(34,-20),mouth="grit",fx=["vein"])
_orig_mouth=rig._mouth
def _mouth_capa(mx,my,kind,m=0.0,sc=1.0,inner="#3A1A16"):
    if m!="grito": return _orig_mouth(mx,my,kind,m,sc,inner)
    s=sc   # boca a gritar: larga, com dentes em cima e em baixo e língua
    return (f'<path d="M{mx-62*s},{my-14*s} Q{mx},{my-30*s} {mx+62*s},{my-14*s} L{mx+46*s},{my+62*s} Q{mx},{my+78*s} {mx-46*s},{my+62*s}Z" fill="{inner}" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M{mx-52*s},{my-12*s} Q{mx},{my-26*s} {mx+52*s},{my-12*s} L{mx+50*s},{my+2*s} Q{mx},{my-10*s} {mx-50*s},{my+2*s}Z" fill="#fff"/>'
            f'<path d="M{mx-38*s},{my+58*s} Q{mx},{my+70*s} {mx+38*s},{my+58*s} L{mx+36*s},{my+48*s} Q{mx},{my+58*s} {mx-36*s},{my+48*s}Z" fill="#fff"/>'
            f'<ellipse cx="{mx}" cy="{my+40*s}" rx="{26*s}" ry="{10*s}" fill="#E0566A"/>')
rig._mouth=_mouth_capa
_orig_flame=rig._flame
rig._flame=lambda hx,hy,e: _orig_flame(hx,hy,"angry" if e=="rage" else e)   # chama no máximo na fúria

W,H=1080,1920
COR={"matchy":"#E3402F","olive":"#7FA03A","grandpa":"#E0A458","gus":"#B7C25A","stickbot":"#5A7BD6","lagzilla":"#7B4FC9","lexi":"#FF7EB6"}

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('"','&quot;')

def capa_svg(who,expr,big,small=None,glint=False,grito=False,raiva=False):
    col=COR[who]; o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW]
    o.append(f'<defs><radialGradient id="bg" cx="540" cy="900" r="1100" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFF4D6"/><stop offset=".45" stop-color="{col}"/><stop offset="1" stop-color="#1E1A18"/></radialGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    # raios de banda desenhada atrás da personagem
    for k in range(24):
        a=k*math.pi/12; a2=a+math.pi/24
        o.append(f'<path d="M540,900 L{540+1600*math.cos(a)},{900+1600*math.sin(a)} L{540+1600*math.cos(a2)},{900+1600*math.sin(a2)}Z" fill="#FFFFFF" opacity=".10"/>')
    # personagem em grande (cabeça e ombros)
    C=CHARS[who]; sc=2.55; hy=C["hyo"]; top=900-hy*sc
    hcy=900
    if raiva:   # vapor a sair dos lados da cabeça e linhas de tremer
        for sd in (-1,1):
            bx=540+sd*(C["rx"]*sc+40)
            for (dx,dy,r) in ((0,-30,52),(sd*70,-120,62),(sd*150,-230,48)):
                cx_,cy_=bx+dx,hcy+dy
                o.append(f'<g stroke="{K}" stroke-width="8" fill="#F4F4F4"><circle cx="{cx_-r*.5}" cy="{cy_+r*.15}" r="{r*.6}"/><circle cx="{cx_+r*.5}" cy="{cy_+r*.15}" r="{r*.6}"/><circle cx="{cx_}" cy="{cy_-r*.25}" r="{r*.7}"/></g>'
                         f'<g fill="#F4F4F4"><circle cx="{cx_-r*.5}" cy="{cy_+r*.15}" r="{r*.6-4}"/><circle cx="{cx_+r*.5}" cy="{cy_+r*.15}" r="{r*.6-4}"/><circle cx="{cx_}" cy="{cy_-r*.25}" r="{r*.7-4}"/></g>')
            for k in range(3):
                y=hcy-60+k*70; o.append(f'<path d="M{540+sd*(C["rx"]*sc+20)},{y} l{sd*70},{-18+k*18}" stroke="{K}" stroke-width="12" stroke-linecap="round"/>')
    tilt=-4 if raiva else 0
    o.append(f'<g transform="rotate({tilt} 540 {hcy}) translate(540,{top}) scale({sc})">{character(who,expr,"idle",0,0,"grito" if grito else 0.0,"capa"+who,False)}</g>')
    if raiva:   # veias extra na testa
        for vx,vy,r in ((540-C["rx"]*sc*0.55,hcy-C["ry"]*sc*0.62,1.5),(540+C["rx"]*sc*0.15,hcy-C["ry"]*sc*0.78,1.1)):
            o.append(f'<g transform="translate({vx},{vy}) scale({r})"><path d="M-14,-4 q8,6 0,14 M14,-4 q-8,6 0,14 M-4,-16 q6,8 14,0 M-4,18 q6,-8 14,0" stroke="#E2232E" stroke-width="7" fill="none" stroke-linecap="round"/></g>')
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

def capa(out,who,expr,big,small=None,glint=False,grito=False,raiva=False):
    svg=out[:-4]+'.svg'; open(svg,'w').write(capa_svg(who,expr,big,small,glint,grito,raiva))
    subprocess.run(['rsvg-convert','-w',str(W),'-h',str(H),svg,'-o',out],check=True); os.remove(svg); return out

if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--')]
    capa(a[0],a[1],a[2],a[3],a[4] if len(a)>4 else None,'--glint' in sys.argv,'--grito' in sys.argv,'--raiva' in sys.argv)
    print(a[0])
