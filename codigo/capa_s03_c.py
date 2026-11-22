# Capa C do S03: Matchy em fúria CONTRA a máquina (conflito percebe-se num relance). Usa a marca fixa do capa.py.
import os, sys, math, subprocess
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
import capa as CP            # aplica a expressão "rage" e a boca "grito"
from capa import esc, W, H
from premium import defs, K
import rig
from rig import character, CHARS, RINGGLOW

def svg():
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',defs(),RINGGLOW]
    o.append('<defs><radialGradient id="bg" cx="700" cy="560" r="1300" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFE9C7"/><stop offset=".35" stop-color="#FF5A2E"/><stop offset="1" stop-color="#2A0A00"/></radialGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    for k in range(24):
        a=k*math.pi/12; a2=a+math.pi/24
        o.append(f'<path d="M700,560 L{700+1800*math.cos(a)},{560+1800*math.sin(a)} L{700+1800*math.cos(a2)},{560+1800*math.sin(a2)}Z" fill="#FFFFFF" opacity=".10"/>')
    # a máquina: ecrã gigante, inclinado, com a cara calma do StickBot e o aviso vermelho
    o.append('<g transform="translate(20,-30) rotate(7 760 560)">')
    o.append(f'<rect x="500" y="270" width="520" height="560" rx="40" fill="#3E4A5C" stroke="{K}" stroke-width="16"/>')
    o.append(f'<rect x="540" y="310" width="440" height="400" rx="26" fill="#14202E" stroke="{K}" stroke-width="10"/>')
    o.append(f'<g transform="translate(760,470) scale(1.05) translate(-760,-470)">{rig.face("stickbot","neutral",760,470,0,"cv")}</g>')
    o.append(f'<rect x="540" y="620" width="440" height="90" fill="#E2232E" stroke="{K}" stroke-width="8"/>'
             f'<text x="760" y="680" text-anchor="middle" font-family="Archivo Black" font-size="40" fill="#FFFFFF">⚠ UNEXPECTED ITEM</text>')
    o.append(f'<rect x="725" y="215" width="70" height="60" rx="16" fill="#FF2D2D" stroke="{K}" stroke-width="9"/><circle cx="760" cy="240" r="110" fill="#FF3B3B" opacity=".3"/>')
    o.append('</g>')
    # Matchy enorme, em fúria, a gritar para a máquina (cabeça virada para a direita)
    C=CHARS["matchy"]; sc=2.05; hx,hy=320,1090; top=hy-C["hyo"]*sc
    rig_old=rig._flame
    rig._flame=lambda x,y,e: f'<g transform="translate({x},{y-118}) scale(1.15) translate({-x},{-(y-118)})">{rig_old(x,y,"angry")}</g>'
    o.append(f'<g transform="rotate(-3 {hx} {hy}) translate({hx},{top}) scale({sc})">{character("matchy","rage","idle",0,0,"grito","cm",False)}</g>')
    rig._flame=rig_old
    # vapor e linhas de fúria
    for (cx_,cy_,r) in ((600,980,46),(660,900,34)):
        o.append(f'<g stroke="{K}" stroke-width="7" fill="#F4F4F4"><circle cx="{cx_-r*.5}" cy="{cy_}" r="{r*.6}"/><circle cx="{cx_+r*.5}" cy="{cy_}" r="{r*.6}"/><circle cx="{cx_}" cy="{cy_-r*.4}" r="{r*.7}"/></g>')
    for k in range(4):
        o.append(f'<path d="M{590+k*14},{1080+k*50} l{90},{-20+k*12}" stroke="{K}" stroke-width="14" stroke-linecap="round"/>')
    # saco vazio no ar, a abanar
    o.append(f'<g transform="translate(850,1130) rotate(16) scale(1.2)">'
             f'<path d="M-70,-20 q-10,-60 20,-80 M70,-20 q10,-60 -20,-80" stroke="#F7F9FB" stroke-width="16" fill="none" stroke-linecap="round"/>'
             f'<path d="M-80,-20 h160 l18,170 q-98,22 -196,0z" fill="#F7F9FB" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>'
             f'<text x="0" y="90" text-anchor="middle" font-family="Archivo Black" font-size="64" fill="#C9D2DD">?!</text></g>')
    o.append(''.join(f'<path d="M{980},{1040+k*46} l60,{-8+k*8}" stroke="{K}" stroke-width="11" stroke-linecap="round"/>' for k in range(3)))
    # faixa escura e texto
    o.append(f'<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></linearGradient></defs><rect x="0" y="1250" width="{W}" height="{H-1250}" fill="url(#fade)"/>')
    o.append(f'<g transform="rotate(-4 540 1480)"><text x="540" y="1530" text-anchor="middle" font-family="Archivo Black" font-size="122" fill="#FFE04A" stroke="{K}" stroke-width="28" paint-order="stroke" stroke-linejoin="round">IT\'S EMPTY!!</text></g>')
    o.append(f'<text x="540" y="1640" text-anchor="middle" font-family="Archivo Black" font-size="62" fill="#FFFFFF" stroke="{K}" stroke-width="14" paint-order="stroke" stroke-linejoin="round">me vs. the self-checkout</text>')
    o.append(f'<g transform="translate(60,290)"><rect x="0" y="0" width="390" height="96" rx="48" fill="#FFFFFF" stroke="{K}" stroke-width="9"/>'
             f'<rect x="26" y="20" width="18" height="56" rx="8" fill="#F2C98E" stroke="{K}" stroke-width="5"/>'
             f'<text x="62" y="68" font-family="Archivo Black" font-size="50" fill="{K}">PALITOONS</text></g>')
    o.append(f'<rect x="14" y="14" width="{W-28}" height="{H-28}" rx="40" fill="none" stroke="{K}" stroke-width="28"/>')
    o.append(f'<rect x="34" y="34" width="{W-68}" height="{H-68}" rx="28" fill="none" stroke="#FFE04A" stroke-width="10"/>')
    o.append('</svg>'); return "".join(o)

out=sys.argv[1]; s=out[:-4]+'.svg'; open(s,'w').write(svg())
subprocess.run(['rsvg-convert','-w',str(W),'-h',str(H),s,'-o',out],check=True); os.remove(s); print(out)
