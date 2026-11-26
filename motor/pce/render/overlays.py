"""Elementos fixos no ecrã (não se mexem com a câmara): legenda, etiqueta de nome, CTA.

Estilo igual ao S06 aprovado (caixa branca, contorno, palavras em MAIÚSCULAS a vermelho).
"""
from __future__ import annotations

from ..core.easing import ease_out

K = "#1E1A18"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def caption(text: str, lt: float = 1.0, y: float = 110) -> tuple[str, float]:
    """Legenda de topo. Devolve (svg, y_inferior)."""
    if not text:
        return "", y
    rows: list[list[str]] = [[]]
    for w in text.split():
        if len(" ".join(rows[-1] + [w])) > 24 and rows[-1]:
            rows.append([])
        rows[-1].append(w)
    fs = 56 if len(rows) <= 2 else 48
    lh = fs * 1.25
    hgt = 60 + lh * len(rows)
    k = ease_out(lt / 0.12)
    s = 0.92 + 0.08 * k
    cy = y + hgt / 2
    o = [f'<g transform="translate(540,{cy}) scale({s:.3f}) translate(-540,{-cy})" opacity="{0.3 + 0.7 * k:.2f}">',
         f'<rect x="70" y="{y}" width="940" height="{hgt}" rx="30" fill="#fff" stroke="{K}" stroke-width="8"/>']
    for j, r in enumerate(rows):
        parts = []
        for w in r:
            core = w.strip("!.,?:")
            col = "#E2232E" if (core.isupper() and len(core) > 2) else K
            parts.append(f'<tspan fill="{col}">{esc(w)}</tspan>')
        o.append(f'<text x="540" y="{y + 30 + fs * 0.95 + j * lh:.1f}" text-anchor="middle" font-family="Poppins" '
                 f'font-weight="700" font-size="{fs}" fill="{K}">{" ".join(parts)}</text>')
    o.append("</g>")
    return "".join(o), y + hgt


def name_tag(name: str, color: str, lt: float, x: float, y: float) -> str:
    k = ease_out(lt / 0.25)
    w = len(name) * 34 + 80
    return (f'<g transform="translate({x - (w + x) * (1 - k):.1f},{y})">'
            f'<rect x="0" y="0" width="{w}" height="78" rx="18" fill="#FFFFFF" stroke="{K}" stroke-width="7"/>'
            f'<rect x="0" y="0" width="28" height="78" rx="12" fill="{color}" stroke="{K}" stroke-width="7"/>'
            f'<text x="46" y="56" font-family="Archivo Black" font-size="40" fill="{K}">{esc(name)}</text></g>')


def cta_banner(text: str, lt: float, y: float = 1380) -> str:
    """CTA por cima da ação (não é cartão parado: a cena continua por trás).
    v1.2: o texto nunca sai da faixa — parte em 2 linhas e/ou reduz a letra (regra: nada cortado)."""
    k = ease_out(lt / 0.2)
    s = 0.85 + 0.15 * k
    max_w, cw = 780.0, 0.72                     # largura útil; largura média de um carácter (Archivo Black, em fontsize)
    lines = [text]
    if len(text) * cw * 56 > max_w:
        cut = text.find("? ") + 1 if "? " in text else None
        if not cut:
            mid = len(text) // 2
            spaces = [i for i, ch in enumerate(text) if ch == " "]
            cut = min(spaces, key=lambda i: abs(i - mid)) if spaces else mid
        lines = [text[:cut].strip(), text[cut:].strip()]
    fs = min(56.0, max_w / (cw * max(len(l) for l in lines)))
    h = 140 if len(lines) == 1 else 90 + fs * 1.15 * len(lines)
    rows = "".join(f'<text x="0" y="{(i - (len(lines) - 1) / 2) * fs * 1.15 + fs * 0.38:.1f}" text-anchor="middle" '
                   f'font-family="Archivo Black" font-size="{fs:.1f}" fill="#E2232E">{esc(l)}</text>' for i, l in enumerate(lines))
    return (f'<g transform="translate(540,{y}) scale({s:.3f})" opacity="{k:.2f}">'
            f'<rect x="-430" y="{-h / 2:.1f}" width="860" height="{h:.1f}" rx="36" fill="#FFE04A" stroke="{K}" stroke-width="9"/>'
            f'{rows}</g>')
