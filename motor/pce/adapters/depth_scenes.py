"""Cenários com profundidade (padrão do João, 26/11/2026): sala em perspetiva + camadas.

Referência aprovada pelo João: estúdio de TV com parede do fundo, paredes laterais a fugir para
um ponto de fuga, teto com estrutura de luzes, chão em ladrilho com perspetiva, cabos no chão e
objetos de primeiro plano (câmara, microfone, cantos de móveis) que dão volume ao plano.

Camadas:
  back  — teto, paredes, chão em perspetiva, adereços do fundo (cache estática, recortada pela câmara)
  front — primeiro plano nas BORDAS e abaixo da linha dos pés (parallax 1,3×); nunca tapa personagens
          (o Framing Guard verifica a sobreposição com as caixas das personagens em todos os fotogramas)

Estilo: contornos escuros grossos e cor chapada com sombra suave, igual aos bonecos aprovados.
Os bonecos NÃO são tocados (regra 22).
"""
from __future__ import annotations

import math

W, H = 1080, 1920
INK = "#1B1B1B"
VP = (540.0, 1020.0)                     # ponto de fuga
BACK = (170.0, 300.0, 910.0, 1190.0)     # parede do fundo: x0, y0, x1, y1
FLOOR_Y = 1560.0                          # linha dos pés (frente)


def _lerp(a, b, t):
    return a + (b - a) * t


def _toward_vp(x, y, t):
    """Ponto a fração t do caminho entre (x, y) e o ponto de fuga."""
    return _lerp(x, VP[0], t), _lerp(y, VP[1], t)


def _poly(pts, fill, stroke=INK, sw=6, extra=""):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def _side_quad(side: str, y0: float, y1: float, d0: float, d1: float):
    """Quadrilátero numa parede lateral: profundidade d (0 = fundo, 1 = borda do ecrã) e alturas da parede do fundo."""
    bx = BACK[0] if side == "L" else BACK[2]
    ex = -260.0 if side == "L" else W + 260.0          # para lá da borda (a parede continua)

    def p(d, y):
        x = _lerp(bx, ex, d)
        yy = VP[1] + (y - VP[1]) * (x - VP[0]) / (bx - VP[0])
        return x, yy
    return [p(d0, y0), p(d1, y0), p(d1, y1), p(d0, y1)]


def room(wall_back: str, wall_side: str, ceil: str, floor_a: str, floor_b: str, tiles: int = 9) -> str:
    x0, y0, x1, y1 = BACK
    o = [f'<rect width="{W}" height="{H}" fill="{ceil}"/>']
    # teto (trapézio superior)
    o.append(_poly([(-260, -40), (W + 260, -40), (x1, y0), (x0, y0)], ceil))
    # paredes laterais
    o.append(_poly([(-260, -40), (x0, y0), (x0, y1), (-260, H + 300)], wall_side))
    o.append(_poly([(W + 260, -40), (x1, y0), (x1, y1), (W + 260, H + 300)], wall_side))
    # chão em ladrilho com perspetiva (linhas para o ponto de fuga + horizontais com espaçamento a crescer)
    o.append(_poly([(x0, y1), (x1, y1), (W + 260, H + 300), (-260, H + 300)], floor_a))
    rows = []
    yy, step = y1, 34.0
    while yy < H:
        rows.append(yy)
        yy += step
        step *= 1.32
    rows.append(H + 300)
    cols = [x0 + (x1 - x0) * i / tiles for i in range(tiles + 1)]

    def floor_x(xb, y):            # recta do ponto do fundo xb (em y1) a fugir do VP
        return VP[0] + (xb - VP[0]) * (y - VP[1]) / (y1 - VP[1])
    for r in range(len(rows) - 1):
        for c in range(-6, tiles + 6):
            if (r + c) % 2:
                continue
            xa = x0 + (x1 - x0) * c / tiles
            xb = x0 + (x1 - x0) * (c + 1) / tiles
            q = [(floor_x(xa, rows[r]), rows[r]), (floor_x(xb, rows[r]), rows[r]),
                 (floor_x(xb, rows[r + 1]), rows[r + 1]), (floor_x(xa, rows[r + 1]), rows[r + 1])]
            o.append(_poly(q, floor_b, stroke="none", sw=0))
    for c in cols:
        o.append(f'<line x1="{c:.1f}" y1="{y1}" x2="{floor_x(c, H + 300):.1f}" y2="{H + 300}" stroke="#00000030" stroke-width="3"/>')
    for r in rows:
        o.append(f'<line x1="-300" y1="{r:.1f}" x2="{W + 300}" y2="{r:.1f}" stroke="#00000022" stroke-width="3"/>')
    # parede do fundo por cima do chão
    o.append(_poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], wall_back))
    # rodapés e arestas
    o.append(f'<path d="M{x0},{y1} H{x1}" stroke="{INK}" stroke-width="10"/>')
    o.append(f'<path d="M{x0},{y0} V{y1} M{x1},{y0} V{y1}" stroke="{INK}" stroke-width="6"/>')
    return "".join(o)


