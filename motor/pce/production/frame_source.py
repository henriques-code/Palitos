"""Fonte de fotogramas de um episódio YAML: compositor por camadas (arq. 14.1, v1.0).

Por fotograma:
  cenário (cache PNG, desenhado 1 vez)  → recorte da câmara (numpy/Pillow, sobreamostrado)
  + personagens e legendas (SVG vetorial, 1 chamada rsvg com fundo transparente)
  = fotograma RGB

A vida básica (piscar com intervalos aleatórios com semente, respiração, gesto ao falar,
transição de braços de 0,2 s) é feita aqui na v1.0; passa para o Life Director na v1.1.
"""
from __future__ import annotations

import io
import json
import math
import os
from dataclasses import dataclass

import numpy as np
from PIL import Image

from .. import rules
from ..adapters.rig_adapter import CharState, RigSVG
from ..adapters.scenery_adapter import SUPERSAMPLE, Scenery
from ..core import easing
from ..core.rng import SeedBank
from ..render import overlays
from ..render import rsvg_lib
from ..render.rsvg import svg_to_png
from .episode import EpisodeSpec, load_spec

# PCE_RASTER=cli força o rsvg-convert (ex.: comparar com episódios antigos fotograma a fotograma)
USE_LIB = os.environ.get("PCE_RASTER", "lib") == "lib" and rsvg_lib.available()

NAME_COLOR = {"matchy": "#E3402F", "olive": "#7FA03A", "grandpa": "#8A5A3C", "gus": "#C2B66E",
              "stickbot": "#9AA6B5", "lagzilla": "#4B2E83", "lexi": "#FF7EB6"}


@dataclass(frozen=True)
class YamlSpec:
    """Receita picklable (cada processo de render constrói a sua fonte)."""
    episode_yaml: str
    out_dir: str

    def build(self) -> "YamlFrameSource":
        return YamlFrameSource(load_spec(self.episode_yaml), self.out_dir)


