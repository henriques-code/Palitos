"""Adaptador das personagens (CharacterRenderer, arq. 21.5) para episódios YAML.

- Carrega uma cópia ISOLADA de `rig` + `rig_plus` ("OK toque"): nada do que este adaptador
  ou um episódio faz contamina outro episódio/processo (lacuna G4).
- Lip sync com visemas Rhubarb num único sítio (antes copiado em cada script).
- Mistura de braços determinística: o resultado não depende da ordem dos fotogramas
  (corrige a causa dos 51 fotogramas diferentes do benchmark da Fase 1).
- Desenho igual ao `actor3` dos episódios S05–S07 (o padrão aprovado).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional, Union

from .isolation import fresh_modules

FOOT_Y = 544          # altura do "cartão" da personagem até aos pés (igual ao S06)
VNUM = {"X": 0.0, "A": 0.0, "B": 0.3, "C": 0.6, "D": 1.0, "E": 0.7, "F": 0.4, "G": 0.3, "H": 0.6}

Mouth = Union[float, str]


@dataclass(frozen=True)
class CharState:
    char: str
    expr: str = "neutral"
    arms: Optional[tuple[str, str]] = None       # None = braços de repouso da personagem
    legs: str = "stand"
    cx: float = 540.0
    top: float = 0.0
    scale: float = 0.95
    mouth: Mouth = 0.0
    blink: bool = False
    bob: float = 0.0                             # deslocação vertical (respiração), px
    shake: float = 0.0
    squash: tuple[float, float] = (1.0, 1.0)
    uid: str = "a"
    tilt: float = 0.0                            # graus, a partir dos pés (micro-movimento / olhar com o corpo)
    gaze: float = 0.0                            # deslocação das pupilas em px (direção do olhar)


class RigSVG:
    version = "1.0.0"

    def __init__(self) -> None:
        with fresh_modules():
            import premium
            import rig
            import rig_plus  # noqa: F401  (aplica o "toque" à cópia isolada de rig)
        self.rig, self.premium = rig, premium
        self._install_visemes()
        self.chars = tuple(rig.CHARS)
        self.expressions = tuple(rig.E)

    # ------------------------------------------------------------------ visemas
    def _install_visemes(self) -> None:
        rig, K = self.rig, self.premium.K
        orig = rig._mouth

        def mouth(mx, my, kind, m=0.0, sc=1.0, inner="#3A1A16"):
            if not isinstance(m, str):
                return orig(mx, my, kind, m, sc, inner)
            s = sc
            shapes = {
                "A": f'<path d="M{mx-26*s},{my+4*s} q{26*s},{4*s} {52*s},0" stroke="{K}" stroke-width="11" fill="none" stroke-linecap="round"/>',
                "B": f'<rect x="{mx-28*s}" y="{my-4*s}" width="{56*s}" height="{20*s}" rx="{9*s}" fill="{inner}" stroke="{K}" stroke-width="8"/><rect x="{mx-22*s}" y="{my-1*s}" width="{44*s}" height="{7*s}" fill="#fff"/>',
                "C": f'<ellipse cx="{mx}" cy="{my+8*s}" rx="{30*s}" ry="{18*s}" fill="{inner}" stroke="{K}" stroke-width="8"/><ellipse cx="{mx}" cy="{my+18*s}" rx="{16*s}" ry="{6*s}" fill="#E0566A"/>',
                "D": f'<ellipse cx="{mx}" cy="{my+14*s}" rx="{36*s}" ry="{30*s}" fill="{inner}" stroke="{K}" stroke-width="8"/><path d="M{mx-26*s},{my-6*s} h{52*s}" stroke="#fff" stroke-width="{9*s}"/><ellipse cx="{mx}" cy="{my+32*s}" rx="{20*s}" ry="{8*s}" fill="#E0566A"/>',
                "E": f'<ellipse cx="{mx}" cy="{my+10*s}" rx="{22*s}" ry="{22*s}" fill="{inner}" stroke="{K}" stroke-width="8"/>',
                "F": f'<ellipse cx="{mx}" cy="{my+8*s}" rx="{14*s}" ry="{15*s}" fill="{inner}" stroke="{K}" stroke-width="11"/>',
                "G": f'<ellipse cx="{mx}" cy="{my+6*s}" rx="{27*s}" ry="{12*s}" fill="{inner}" stroke="{K}" stroke-width="8"/><path d="M{mx-20*s},{my+1*s} h{40*s}" stroke="#fff" stroke-width="{8*s}"/>',
                "H": f'<ellipse cx="{mx}" cy="{my+10*s}" rx="{27*s}" ry="{19*s}" fill="{inner}" stroke="{K}" stroke-width="8"/><ellipse cx="{mx}" cy="{my+2*s}" rx="{12*s}" ry="{7*s}" fill="#E0566A"/>',
            }
            return shapes.get(m) or orig(mx, my, kind, 0.0, sc, inner)

        rig._mouth = mouth

    # ------------------------------------------------------------------ braços
    def arms_mix(self, a: str, b: str, t: float) -> str:
        """Mistura determinística de duas posições de braço (t quantizado a 1/20)."""
        rig = self.rig
        q = max(0, min(20, int(t * 20)))
        if q == 0 or a == b:
            return a
        if q == 20:
            return b
        key = f"pce_{a}_{b}_{q}"
        if key not in rig.ARMS:
            tq = q / 20
            A, B = rig.ARMS[a], rig.ARMS[b]
            rig.ARMS[key] = [(p[0] + (r[0] - p[0]) * tq, p[1] + (r[1] - p[1]) * tq) for p, r in zip(A, B)]
            if (tq > 0.5 and b in rig.FRONT) or (tq <= 0.5 and a in rig.FRONT):
                rig.FRONT.add(key)
        return key

    def idle_arms(self, char: str) -> tuple[str, str]:
        return tuple(self.rig.CHARS[char]["idle"])

    def validate(self, st: CharState) -> None:
        if st.char not in self.rig.CHARS:
            raise ValueError(f"personagem desconhecida: {st.char}")
        if st.expr not in self.rig.E:
            raise ValueError(f"expressão desconhecida: {st.expr} (disponíveis: {', '.join(sorted(self.rig.E))})")
        for k in st.arms or ():
            if k not in self.rig.ARMS:
                raise ValueError(f"braço desconhecido: {k}")
        if st.legs not in self.rig.LEGS:
            raise ValueError(f"pernas desconhecidas: {st.legs}")

    # ------------------------------------------------------------------ desenho
    def inner(self, st: CharState) -> str:
        """Desenho da personagem sem a transformação de posição/vida (para exportar para o Remotion)."""
        rig = self.rig
        self.validate(st)
        C = rig.CHARS[st.char]
        arms = st.arms or tuple(C["idle"])
        m = st.mouth
        if C.get("robot") and isinstance(m, str):
            m = VNUM.get(m, 0.0)
        b, hands, jy = rig.body(st.char, 0, 322, arms, st.legs)
        hx, hy = 0, C["hyo"]
        behind = C["acc"](hx, hy, st.expr, False) if C["acc"] else ""
        f = rig.face(st.char, self.expr_with_gaze(st.expr, st.gaze), hx, hy, m, st.uid, back=False, blink=st.blink)
        pr = rig.props(st.char, hands, arms, 322, 0)
        return f'<g transform="translate(0,{jy})">{behind}{b}{pr}{f}</g>'

    def draw(self, st: CharState) -> str:
        rig = self.rig
        self.validate(st)
        C = rig.CHARS[st.char]
        arms = st.arms or tuple(C["idle"])
        m = st.mouth
        if C.get("robot") and isinstance(m, str):
            m = VNUM.get(m, 0.0)
        b, hands, jy = rig.body(st.char, 0, 322, arms, st.legs)
        hx, hy = 0, C["hyo"]
        behind = C["acc"](hx, hy, st.expr, False) if C["acc"] else ""
        f = rig.face(st.char, self.expr_with_gaze(st.expr, st.gaze), hx, hy, m, st.uid, back=False, blink=st.blink)
        pr = rig.props(st.char, hands, arms, 322, 0)
        sqx, sqy = st.squash
        inner = f'<g transform="translate(0,{jy})">{behind}{b}{pr}{f}</g>'
        return (f'<g transform="translate({st.cx + st.shake:.1f},{st.top + st.bob:.1f}) scale({st.scale}) '
                f'translate(0,{FOOT_Y}) rotate({st.tilt:.2f}) scale({sqx:.4f},{sqy:.4f}) translate(0,{-FOOT_Y})">{inner}</g>')

    # ------------------------------------------------------------------ olhar
    def expr_with_gaze(self, expr: str, gaze: float) -> str:
        """Expressão com as pupilas deslocadas `gaze` px (quantizado a 1 px). Cria uma variante na cópia isolada do rig."""
        g = int(round(max(-9, min(9, gaze))))
        if g == 0:
            return expr
        key = f"{expr}@g{g}"
        E = self.rig.E
        if key not in E:
            base = dict(E[expr])
            px, py = base.get("pup", (0, 0))
            base["pup"] = (max(-12, min(12, px + g)), py)
            E[key] = base
            if expr in getattr(self.rig, "EXPR_PT", {}):
                self.rig.EXPR_PT[key] = self.rig.EXPR_PT[expr]
        return key

    # ------------------------------------------------------------------ caixa real (Framing Guard)
    def bbox(self, st: CharState, res: float = 0.25) -> tuple[float, float, float, float]:
        """Caixa (x0, y0, x1, y1) no mundo, medida pelo desenho (alfa) a resolução reduzida, com cache."""
        # A caixa mede-se na pose base (sem respiração, inclinação nem boca) e alarga-se por uma margem
        # analítica que cobre a vida automática. Assim a cache acerta quase sempre (rápido) e é conservadora.
        key = (st.char, self._base_expr(st.expr), st.arms, st.legs, round(st.scale, 3), round(st.top))
        cache = self.__dict__.setdefault("_bbox_cache", {})
        if key not in cache:
            from ..render import rsvg_lib
            import numpy as np
            W, H = 1080, 1920
            probe = CharState(st.char, self._base_expr(st.expr), st.arms, st.legs, W / 2, st.top, st.scale, 0.0,
                              False, 0.0, 0.0, (1.0, 1.0), "bb", 0.0, 0.0)
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
                   f'{self.defs()}{self.draw(probe)}</svg>')
            w, h = int(W * res), int(H * res)
            if rsvg_lib.available():
                a = rsvg_lib.svg_to_premult_bgra(svg, w, h)[..., 3]
            else:
                from ..render.rsvg import svg_to_array
                a = svg_to_array(svg, w, h, "RGBA")[..., 3]
            ys, xs = np.nonzero(a > 8)
            if len(xs) == 0:
                raise ValueError(f"{st.char}: desenho vazio ao medir a caixa")
            cache[key] = (xs.min() / res - W / 2 - 2, ys.min() / res - 2, (xs.max() + 1) / res - W / 2 + 2, (ys.max() + 1) / res + 2)
        x0, y0, x1, y1 = cache[key]
        hgt = y1 - y0
        mx = hgt * math.sin(math.radians(abs(st.tilt) + 0.5)) + 6      # inclinação a partir dos pés
        my = hgt * (abs(st.squash[1] - 1.0) + 0.01) + 6                 # respiração + boca aberta
        return (x0 + st.cx + st.shake - mx, y0 + st.bob - my, x1 + st.cx + st.shake + mx, y1 + st.bob + 2)

    def _base_expr(self, expr: str) -> str:
        return expr.split("@g", 1)[0]

    def shadow(self, cx: float, floor_y: float, scale: float) -> str:
        return f'<ellipse cx="{cx:.0f}" cy="{floor_y + 12:.0f}" rx="{130 * scale:.0f}" ry="16" fill="#00000030"/>'

    def defs(self) -> str:
        return self.premium.defs() + self.rig.RINGGLOW

    @staticmethod
    def top_for_floor(floor_y: float, scale: float) -> float:
        return floor_y - scale * FOOT_Y

    @staticmethod
    def height_px(scale: float) -> float:
        """Altura aproximada da personagem de pé (pés → topo da cabeça) para o enquadramento."""
        return scale * (FOOT_Y - 20)