def _glow(x, y, w, h, color, r=18):
    return (f'<rect x="{x - r}" y="{y - r}" width="{w + 2 * r}" height="{h + 2 * r}" rx="{r + 8}" fill="{color}" opacity=".22"/>'
            f'<rect x="{x - r / 2}" y="{y - r / 2}" width="{w + r}" height="{h + r}" rx="{r}" fill="{color}" opacity=".25"/>')


def _neon(x, y, w, h, text, color):
    return (_glow(x, y, w, h, color) +
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#2A1416" stroke="{INK}" stroke-width="6"/>'
            f'<text x="{x + w / 2}" y="{y + h * 0.7}" font-family="DejaVu Sans" font-weight="bold" font-size="{h * 0.52:.0f}" '
            f'text-anchor="middle" fill="#FFD9D2" stroke="{color}" stroke-width="3" paint-order="stroke">{text}</text>'
            f'<path d="M{x + w * 0.25},{y} V{y - 60} M{x + w * 0.75},{y} V{y - 60}" stroke="{INK}" stroke-width="5"/>')


def _truss(y, x0=-40, x1=W + 40, h=46):
    o = [f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" fill="#4A4F5A" stroke="{INK}" stroke-width="6"/>']
    step = 46
    for x in range(int(x0), int(x1), step):
        o.append(f'<path d="M{x},{y + h} L{x + step / 2},{y} L{x + step},{y + h}" stroke="{INK}" stroke-width="4" fill="none"/>')
    return "".join(o)


def _spot(x, y, ang, cone=True):
    a = math.radians(ang)
    tx, ty = x + 900 * math.sin(a), y + 900 * math.cos(a)
    nx, ny = math.cos(a) * 170, -math.sin(a) * 170
    o = []
    if cone:
        o.append(f'<polygon points="{x - 20},{y + 40} {x + 20},{y + 40} {tx + nx:.0f},{ty + ny:.0f} {tx - nx:.0f},{ty - ny:.0f}" '
                 f'fill="#FFF3C4" opacity=".14"/>')
    o.append(f'<g transform="translate({x},{y}) rotate({-ang:.1f})">'
             f'<path d="M0,-40 V0" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M-42,0 L42,0 L60,70 L-60,70 Z" fill="#2E323A" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<ellipse cx="0" cy="70" rx="58" ry="16" fill="#FFF7D6" stroke="{INK}" stroke-width="5"/></g>')
    return "".join(o)


def _side_panel(side, y0, y1, d0, d1, fill, inner=None):
    q = _side_quad(side, y0, y1, d0, d1)
    o = [_poly(q, fill)]
    if inner:
        cx = sum(p[0] for p in q) / 4
        cy = sum(p[1] for p in q) / 4
        o.append(inner(q, cx, cy))
    return "".join(o)


def _chart_bars(q, cx, cy):
    (ax, ay), (bx, by), (cx2, cy2), (dx, dy) = q
    o = []
    cols = ["#43D17A", "#FFD23F", "#FF7EB6", "#4FC3F7"]
    for i in range(4):
        t0, t1 = 0.15 + i * 0.18, 0.27 + i * 0.18
        h = 0.25 + 0.15 * i
        p = lambda t, s: (_lerp(_lerp(dx, ax, s), _lerp(cx2, bx, s), t), _lerp(_lerp(dy, ay, s), _lerp(cy2, by, s), t))
        o.append(_poly([p(t0, 0.1), p(t1, 0.1), p(t1, 0.1 + h), p(t0, 0.1 + h)], cols[i], sw=3))
    return "".join(o)


def _cables(seed_x, y_from, color="#22252B"):
    o = []
    for i, (x, dx) in enumerate(seed_x):
        o.append(f'<path d="M{x},{y_from} C{x + dx},{y_from + 120} {x - dx},{y_from + 220} {x + dx * 0.6},{H + 20}" '
                 f'stroke="{color}" stroke-width="{10 + 2 * (i % 2)}" fill="none" stroke-linecap="round"/>')
    return "".join(o)


# ============================================================================ ESTÚDIO DE TV
def estudio_tv_back() -> str:
    o = [room("#56657F", "#3B4760", "#232A3A", "#8E9BB0", "#7B889F")]
    x0, y0, x1, y1 = BACK
    # estrutura de luzes no teto + focos
    o.append(_truss(150))
    o.append(_spot(140, 196, -28))
    o.append(_spot(960, 196, 26, cone=False))
    # letreiros néon (presos à estrutura)
    o.append(_neon(250, 332, 300, 80, "ON AIR", "#FF3B3B"))
    o.append(_neon(600, 336, 260, 74, "STUDIO A", "#FF5A4A"))
    # ecrã de emissão gigante na parede do fundo (adereço-chave; o widget desenha DENTRO dele)
    o.append(_glow(206, 450, 668, 400, "#7C4DFF", r=14))
    o.append(f'<rect x="200" y="444" width="680" height="412" rx="14" fill="#151A26" stroke="{INK}" stroke-width="8"/>')
    o.append('<defs><linearGradient id="scr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2D3BFF"/>'
             '<stop offset="1" stop-color="#C04DFF"/></linearGradient></defs>')
    o.append('<rect x="222" y="466" width="636" height="300" rx="6" fill="url(#scr)"/>')
    for i in range(7):            # linhas de velocidade no ecrã
        o.append(f'<path d="M{260 + i * 80},{740 - i * 9} l60,-20" stroke="#FFFFFF" stroke-width="5" opacity=".35" stroke-linecap="round"/>')
    # barra de timeline de edição por baixo do ecrã
    o.append('<rect x="222" y="778" width="636" height="62" rx="6" fill="#20263A"/>')
    for i, (c, w) in enumerate((("#A060F0", 210), ("#43D17A", 300), ("#FFD23F", 90))):
        o.append(f'<rect x="{240 + i * 18}" y="{788 + i * 16}" width="{w}" height="12" rx="4" fill="{c}"/>')
    o.append('<path d="M560,780 V838" stroke="#FF3B3B" stroke-width="5"/><circle cx="560" cy="780" r="8" fill="#FF3B3B"/>')
    # mesa de produção ao fundo (pequena: está longe)
    o.append(_poly([(250, 1060), (830, 1060), (860, 1110), (220, 1110)], "#2E3442"))
    o.append(f'<rect x="230" y="1110" width="620" height="70" fill="#262B37" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<rect x="640" y="985" width="120" height="78" rx="6" fill="#151A26" stroke="{INK}" stroke-width="5"/>'
             '<rect x="652" y="996" width="96" height="52" fill="#3B6BD9"/>')
    o.append(f'<rect x="300" y="1000" width="80" height="62" rx="6" fill="#30384A" stroke="{INK}" stroke-width="5"/>')
    # parede esquerda: dois monitores com gráficos em perspetiva
    o.append(_side_panel("L", 430, 640, 0.18, 0.52, "#151A26", _chart_bars))
    o.append(_side_panel("L", 690, 900, 0.18, 0.52, "#151A26", _chart_bars))
    # parede direita: quadro branco de planeamento + prateleira com troféus e planta
    def board(q, cx, cy):
        (ax, ay), (bx, by), (c2x, c2y), (dx, dy) = q
        o2 = []
        for i, lab in enumerate(("SHOOT", "EDIT", "POST")):
            t = 0.12 + i * 0.3
            px_, py_ = _lerp(ax, bx, t), _lerp(ay, by, t) + 46
            o2.append(f'<text x="{px_:.0f}" y="{py_:.0f}" font-family="DejaVu Sans" font-weight="bold" font-size="28" fill="#2B2B2B" '
                      f'transform="skewY({math.degrees(math.atan2(by - ay, bx - ax)):.1f})" transform-origin="{px_:.0f} {py_:.0f}">{lab}</text>')
        for k in range(6):
            t = 0.1 + 0.14 * k
            o2.append(f'<rect x="{_lerp(ax, bx, t):.0f}" y="{_lerp(ay, by, t) + 90 + 40 * (k % 3):.0f}" width="30" height="26" '
                      f'fill="{("#FFE066", "#FF9EC4", "#9BE7A0")[k % 3]}" stroke="{INK}" stroke-width="3"/>')
        return "".join(o2)
    o.append(_side_panel("R", 560, 900, 0.16, 0.62, "#F4F6FA", board))
    o.append(_side_panel("R", 470, 492, 0.08, 0.40, "#8A5A3C"))
    o.append('<g transform="translate(948,430)"><path d="M0,40 h40 l-6,-30 h-28 z" fill="#E0A325" stroke="#1B1B1B" stroke-width="5"/>'
             '<path d="M60,40 h34 l-4,-24 h-26 z" fill="#C97A4A" stroke="#1B1B1B" stroke-width="5"/>'
             '<path d="M77,16 q-10,-40 6,-60 q14,26 -6,60" fill="#5FAE4E" stroke="#1B1B1B" stroke-width="4"/></g>')
    # cabos no chão do fundo
    o.append(_cables([(330, 60), (700, -50), (520, 40)], 1185, "#2A2E36"))
    # vinheta suave (profundidade)
    o.append('<defs><radialGradient id="vig" cx="0.5" cy="0.5" r="0.75"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
             '<stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient></defs>'
             f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    return "".join(o)


def _camera_rig(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M0,120 L-90,420 M0,120 L95,420 M0,120 L8,430" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M0,120 L-90,420 M0,120 L95,420 M0,120 L8,430" stroke="#3A3F4A" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="-30" y="95" width="60" height="40" rx="8" fill="#2E323A" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-120" y="-10" width="210" height="120" rx="20" fill="#2E323A" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="90" y="10" width="80" height="80" rx="10" fill="#1F2229" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="170" cy="50" rx="18" ry="38" fill="#4FC3F7" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="-80" cy="20" r="12" fill="#FF3B3B" stroke="{INK}" stroke-width="4"/>'
            f'<text x="-50" y="70" font-family="DejaVu Sans" font-weight="bold" font-size="30" fill="#FF6B6B">REC</text></g>')


def estudio_tv_front() -> str:
    """Primeiro plano: câmara no canto inferior esquerdo, microfone de vara no canto superior
    esquerdo, canto da mesa com caneca e guião em baixo à direita, cabos — tudo nas bordas."""
    o = [_camera_rig(120, 1660, 0.85)]
    # microfone de vara a entrar pelo canto superior esquerdo
    o.append(f'<path d="M-40,40 L210,300" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>'
             f'<path d="M-40,40 L210,300" stroke="#5A5F6A" stroke-width="9" stroke-linecap="round"/>'
             f'<g transform="translate(225,320) rotate(46)"><rect x="-26" y="-80" width="52" height="150" rx="26" fill="#3A3F4A" '
             f'stroke="{INK}" stroke-width="7"/>' + "".join(f'<path d="M-24,{-60 + k * 18} h48" stroke="#22252B" stroke-width="4"/>' for k in range(7)) + '</g>')
    # canto da mesa de controlo (baixo, direita) com caneca e guião
    o.append(_poly([(860, 1730), (W + 40, 1690), (W + 40, H + 40), (840, H + 40)], "#2B303C"))
    o.append(_poly([(860, 1730), (W + 40, 1690), (W + 40, 1720), (862, 1762)], "#3C4352"))
    o.append(f'<g transform="translate(905,1690) rotate(-8)"><rect x="0" y="0" width="120" height="78" fill="#F5EED8" stroke="{INK}" stroke-width="5"/>'
             f'<text x="14" y="34" font-family="DejaVu Sans" font-weight="bold" font-size="22" fill="#333">SCRIPT</text>'
             f'<path d="M14,50 h90 M14,62 h70" stroke="#999" stroke-width="4"/></g>')
    o.append(f'<g transform="translate(1010,1630)"><rect x="0" y="0" width="56" height="66" rx="8" fill="#E8E0F8" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M56,16 q26,4 0,32" fill="none" stroke="{INK}" stroke-width="6"/></g>')
    o.append(_cables([(400, 90), (640, -70), (760, 60)], 1640, "#1E2127"))
    return "".join(o)


# ============================================================================ SALA DE EXAME
def sala_exame_back() -> str:
    o = [room("#E9DFC4", "#D6C9A6", "#CFC4A8", "#B98D5E", "#A97E51", tiles=8)]
    # luzes fluorescentes no teto em perspetiva
    for d in (0.25, 0.6):
        y = _lerp(300, -40, d)
        w = _lerp(740, 1300, d)
        o.append(f'<rect x="{540 - w * 0.28:.0f}" y="{y + 30:.0f}" width="{w * 0.56:.0f}" height="{18 + 18 * d:.0f}" rx="6" '
                 f'fill="#FFFDF2" stroke="{INK}" stroke-width="5"/>')
    # quadro verde (adereço-chave) com detalhes escondidos
    o.append(f'<rect x="228" y="540" width="624" height="330" rx="10" fill="#7A5432" stroke="{INK}" stroke-width="8"/>'
             f'<rect x="248" y="560" width="584" height="290" fill="#2F5D46"/>'
             '<text x="540" y="640" font-family="DejaVu Sans" font-weight="bold" font-size="54" text-anchor="middle" fill="#F2F2E8">FINAL EXAM</text>'
             '<text x="540" y="712" font-family="DejaVu Sans" font-size="40" text-anchor="middle" fill="#F2F2E8">absolute SILENCE</text>'
             '<text x="290" y="820" font-family="DejaVu Sans" font-size="26" fill="#DCE8DC" opacity=".8">Q1: spell "silence"</text>'
             '<path d="M700,790 q40,-30 80,0" stroke="#F2F2E8" stroke-width="4" fill="none" opacity=".6"/>'
             f'<rect x="300" y="866" width="480" height="16" fill="#7A5432" stroke="{INK}" stroke-width="5"/>')
    # painel do temporizador por cima do quadro (adereço-chave; o widget desenha dentro)
    o.append(f'<rect x="400" y="354" width="280" height="150" rx="14" fill="#1C1F26" stroke="{INK}" stroke-width="8"/>'
             '<rect x="416" y="370" width="248" height="118" rx="6" fill="#0E1116"/>')
    # janelas na parede esquerda (céu) e cartazes/estante na direita
    def window(q, cx, cy):
        (ax, ay), (bx, by), (c2x, c2y), (dx, dy) = q
        inner = [(_lerp(ax, bx, .08), _lerp(ay, by, .08) + 14), (_lerp(ax, bx, .92), _lerp(ay, by, .92) + 14),
                 (_lerp(dx, c2x, .92), _lerp(dy, c2y, .92) - 14), (_lerp(dx, c2x, .08), _lerp(dy, c2y, .08) - 14)]
        mid_t = [(_lerp(ax, bx, .5), _lerp(ay, by, .5)), (_lerp(dx, c2x, .5), _lerp(dy, c2y, .5))]
        return (_poly(inner, "#9BD3F2", sw=4) +
                f'<path d="M{mid_t[0][0]:.0f},{mid_t[0][1]:.0f} L{mid_t[1][0]:.0f},{mid_t[1][1]:.0f}" stroke="{INK}" stroke-width="6"/>')
    o.append(_side_panel("L", 470, 860, 0.12, 0.42, "#F7F3E8", window))
    o.append(_side_panel("L", 470, 860, 0.55, 0.85, "#F7F3E8", window))
    o.append(_side_panel("R", 500, 700, 0.14, 0.38, "#FFD23F",
                         lambda q, cx, cy: f'<text x="{cx:.0f}" y="{cy + 12:.0f}" font-family="DejaVu Sans" font-weight="bold" '
                                           f'font-size="34" text-anchor="middle" fill="#333">SHHH!</text>'))
    o.append(_side_panel("R", 760, 1060, 0.12, 0.50, "#8A5A3C",
                         lambda q, cx, cy: "".join(
                             f'<rect x="{cx - 70 + k * 26:.0f}" y="{cy - 60 + (k % 2) * 6:.0f}" width="20" height="{70 - (k % 3) * 8}" '
                             f'fill="{("#E2402F", "#4FA3D9", "#7FA03A", "#FFD23F")[k % 4]}" stroke="#1B1B1B" stroke-width="3"/>' for k in range(6))))
    # filas de carteiras a fugir para o fundo (atrás das personagens)
    for row, (yb, sc) in enumerate(((1205, 0.42), (1250, 0.55), (1310, 0.72))):
        for col in (-1, 0, 1):
            cx = 540 + col * 300 * sc * 1.6
            w, h = 170 * sc, 60 * sc
            o.append(_poly([(cx - w / 2, yb), (cx + w / 2, yb), (cx + w / 2 + 14 * sc, yb + h * 0.5), (cx - w / 2 - 14 * sc, yb + h * 0.5)],
                           "#C89B62", sw=4))
            o.append(f'<rect x="{cx - w / 2:.0f}" y="{yb + h * 0.5:.0f}" width="{w:.0f}" height="{h * 1.3:.0f}" fill="#A8794A" stroke="{INK}" stroke-width="4"/>')
            o.append(f'<rect x="{cx - 22 * sc:.0f}" y="{yb + 4:.0f}" width="{44 * sc:.0f}" height="{26 * sc:.0f}" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    o.append('<defs><radialGradient id="vig2" cx="0.5" cy="0.5" r="0.75"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
             '<stop offset="1" stop-color="#3A2A10" stop-opacity=".30"/></radialGradient></defs>'
             f'<rect width="{W}" height="{H}" fill="url(#vig2)"/>')
    return "".join(o)


def sala_exame_front() -> str:
    """Primeiro plano: canto de carteira com o teste ('F' vermelho) e lápis em baixo à esquerda,
    mochila em baixo à direita, papéis no chão."""
    o = [_poly([(-40, 1700), (300, 1730), (280, H + 40), (-40, H + 40)], "#A8794A")]
    o.append(_poly([(-40, 1660), (330, 1690), (300, 1740), (-40, 1712)], "#C89B62"))
    o.append(f'<g transform="translate(70,1640) rotate(4)"><rect x="0" y="0" width="150" height="70" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>'
             '<path d="M14,22 h90 M14,38 h70 M14,54 h80" stroke="#AAA" stroke-width="4"/>'
             '<text x="116" y="56" font-family="DejaVu Sans" font-weight="bold" font-size="46" fill="#E2232E">F</text></g>')
    o.append(f'<g transform="translate(230,1690) rotate(-24)"><rect x="0" y="0" width="120" height="16" fill="#FFD23F" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M120,0 l22,8 l-22,8 z" fill="#F2C9A0" stroke="{INK}" stroke-width="4"/></g>')
    # mochila (baixo à direita)
    o.append(f'<g transform="translate(900,1640)"><rect x="0" y="0" width="160" height="200" rx="40" fill="#4FA3D9" stroke="{INK}" stroke-width="7"/>'
             f'<rect x="24" y="96" width="112" height="70" rx="18" fill="#3B86B8" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M40,0 q40,-50 80,0" fill="none" stroke="{INK}" stroke-width="10"/></g>')
    for k, (x, y, r) in enumerate(((420, 1800, -12), (610, 1860, 18), (760, 1760, 6))):
        o.append(f'<g transform="translate({x},{y}) rotate({r})"><rect x="-50" y="-30" width="100" height="62" fill="#FFFFFF" '
                 f'stroke="{INK}" stroke-width="4"/><path d="M-36,-10 h60 M-36,6 h44" stroke="#BBB" stroke-width="4"/></g>')
    return "".join(o)


SCENES = {
    "estudio_tv": (estudio_tv_back, estudio_tv_front),
    "sala_exame": (sala_exame_back, sala_exame_front),
}


def svg(name: str, layer: str) -> str:
    back, front = SCENES[name]
    return back() if layer == "back" else front()