class YamlFrameSource:
    def __init__(self, spec: EpisodeSpec, out_dir: str) -> None:
        self.spec = spec
        with open(os.path.join(out_dir, "timeline.json"), encoding="utf-8") as f:
            tl = json.load(f)
        self.segments = tl["timeline"]
        self.duration_s = float(tl["DUR"])
        self.fps = spec.fps
        self.n_frames = int(self.duration_s * self.fps)
        self.size = (rules.WIDTH, rules.HEIGHT)
        self.rig = RigSVG()
        self.scenery = Scenery()
        self.floor = self.scenery.floor_y
        back = self.scenery.layer(spec.environment, "back", spec.night)
        self._bg = Image.fromarray(back).convert("RGB")
        self._bg_scale = back.shape[1] / rules.WIDTH
        self._agenda = self._build_agenda()
        self._blinks = self._build_blinks()
        self.top = self.rig.top_for_floor(self.floor, spec.scale)
        self._validate_framing()

    # ------------------------------------------------------------------ preparação
    def _build_agenda(self) -> dict:
        """Por personagem: lista de (t0, expr, arms, legs) a partir dos beats (valores herdados)."""
        ag = {c: [(-99.0, "neutral", None, "stand")] for c in self.spec.cast}
        by_id = {s["id"]: s for s in self.segments}
        for b in self.spec.beats:
            t0 = by_id[b.id]["t0"]
            for c in self.spec.cast:
                _, e, a, l = ag[c][-1]
                e2, a2, l2 = b.expr.get(c, e), b.arms.get(c, a), b.legs.get(c, l)
                if (e2, a2, l2) != (e, a, l):
                    ag[c].append((t0, e2, a2, l2))
        return ag

    def _build_blinks(self) -> dict:
        out = {}
        for c in self.spec.cast:
            r = SeedBank(self.spec.seed).py(f"life.blink.{c}")
            t, frames = r.uniform(0.5, 2.0), set()
            while t < self.duration_s:
                f0 = int(t * self.fps)
                frames.update({f0 + 1, f0 + 2})                      # 4 fotogramas: abrir-fechado-fechado-abrir
                if r.random() < 0.15:
                    frames.update({f0 + 6, f0 + 7})                  # duplo piscar
                t += r.uniform(2.5, 5.0)
            out[c] = frames
        return out

    def _validate_framing(self) -> None:
        """Portões de enquadramento estáticos (o Framing Guard completo chega na v1.1)."""
        h = self.rig.height_px(self.spec.scale)
        frac = h / rules.HEIGHT
        if not (rules.CHAR_HEIGHT_MIN_FRAC - 0.01 <= frac <= rules.CHAR_HEIGHT_MAX_FRAC + 0.01):
            raise ValueError(f"altura das personagens {frac:.0%} fora de 25–30% (scale={self.spec.scale})")
        for c, cfg in self.spec.cast.items():
            x = float(cfg["x"])
            half = 170 * self.spec.scale
            if x - half < rules.SIDE_MARGIN_PX or x + half > rules.WIDTH - rules.SIDE_MARGIN_PX:
                raise ValueError(f"{c} em x={x:.0f} fica fora da margem lateral de {rules.SIDE_MARGIN_PX} px")
        xs = sorted(float(cfg["x"]) for cfg in self.spec.cast.values())
        min_gap = 300 * self.spec.scale            # largura da cabeça mais larga (~2×150) × escala
        for a, b in zip(xs, xs[1:]):
            if b - a < min_gap:
                raise ValueError(f"personagens a {b - a:.0f} px uma da outra (mínimo {min_gap:.0f}): "
                                 "sobrepõem-se (correção 33)")
        if self.floor > rules.UI_BOTTOM_Y:
            raise ValueError("a linha do chão está abaixo de y=1600 (zona da UI das apps)")

    # ------------------------------------------------------------------ estado no tempo t
    def _seg(self, t: float) -> dict:
        cur = self.segments[0]
        for s in self.segments:
            if t >= s["t0"]:
                cur = s
        return cur

    def _state(self, c: str, t: float):
        ag = self._agenda[c]
        i = max(j for j, item in enumerate(ag) if t >= item[0])
        t0, e, a, l = ag[i]
        prev = ag[i - 1][2] if i > 0 else a
        idle = self.rig.idle_arms(c)
        a, prev = a or idle, prev or idle
        k = easing.smooth((t - t0) / 0.2)
        arms = (self.rig.arms_mix(prev[0], a[0], k), self.rig.arms_mix(prev[1], a[1], k))
        return e, arms, l, t0

    def _mouth(self, seg: dict, c: str, t: float):
        vis = seg.get("vis", {}).get(c)
        if not vis:
            return 0.0
        rt = t - seg["talk0"]
        for a, b, v in vis:
            if a <= rt < b:
                return v
        return 0.0

    def _camera(self, seg: dict, t: float) -> tuple[float, float, float]:
        beat = next((b for b in self.spec.beats if b.id == seg["id"]), None)
        cam = beat.camera if beat else "full"
        focus = (beat.focus or beat.who) if beat else None
        fx = float(self.spec.cast[focus]["x"]) if focus in self.spec.cast else rules.WIDTH / 2
        fy = self.floor - 280
        k = (t - seg["t0"]) / max(1e-6, seg["t1"] - seg["t0"])
        if cam == "push":
            z = 1.0 + 0.03 * easing.smooth(k)
        elif cam == "snap":
            z = 1.04
        else:
            z, fx, fy = 1.0, rules.WIDTH / 2, rules.HEIGHT / 2
        return fx, fy, rules.clamp_zoom(z)

    # ------------------------------------------------------------------ desenho
    def frame_svg_chars(self, f: int) -> tuple[str, tuple[float, float, float, float]]:
        t = f / self.fps
        seg = self._seg(t)
        W, H = rules.WIDTH, rules.HEIGHT
        fx, fy, z = self._camera(seg, t)
        vw, vh = W / z, H / z
        x0 = min(max(fx - vw / 2, 0), W - vw)
        y0 = min(max(fy - vh / 2, 0), H - vh)
        beat = next((b for b in self.spec.beats if b.id == seg["id"]), None)
        world = []
        for i, (c, cfg) in enumerate(self.spec.cast.items()):
            e, arms, legs, t0 = self._state(c, t)
            m = self._mouth(seg, c, t)
            speaking = m not in (0.0, "X") and seg.get("who") == c
            if speaking and arms[1] in ("talk", "down"):
                arms = (arms[0], self.rig.arms_mix("talk", "down", 0.5 + 0.5 * math.sin(t * 6)))
            bob = -3 * math.sin(t * 2.4 + i * 1.3) - (3 * (1.0 if isinstance(m, str) and m not in ("X", "A") else 0.0))
            squash, top = (1.0, 1.0), self.top
            if beat and c in beat.hop:
                p = min(1.0, (t - seg["t0"]) / 0.6)
                top -= 90 * math.sin(math.pi * p)
                legs = "jump" if 0.1 < p < 0.9 else legs
            blink = f in self._blinks[c] and e not in ("shocked", "pop", "laugh")
            x = float(cfg["x"])
            world.append(self.rig.shadow(x, self.floor, self.spec.scale))
            world.append(self.rig.draw(CharState(c, e, arms, legs, x, top, self.spec.scale, m, blink, bob,
                                                 0.0, squash, uid=f"{c}{i}")))
        o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
             self.rig.defs(),
             f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="{x0:.1f} {y0:.1f} {vw:.1f} {vh:.1f}">',
             "".join(world), "</svg>"]
        lt = t - seg["t0"]
        bottom = 110
        if seg.get("en"):
            cap, bottom = overlays.caption(seg["en"], lt)
            o.append(cap)
        if seg.get("who"):
            o.append(overlays.name_tag(seg["who"].upper(), NAME_COLOR.get(seg["who"], "#888"), lt, 70, bottom + 14))
        if seg.get("cta"):
            o.append(overlays.cta_banner(seg["cta"], lt))
        o.append("</svg>")
        return "".join(o), (x0, y0, vw, vh)

    def frame_rgb(self, f: int) -> np.ndarray:
        svg, (x0, y0, vw, vh) = self.frame_svg_chars(f)
        s = self._bg_scale
        bg = self._bg.resize((rules.WIDTH, rules.HEIGHT), Image.BILINEAR,
                             box=(x0 * s, y0 * s, (x0 + vw) * s, (y0 + vh) * s))
        if USE_LIB:     # librsvg dentro do processo: sem arranque do rsvg-convert nem PNG pelo meio
            return rsvg_lib.over(np.asarray(bg), rsvg_lib.svg_to_premult_bgra(svg, rules.WIDTH, rules.HEIGHT))
        fg = Image.open(io.BytesIO(svg_to_png(svg, rules.WIDTH, rules.HEIGHT))).convert("RGBA")
        bg = bg.convert("RGBA")
        bg.alpha_composite(fg)
        return np.asarray(bg.convert("RGB"))
