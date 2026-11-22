# Palitoons — biblioteca de cenários 2D (Stickville). 1080x1920, margem de -420 a 1500 para planos divididos e câmara.
# Uso:
#   from cenarios import fundo, frente, CENARIOS, CHAO
#   svg = fundo("cozinha", noite=0.0, dx=0, uid="c1") + <personagem> + frente("cozinha", dx=0)
# - noite: 0 = dia, 1 = noite (janelas, luz, candeeiros acesos).
# - dx: deslocação da câmara em px (paralaxe: o fundo mexe menos do que a frente).
# - CHAO: y onde os pés das personagens assentam a scale 1.35 com top=760 (padrão dos episódios).
# Estilo igual ao S02: contorno K, traço 8–10, cores chapadas, sem gradientes fortes nem 3D.
import math
try:
    from premium import K
except Exception:
    K = "#1E1A18"

W, H = 1080, 1920
CHAO = 1500
X0, XW = -420, W + 840

def _mix(c1, c2, k):
    a = [int(c1[i:i+2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{int(a[j]+(b[j]-a[j])*k):02X}' for j in range(3))

def _g(dx, k, body):
    """Camada de paralaxe: k=0.3 fundo distante, 1.0 plano das personagens, 1.3 primeiro plano."""
    return f'<g transform="translate({-dx*k:.1f},0)">{body}</g>'

def _wall(col, stripe=True):
    o = [f'<rect x="{X0}" width="{XW}" height="{H}" fill="{col}"/>']
    if stripe: o.append(''.join(f'<rect x="{x}" y="0" width="54" height="{H}" fill="#00000010"/>' for x in range(-432, W+432, 108)))
    return ''.join(o)

def _floor(col, line=True, y=1380, boards=True):
    o = [f'<rect x="{X0}" y="{y}" width="{XW}" height="{H-y}" fill="{col}"/>',
         f'<path d="M{X0},{y} H{X0+XW}" stroke="{K}" stroke-width="10"/>']
    if boards:
        o.append(''.join(f'<path d="M{x},{y} L{x+(x-540)*0.6},{H}" stroke="#00000022" stroke-width="5"/>' for x in range(-360, 1440, 150)))
    return ''.join(o)

def _window(x, y, w, h, noite, uid, cortina="#E8C35A"):
    top = _mix("#8FD3FF", "#0B1030", noite); bot = _mix("#D8F1FF", "#1C2458", noite)
    o = [f'<defs><linearGradient id="w{uid}{x}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="url(#w{uid}{x})" stroke="{K}" stroke-width="10"/>']
    if noite < 0.5:
        o.append(f'<ellipse cx="{x+w*0.3}" cy="{y+h*0.3}" rx="{w*0.18}" ry="{h*0.07}" fill="#FFFFFF" opacity=".85"/>')
    else:
        o.append(f'<circle cx="{x+w*0.7}" cy="{y+h*0.28}" r="{w*0.11}" fill="#FFF6C8"/><circle cx="{x+w*0.74}" cy="{y+h*0.25}" r="{w*0.1}" fill="{top}"/>')
        o.append(''.join(f'<circle cx="{x+w*a}" cy="{y+h*b}" r="4" fill="#FFF6C8"/>' for a, b in ((.2,.2),(.35,.45),(.15,.6),(.5,.15))))
    o.append(f'<path d="M{x+w/2},{y} v{h} M{x},{y+h/2} h{w}" stroke="{K}" stroke-width="8"/>')
    o.append(f'<path d="M{x-30},{y-20} q{w*0.15},{h*0.5} 0,{h+30} h50 q-30,{-h*0.5} 0,{-h-30}z M{x+w+30},{y-20} q{-w*0.15},{h*0.5} 0,{h+30} h-50 q30,{-h*0.5} 0,{-h-30}z" fill="{cortina}" stroke="{K}" stroke-width="7"/>')
    o.append(f'<rect x="{x-60}" y="{y-34}" width="{w+120}" height="16" rx="8" fill="#7A4E2F" stroke="{K}" stroke-width="6"/>')
    return ''.join(o)

def _lamp(x, y, noite, uid):
    o = [f'<path d="M{x},0 V{y}" stroke="{K}" stroke-width="6"/>',
         f'<path d="M{x-70},{y+70} L{x-40},{y} H{x+40} L{x+70},{y+70}Z" fill="#F4D35E" stroke="{K}" stroke-width="8"/>']
    if noite > 0.05:
        o.append(f'<defs><radialGradient id="lg{uid}{x}" cx="{x}" cy="{y+90}" r="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFE7A0" stop-opacity="{0.55*noite}"/><stop offset="1" stop-color="#FFE7A0" stop-opacity="0"/></radialGradient></defs>'
                 f'<rect x="{X0}" width="{XW}" height="{H}" fill="url(#lg{uid}{x})"/>')
    return ''.join(o)

def _night(noite, uid):
    if noite <= 0.01: return ''
    return f'<rect x="{X0}" width="{XW}" height="{H}" fill="#0A0F2A" opacity="{0.45*noite:.2f}"/>'

def _frame(x, y, w, h, inner):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#C79A5B" stroke="{K}" stroke-width="8"/>'
            f'<rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" fill="#FFF8EA"/>' + inner)

# ------------------------------------------------------------------ cenas

def _cozinha(noite, uid, dx):
    far = _wall("#F2E3B3") + ''.join(f'<rect x="{x}" y="{y}" width="58" height="58" fill="none" stroke="#00000014" stroke-width="3"/>'
                                    for x in range(-420, 1500, 60) for y in range(820, 1380, 60))
    far += _window(380, 360, 320, 360, noite, uid, cortina="#E45F4E")
    # armários de cima
    mid = ''.join(f'<rect x="{x}" y="250" width="200" height="240" rx="10" fill="#6FB3A8" stroke="{K}" stroke-width="9"/><circle cx="{x+170}" cy="430" r="10" fill="{K}"/>' for x in (-300, -90, 790, 1000))
    # frigorífico com íman de pizza
    mid += (f'<rect x="-260" y="700" width="300" height="690" rx="26" fill="#EDEFF2" stroke="{K}" stroke-width="10"/><path d="M-260,960 h300" stroke="{K}" stroke-width="8"/>'
            f'<rect x="-20" y="780" width="18" height="120" rx="9" fill="{K}"/><rect x="-20" y="1000" width="18" height="160" rx="9" fill="{K}"/>'
            f'<path d="M-170,780 l40,70 h-80z" fill="#F2B95C" stroke="{K}" stroke-width="5"/>')
    # micro-ondas com relógio
    mid += (f'<rect x="760" y="900" width="300" height="190" rx="18" fill="#3A3F4A" stroke="{K}" stroke-width="10"/><rect x="785" y="925" width="180" height="140" rx="10" fill="#1A1E26"/>'
            f'<rect x="980" y="930" width="62" height="40" rx="6" fill="#0E1A12"/><text x="1011" y="960" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="bold" font-size="26" fill="#5CFF8A">0:01</text>')
    near = _lamp(540, 140, noite, uid)
    return _g(dx, 0.3, far) + _g(dx, 0.6, mid) + _g(dx, 0.6, near) + _floor("#C9D3DB", boards=False) + _night(noite, uid)

def _cozinha_frente(dx):
    o = (f'<rect x="{X0}" y="1560" width="{XW}" height="360" fill="#7A4E2F" stroke="{K}" stroke-width="10"/>'
         f'<rect x="{X0}" y="1540" width="{XW}" height="40" rx="8" fill="#E9E1D0" stroke="{K}" stroke-width="8"/>'
         f'<rect x="150" y="1440" width="150" height="110" rx="18" fill="#E45F4E" stroke="{K}" stroke-width="8"/><path d="M150,1470 h-40 M300,1470 h40" stroke="{K}" stroke-width="10" stroke-linecap="round"/>'
         f'<rect x="820" y="1380" width="70" height="170" rx="12" fill="#F4F1E8" stroke="{K}" stroke-width="7"/><rect x="830" y="1430" width="50" height="40" fill="#5AA9FF"/>')
    return _g(dx, 1.3, o)

def _sala(noite, uid, dx):
    far = _wall("#C9B6E4") + _window(-260, 380, 300, 380, noite, uid, cortina="#F4D35E")
    far += _frame(700, 420, 260, 200, f'<path d="M714,606 l70,-90 l50,60 l40,-40 l82,70z" fill="#7FA03A"/><circle cx="900" cy="470" r="24" fill="#F4D35E"/>')
    far += _frame(560, 470, 110, 140, f'<circle cx="615" cy="530" r="26" fill="#F3D9B5" stroke="{K}" stroke-width="4"/>')
    # sofá
    mid = (f'<rect x="120" y="1000" width="840" height="300" rx="60" fill="#E3402F" stroke="{K}" stroke-width="10"/>'
           f'<rect x="60" y="1160" width="960" height="240" rx="50" fill="#C9352A" stroke="{K}" stroke-width="10"/>'
           f'<rect x="20" y="1090" width="150" height="310" rx="50" fill="#E3402F" stroke="{K}" stroke-width="10"/><rect x="910" y="1090" width="150" height="310" rx="50" fill="#E3402F" stroke="{K}" stroke-width="10"/>'
           f'<path d="M540,1170 v220" stroke="{K}" stroke-width="7"/>'
           f'<rect x="200" y="1060" width="160" height="120" rx="30" fill="#F4D35E" stroke="{K}" stroke-width="8" transform="rotate(-8 280 1120)"/>')
    # planta
    mid += (f'<rect x="1120" y="1160" width="150" height="220" rx="16" fill="#C9763A" stroke="{K}" stroke-width="9"/>'
            + ''.join(f'<path d="M1195,1170 q{a},-160 {a*1.4},-300" stroke="#3F7A3A" stroke-width="26" fill="none" stroke-linecap="round"/>' for a in (-90, -30, 40, 100)))
    near = _lamp(540, 120, noite, uid)
    return _g(dx, 0.3, far) + _g(dx, 0.6, mid) + _g(dx, 0.6, near) + _floor("#B5835A") + _night(noite, uid)

def _sala_frente(dx, noite=0.0):
    # televisão de costas no primeiro plano + tapete
    glow = f'<ellipse cx="540" cy="1650" rx="420" ry="90" fill="#8FD8FF" opacity="{0.25+0.3*noite:.2f}"/>'
    o = (f'<ellipse cx="540" cy="1700" rx="620" ry="150" fill="#5A7BC4" stroke="{K}" stroke-width="9"/>' + glow +
         f'<rect x="300" y="1790" width="480" height="200" rx="20" fill="#2B2B2E" stroke="{K}" stroke-width="10"/>')
    return _g(dx, 1.3, o)

def _escola(noite, uid, dx):
    far = _wall("#BFD8C4") + _window(-280, 360, 260, 420, noite, uid, cortina="#F4F1E8") + _window(1080, 360, 260, 420, noite, uid, cortina="#F4F1E8")
    # quadro com contas absurdas
    far += (f'<rect x="80" y="330" width="920" height="560" rx="16" fill="#8A5A3C" stroke="{K}" stroke-width="10"/><rect x="110" y="360" width="860" height="500" fill="#2F5D4A"/>'
            f'<text x="160" y="470" font-family="Poppins" font-weight="700" font-size="64" fill="#F4F1E8">2 + 2 = ?</text>'
            f'<text x="160" y="570" font-family="Poppins" font-size="44" fill="#F4F1E8" opacity=".85">HOMEWORK DUE: TODAY</text>'
            f'<path d="M660,700 q60,-80 120,0 q60,80 120,0" stroke="#F4F1E8" stroke-width="8" fill="none" opacity=".7"/>'
            f'<rect x="120" y="860" width="840" height="24" fill="#6B4229"/><rect x="200" y="848" width="60" height="18" rx="4" fill="#F4F1E8"/>')
    far += (f'<circle cx="1000" cy="250" r="70" fill="#FFFFFF" stroke="{K}" stroke-width="9"/><path d="M1000,250 V205 M1000,250 L1032,268" stroke="{K}" stroke-width="8" stroke-linecap="round"/>')
    # cacifos
    mid = ''.join(f'<rect x="{x}" y="930" width="110" height="460" rx="8" fill="#5AA9FF" stroke="{K}" stroke-width="8"/><path d="M{x+20},980 h70 M{x+20},1000 h70" stroke="{K}" stroke-width="5"/>' for x in (-400, -285, 1160, 1275, 1390))
    return _g(dx, 0.3, far) + _g(dx, 0.6, mid) + _floor("#D9C9A3", boards=False) + _night(noite, uid)

def _escola_frente(dx):
    o = (f'<rect x="60" y="1560" width="960" height="70" rx="12" fill="#C9763A" stroke="{K}" stroke-width="10"/>'
         f'<rect x="110" y="1630" width="40" height="300" fill="#55524B" stroke="{K}" stroke-width="8"/><rect x="930" y="1630" width="40" height="300" fill="#55524B" stroke="{K}" stroke-width="8"/>'
         f'<rect x="640" y="1500" width="200" height="70" rx="6" fill="#F4F1E8" stroke="{K}" stroke-width="7" transform="rotate(-6 740 1535)"/>'
         f'<text x="740" y="1548" text-anchor="middle" font-family="Archivo Black" font-size="34" fill="#E2232E" transform="rotate(-6 740 1535)">F-</text>')
    return _g(dx, 1.3, o)

def _escritorio(noite, uid, dx):
    far = _wall("#D6DCE4") + _window(640, 330, 380, 420, noite, uid, cortina="#9DB0C8")
    far += (f'<rect x="-300" y="380" width="420" height="300" rx="12" fill="#FFFFFF" stroke="{K}" stroke-width="9"/>'
            f'<path d="M-260,640 l80,-90 l70,40 l90,-130 l90,60" stroke="#E2232E" stroke-width="12" fill="none" stroke-linejoin="round"/>'
            f'<text x="-90" y="430" text-anchor="middle" font-family="Archivo Black" font-size="34" fill="{K}">PROFIT??</text>')
    # cubículos
    mid = ''.join(f'<rect x="{x}" y="1020" width="340" height="360" rx="10" fill="#8E9AAB" stroke="{K}" stroke-width="9"/>' for x in (-420, 1160))
    mid += (f'<rect x="1220" y="830" width="80" height="190" rx="10" fill="#EDEFF2" stroke="{K}" stroke-width="8"/><rect x="1230" y="800" width="60" height="40" rx="8" fill="#BFEAFF" stroke="{K}" stroke-width="6"/>')
    near = _lamp(380, 100, noite, uid)
    return _g(dx, 0.3, far) + _g(dx, 0.6, mid) + _g(dx, 0.6, near) + _floor("#7C8696", boards=False) + _night(noite, uid)

def _escritorio_frente(dx, noite=0.0):
    o = (f'<rect x="-100" y="1520" width="1280" height="90" rx="14" fill="#B98552" stroke="{K}" stroke-width="10"/>'
         f'<rect x="-60" y="1610" width="1200" height="320" fill="#9C6B43" stroke="{K}" stroke-width="10"/>'
         f'<rect x="640" y="1260" width="380" height="250" rx="16" fill="#2B2B2E" stroke="{K}" stroke-width="10"/><rect x="660" y="1280" width="340" height="200" rx="8" fill="{_mix("#BFEAFF", "#5AA9FF", noite)}"/>'
         f'<rect x="805" y="1500" width="50" height="30" fill="#2B2B2E"/>'
         f'<path d="M700,1320 h180 M700,1350 h240 M700,1380 h120" stroke="#FFFFFF" stroke-width="12" stroke-linecap="round"/>'
         f'<rect x="120" y="1430" width="110" height="100" rx="10" fill="#F4F1E8" stroke="{K}" stroke-width="8"/><path d="M230,1455 q40,0 40,30 q0,30 -40,30" stroke="{K}" stroke-width="8" fill="none"/>'
         f'<text x="175" y="1495" text-anchor="middle" font-family="Archivo Black" font-size="24" fill="{K}">#1</text>')
    return _g(dx, 1.3, o)

def _rua(noite, uid, dx):
    sky_t = _mix("#9FD8FF", "#0B1030", noite); sky_b = _mix("#FFE9C7", "#2B2F6A", noite)
    far = (f'<defs><linearGradient id="sk{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky_t}"/><stop offset="1" stop-color="{sky_b}"/></linearGradient></defs>'
           f'<rect x="{X0}" width="{XW}" height="{H}" fill="url(#sk{uid})"/>')
    # prédios distantes
    far += ''.join(f'<rect x="{x}" y="{y}" width="190" height="{1300-y}" fill="{c}" stroke="{K}" stroke-width="7"/>'
                   + ''.join(f'<rect x="{x+30+i*70}" y="{y+40+j*90}" width="40" height="50" fill="{"#FFE7A0" if (noite>0.5 and (i+j+x)%3) else "#FFFFFF66"}"/>' for i in range(2) for j in range((1300-y)//90-1))
                   for x, y, c in ((-400, 520, "#B9A5D6"), (-200, 620, "#9FC3B8"), (380, 560, "#E6B8A2"), (560, 480, "#A9B9D9"), (1020, 600, "#D9C7A0"), (1240, 520, "#B9A5D6")))
    # lojas de Stickville (mesmo mundo do banner)
    mid = '<g transform="translate(170,0)">' + (f'<rect x="-420" y="760" width="620" height="620" fill="#E3402F" stroke="{K}" stroke-width="10"/>'
           f'<rect x="-380" y="1060" width="540" height="320" fill="#FFE9D6" stroke="{K}" stroke-width="8"/>'
           f'<path d="M-400,1060 h580 l-30,-70 h-520z" fill="#F4F1E8" stroke="{K}" stroke-width="8"/>'
           + ''.join(f'<path d="M{-400+k*58},1060 l20,-70 h29 l-20,70z" fill="#E3402F"/>' for k in range(10)) +
           f'<rect x="-330" y="830" width="440" height="110" rx="20" fill="#F2B95C" stroke="{K}" stroke-width="8"/>'
           f'<text x="-110" y="905" text-anchor="middle" font-family="Archivo Black" font-size="46" fill="{K}">CARTOON PIZZA</text>') + '</g>'
    mid += '<g transform="translate(-60,0)">' + (f'<rect x="880" y="700" width="620" height="680" fill="#5E6FA8" stroke="{K}" stroke-width="10"/>'
            f'<rect x="920" y="1080" width="540" height="300" fill="#1A1E3A" stroke="{K}" stroke-width="8"/>'
            f'<rect x="930" y="780" width="400" height="140" rx="20" fill="#2A1640" stroke="#FF4FD8" stroke-width="{8+4*noite:.0f}"/>'
            f'<text x="1130" y="842" text-anchor="middle" font-family="Archivo Black" font-size="44" fill="#FF8AF0">BLIP &amp; PLAY</text>'
            f'<text x="1130" y="895" text-anchor="middle" font-family="Archivo Black" font-size="44" fill="#7CF5FF">ARCADE</text>') + '</g>'
    # candeeiro de rua
    mid += (f'<rect x="300" y="760" width="20" height="620" fill="#3A3F4A" stroke="{K}" stroke-width="6"/><path d="M310,770 q60,-70 140,-30" stroke="#3A3F4A" stroke-width="16" fill="none"/>'
            f'<ellipse cx="450" cy="760" rx="46" ry="22" fill="{_mix("#E9E1D0", "#FFE7A0", noite)}" stroke="{K}" stroke-width="6"/>')
    if noite > 0.05:
        mid += (f'<defs><radialGradient id="sl{uid}" cx="450" cy="900" r="420" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFE7A0" stop-opacity="{0.5*noite:.2f}"/><stop offset="1" stop-color="#FFE7A0" stop-opacity="0"/></radialGradient></defs>'
                f'<rect x="{X0}" width="{XW}" height="{H}" fill="url(#sl{uid})"/>')
    ground = (f'<rect x="{X0}" y="1380" width="{XW}" height="150" fill="#C8BFAE" stroke="{K}" stroke-width="10"/>'
              f'<rect x="{X0}" y="1530" width="{XW}" height="{H-1530}" fill="#5A5F6B" stroke="{K}" stroke-width="10"/>'
              + ''.join(f'<rect x="{x}" y="1720" width="140" height="22" rx="6" fill="#F4F1E8"/>' for x in range(-400, 1500, 280)))
    return _g(dx, 0.2, far) + _g(dx, 0.6, mid) + ground + _night(noite * 0.6, uid)

def _rua_frente(dx):
    o = (f'<rect x="760" y="1470" width="200" height="300" rx="20" fill="#3F7A3A" stroke="{K}" stroke-width="10"/>'
         f'<path d="M760,1520 h200" stroke="{K}" stroke-width="7"/><path d="M800,1470 l20,-40 h80 l20,40" fill="#3F7A3A" stroke="{K}" stroke-width="8"/>')
    return _g(dx, 1.3, o)

def _produtos(x0, y, n, seed):
    """Prateleira de produtos inventados (sem marcas reais)."""
    cols = ("#E3402F", "#F2B95C", "#5A7BD6", "#7FA03A", "#FF7EB6", "#F4F1E8", "#8E5D38", "#34C6FF")
    o = []
    x = x0
    for i in range(n):
        c = cols[(i * 5 + seed) % len(cols)]; k = (i * 7 + seed) % 4
        if k == 0:   # caixa
            w, h = 62, 96; o.append(f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="5" fill="{c}" stroke="{K}" stroke-width="5"/><rect x="{x+10}" y="{y-h+18}" width="{w-20}" height="22" rx="4" fill="#FFFFFF" opacity=".75"/>')
        elif k == 1:  # garrafa
            w, h = 40, 110; o.append(f'<path d="M{x+12},{y-h} h16 v18 q12,10 12,26 V{y} H{x} V{y-h+44} q0,-16 12,-26z" fill="{c}" stroke="{K}" stroke-width="5"/><rect x="{x+3}" y="{y-56}" width="34" height="22" fill="#FFFFFF" opacity=".7"/>')
        elif k == 2:  # lata
            w, h = 50, 70; o.append(f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="8" fill="{c}" stroke="{K}" stroke-width="5"/><path d="M{x},{y-h+14} h{w} M{x},{y-14} h{w}" stroke="{K}" stroke-width="3" opacity=".5"/>')
        else:         # saco de batatas
            w, h = 70, 84; o.append(f'<path d="M{x+4},{y-h} h{w-8} l4,{h} h{-w}z" fill="{c}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><circle cx="{x+w/2}" cy="{y-h/2}" r="14" fill="#FFE27A" stroke="{K}" stroke-width="3"/>')
        x += w + 10
    return ''.join(o)

def _supermercado(noite, uid, dx):
    """Supermercado moderno de Stickville, zona de self-checkout (luz fluorescente fria)."""
    far = _wall("#DCE7EA", stripe=False)
    far += ''.join(f'<path d="M{X0},{y} H{X0+XW}" stroke="#C2D2D6" stroke-width="4"/>' for y in range(240, 1380, 90))
    far += ''.join(f'<path d="M{x},240 V1380" stroke="#C2D2D6" stroke-width="4"/>' for x in range(-420, 1500, 120))
    # corredores ao fundo: estantes com produtos
    for sx in (-400, 260, 920):
        far += (f'<rect x="{sx}" y="560" width="560" height="760" rx="10" fill="#E9EEF2" stroke="{K}" stroke-width="8"/>'
                f'<rect x="{sx}" y="540" width="560" height="60" rx="8" fill="#5A7BD6" stroke="{K}" stroke-width="7"/>')
        for k, sy in enumerate((780, 980, 1180)):
            far += _produtos(sx + 22, sy, 7, sx // 10 + k * 3)
            far += f'<rect x="{sx+8}" y="{sy}" width="544" height="18" fill="#B9C3D0" stroke="{K}" stroke-width="5"/>'
    far += (f'<text x="-120" y="584" text-anchor="middle" font-family="Archivo Black" font-size="36" fill="#FFFFFF">SNACKS</text>'
            f'<text x="540" y="584" text-anchor="middle" font-family="Archivo Black" font-size="36" fill="#FFFFFF">DRINKS</text>'
            f'<text x="1200" y="584" text-anchor="middle" font-family="Archivo Black" font-size="36" fill="#FFFFFF">FROZEN</text>')
    # lâmpadas fluorescentes
    lights = ''.join(f'<rect x="{x}" y="120" width="300" height="34" rx="12" fill="#F7FFFF" stroke="{K}" stroke-width="6"/>' for x in (-360, 200, 760, 1320))
    lights += (f'<defs><linearGradient id="fl{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8FBFF" stop-opacity=".55"/>'
               f'<stop offset="1" stop-color="#E8FBFF" stop-opacity="0"/></linearGradient></defs><rect x="{X0}" y="150" width="{XW}" height="700" fill="url(#fl{uid})"/>')
    # placa pendurada e promoção
    sign = (f'<path d="M330,0 V300 M750,0 V300" stroke="{K}" stroke-width="6"/>'
            f'<rect x="230" y="300" width="620" height="170" rx="22" fill="#2E8B57" stroke="{K}" stroke-width="9"/>'
            f'<text x="540" y="380" text-anchor="middle" font-family="Archivo Black" font-size="58" fill="#FFFFFF">SELF-CHECKOUT</text>'
            f'<text x="540" y="440" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="38" fill="#D8FFE6">FASTER! (not really)</text>')
    promo = (f'<g transform="rotate(-6 -120 760)"><rect x="-300" y="660" width="330" height="200" rx="14" fill="#FFE04A" stroke="{K}" stroke-width="8"/>'
             f'<text x="-135" y="735" text-anchor="middle" font-family="Archivo Black" font-size="36" fill="#E2232E">BUY 1</text>'
             f'<text x="-135" y="800" text-anchor="middle" font-family="Archivo Black" font-size="36" fill="#E2232E">GET 1 ANGRY</text></g>')
    floor = (f'<rect x="{X0}" y="1380" width="{XW}" height="{H-1380}" fill="#C9CFD6"/>'
             + ''.join(f'<rect x="{x}" y="{y}" width="120" height="90" fill="#B3BBC5"/>' for y in range(1380, H, 180) for x in range(-420 + (0 if (y // 180) % 2 else 120), 1500, 240))
             + ''.join(f'<rect x="{x}" y="{y}" width="120" height="90" fill="#B3BBC5"/>' for y in range(1470, H, 180) for x in range(-420 + (120 if (y // 180) % 2 else 0), 1500, 240))
             + f'<path d="M{X0},1380 H{X0+XW}" stroke="{K}" stroke-width="10"/>'
             + f'<ellipse cx="540" cy="1640" rx="700" ry="60" fill="#FFFFFF" opacity=".25"/>')
    return _g(dx, 0.25, far) + _g(dx, 0.4, lights) + _g(dx, 0.5, sign + promo) + floor + _night(noite * 0.5, uid)

def _supermercado_frente(dx, noite=0.0):
    # cestos empilhados no canto inferior esquerdo (primeiro plano)
    o = ''.join(f'<path d="M{-380+k*10},{1760-k*26} h300 l-24,140 h-252z" fill="#E3402F" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>' for k in range(3))
    o += f'<path d="M-330,1700 q120,-90 220,0" stroke="{K}" stroke-width="10" fill="none"/>'
    return _g(dx, 1.3, o)

CENARIOS = {
    "supermercado": (_supermercado, _supermercado_frente, "Supermercado: zona de self-checkout, estantes e luz fluorescente"),
    "cozinha":    (_cozinha,    _cozinha_frente,    "Cozinha com micro-ondas no 0:01 e frigorífico"),
    "sala":       (_sala,       _sala_frente,       "Sala com sofá vermelho e TV em primeiro plano"),
    "escola":     (_escola,     _escola_frente,     "Sala de aula com quadro e carteira (teste com F-)"),
    "escritorio": (_escritorio, _escritorio_frente, "Escritório com secretária, monitor e gráfico PROFIT??"),
    "rua":        (_rua,        _rua_frente,        "Rua de Stickville: Cartoon Pizza e Blip & Play Arcade"),
}

def fundo(nome, noite=0.0, dx=0.0, uid="c"):
    """Camadas de trás (parede, janelas, mobília). Desenhar antes das personagens."""
    return CENARIOS[nome][0](noite, uid, dx)

def frente(nome, noite=0.0, dx=0.0):
    """Primeiro plano (bancada, secretária, sofá…). Desenhar depois das personagens."""
    f = CENARIOS[nome][1]
    try:
        return f(dx, noite)
    except TypeError:
        return f(dx)
