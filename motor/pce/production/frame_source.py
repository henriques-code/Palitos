"""Fonte de fotogramas de um episódio YAML (v1.1): compositor por camadas + vida obrigatória + Framing Guard.

Por fotograma:
  1. estado de cada personagem (expressão/braços do guião) + VIDA automática obrigatória
     (piscar, respiração, micro-movimento, olhar) — diretriz 16;
  2. câmara pedida pelo beat → corrigida pelo Framing Guard para nada protegido ficar cortado
     (personagens, contadores, temporizadores, objetos e adereços-chave) — diretriz 17;
  3. cenário (cache PNG) recortado pela câmara + personagens/widgets/legendas em SVG vetorial.
"""
from __future__ import annotations

import io
import json
import math
import os
import re
from dataclasses import dataclass

import numpy as np
from PIL import Image

from .. import rules
from ..adapters.rig_adapter import CharState, RigSVG
from ..adapters.scenery_adapter import Scenery
from ..core import easing
from ..render import overlays, rsvg_lib
from ..render.rsvg import svg_to_png
from . import framing_guard, retention as rt, widgets as wg
from .episode import EpisodeSpec, load_spec
from .life import LifeDirector

# PCE_RASTER=cli força o rsvg-convert (ex.: comparar com episódios antigos fotograma a fotograma)
USE_LIB = os.environ.get("PCE_RASTER", "lib") == "lib" and rsvg_lib.available()

NAME_COLOR = {"matchy": "#E3402F", "olive": "#7FA03A", "grandpa": "#8A5A3C", "gus": "#C2B66E",
              "stickbot": "#9AA6B5", "lagzilla": "#4B2E83", "lexi": "#FF7EB6"}
_TIME = re.compile(r"^(?P<id>[A-Za-z0-9_]+)(?P<end>\.end)?(?P<off>[+-]\d+(\.\d+)?)?$")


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
        self._seg_by_id = {s["id"]: s for s in self.segments}
        self.duration_s = float(tl["DUR"])
        self.fps = spec.fps
        self.n_frames = int(self.duration_s * self.fps)
        self.size = (rules.WIDTH, rules.HEIGHT)
        self.rig = RigSVG()
        self.scenery = Scenery()
        self.scene = self.scenery.info(spec.environment)
        self.floor = self.scene.floor_y
        back = self.scenery.layer(spec.environment, "back", spec.night)
        self._bg = Image.fromarray(back).convert("RGB")
        self._bg_scale = back.shape[1] / rules.WIDTH
        self._agenda = self._build_agenda()
        self.life = LifeDirector(spec.seed, list(spec.cast), self.duration_s, self.fps)
        self.widgets = wg.parse(spec.widgets, self.resolve_time)
        self.top = self.rig.top_for_floor(self.floor, spec.scale)
        self.guard = framing_guard.GuardStats(unregistered_scene_props=not self.scene.key_props)
        self._validate_framing()
        # Correções do Retention Director (v1.2), decididas antes do render e gravadas em retention.json
        self.retention: list = rt.load(out_dir)

    # ------------------------------------------------------------------ tempos "b3", "b3.end", "b3+0.5"
    def resolve_time(self, v) -> float:
        if isinstance(v, (int, float)):
            return float(v)
        m = _TIME.match(str(v).strip())
        if not m or m["id"] not in self._seg_by_id:
            raise ValueError(f"tempo inválido {v!r} (usar segundos, 'b3', 'b3.end' ou 'b3+0.5')")
        seg = self._seg_by_id[m["id"]]
        t = seg["t1"] if m["end"] else seg["t0"]
        return t + float(m["off"] or 0)

    # ------------------------------------------------------------------ preparação
    def _build_agenda(self) -> dict:
        ag = {c: [(-99.0, "neutral", None, "stand")] for c in self.spec.cast}
        for b in self.spec.beats:
            t0 = self._seg_by_id[b.id]["t0"]
            for c in self.spec.cast:
                _, e, a, l = ag[c][-1]
                e2, a2, l2 = b.expr.get(c, e), b.arms.get(c, a), b.legs.get(c, l)
                if (e2, a2, l2) != (e, a, l):
                    ag[c].append((t0, e2, a2, l2))
        return ag

    def _validate_framing(self) -> None:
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
        min_gap = 300 * self.spec.scale
        for a, b in zip(xs, xs[1:]):
            if b - a < min_gap:
                raise ValueError(f"personagens a {b - a:.0f} px uma da outra (mínimo {min_gap:.0f}): sobrepõem-se (correção 33)")
        if self.floor > rules.UI_BOTTOM_Y:
            raise ValueError("a linha do chão está abaixo de y=1600 (zona da UI das apps)")

    # ------------------------------------------------------------------ estado no tempo t
    def _seg(self, t: float) -> dict:
        cur = self.segments[0]
        for s in self.segments:
            if t >= s["t0"]:
                cur = s
        return cur

    def _beat(self, seg: dict):
        return next((b for b in self.spec.beats if b.id == seg["id"]), None)

    def _fixes(self, t: float, kind: str | None = None, char: str | None = None):
        return [x for x in self.retention if x.t0 <= t < x.t1 and (kind is None or x.kind == kind)
                and (char is None or x.char == char)]

    def _state(self, c: str, t: float):
        ag = self._agenda[c]
        i = max(j for j, item in enumerate(ag) if t >= item[0])
        t0, e, a, l = ag[i]
        prev = ag[i - 1][2] if i > 0 else a
        idle = self.rig.idle_arms(c)
        a, prev = a or idle, prev or idle
        k = easing.smooth((t - t0) / 0.2)
        arms = (self.rig.arms_mix(prev[0], a[0], k), self.rig.arms_mix(prev[1], a[1], k))
        return e, arms, l

    def _mouth(self, seg: dict, c: str, t: float):
        vis = seg.get("vis", {}).get(c)
        if not vis:
            return 0.0
        rt = t - seg["talk0"]
        for a, b, v in vis:
            if a <= rt < b:
                return v
        return 0.0

    def _gaze_target(self, c: str, seg: dict, beat) -> float:
        x = float(self.spec.cast[c]["x"])
        target = beat.look.get(c) if beat else None
        if target is None:
            who = seg.get("who")
            target = who if who and who != c else "camera"
        if seg.get("cta") or target == "camera":
            return 0.0
        if target in self.spec.cast:
            return (float(self.spec.cast[target]["x"]) - x) / 300 * 8
        return 0.0

    def _camera_request(self, seg: dict, t: float) -> tuple[float, float, float]:
        fx, fy, z = self._camera_script(seg, t)
        for c in self._fixes(t, "cut"):
            fx, z = float(self.spec.cast[c.char]["x"]), 1.04
        for p in self._fixes(t, "push"):
            z += p.zoom * easing.smooth((t - p.t0) / 0.3)
        return fx, fy, min(rules.MAX_ZOOM, z)

    def _camera_script(self, seg: dict, t: float) -> tuple[float, float, float]:
        beat = self._beat(seg)
        cam = beat.camera if beat else "full"
        focus = (beat.focus or beat.who) if beat else None
        fx = float(self.spec.cast[focus]["x"]) if focus in self.spec.cast else rules.WIDTH / 2
        fy = self.floor - 280
        k = (t - seg["t0"]) / max(1e-6, seg["t1"] - seg["t0"])
        if seg is self.segments[0] and t < 0.6:
            # "Hook punch" (Early Exit: 1.º segundo parado): entrada rápida de 2,5% nos primeiros 0,6 s,
            # depois continua o plano pedido. Pergunta da diretriz 4: o olho tem movimento logo no 1.º fotograma.
            base = 1.0 + 0.03 * easing.smooth(k) if cam == "push" else (1.04 if cam == "snap" else 1.0)
            punch = 0.025 * (1 - easing.ease_out(t / 0.6))
            return fx, fy, min(rules.MAX_ZOOM, base + punch)
        if cam == "push":
            return fx, fy, 1.0 + 0.03 * easing.smooth(k)
        if cam == "snap":
            return fx, fy, 1.04
        return rules.WIDTH / 2, rules.HEIGHT / 2, 1.0

    def plan(self, f: int):
        """Estados das personagens + janela de câmara já validada pelo Framing Guard."""
        t = f / self.fps
        seg = self._seg(t)
        beat = self._beat(seg)
        states, boxes = [], []
        for i, (c, cfg) in enumerate(self.spec.cast.items()):
            e, arms, legs = self._state(c, t)
            take = 0.0
            for x in self._fixes(t, char=c):
                if x.kind == "reaction":
                    e = x.expr or e
                    p = (t - x.t0) / rt.TAKE_S
                    if p < 1.0:
                        take = x.take_px * math.sin(math.pi * p)
                elif x.kind == "pose" and x.arms:
                    k = easing.smooth((t - x.t0) / 0.2)
                    arms = (self.rig.arms_mix(arms[0], x.arms[0], k), self.rig.arms_mix(arms[1], x.arms[1], k))
            m = self._mouth(seg, c, t)
            speaking = m not in (0.0, "X") and seg.get("who") == c
            if speaking and arms[1] in ("talk", "down"):
                arms = (arms[0], self.rig.arms_mix("talk", "down", 0.5 + 0.5 * math.sin(t * 6)))
            life = self.life.frame(c, f, e, self._gaze_target(c, seg, beat), speaking)
            bob = -(3 * (1.0 if isinstance(m, str) and m not in ("X", "A") else 0.0))
            top = self.top - take
            if beat and c in beat.hop:
                p = min(1.0, (t - seg["t0"]) / 0.6)
                top -= 90 * math.sin(math.pi * p)
                legs = "jump" if 0.1 < p < 0.9 else legs
            st = CharState(c, e, arms, legs, float(cfg["x"]) + life.dx, top, self.spec.scale, m, life.blink, bob,
                           0.0, life.squash, uid=f"{c}{i}", tilt=life.tilt, gaze=life.gaze)
            states.append(st)
            boxes.append(self.rig.bbox(st))
        boxes += [(w.box[0], w.box[1], w.box[0] + w.box[2], w.box[1] + w.box[3]) for w in self.widgets]
        boxes += [(x, y, x + w, y + h) for (x, y, w, h) in self.scene.key_props.values()]
        boxes += [(x, y, x + w, y + h) for (x, y, w, h) in self.spec.protect.values()]
        fx, fy, z = self._camera_request(seg, t)
        win = framing_guard.solve(fx, fy, z, boxes, self.guard, f)
        return t, seg, states, win

    # ------------------------------------------------------------------ desenho
    def frame_svg_chars(self, f: int) -> tuple[str, tuple[float, float, float, float]]:
        t, seg, states, (x0, y0, vw, vh) = self.plan(f)
        W, H = rules.WIDTH, rules.HEIGHT
        world = [w.svg(t) for w in self.widgets]
        for st in states:
            world.append(self.rig.shadow(st.cx, self.floor, self.spec.scale))
            world.append(self.rig.draw(st))
        for x in self._fixes(t, "fx"):
            st = next(s for s in states if s.char == x.char)
            world.append(_fx_svg(x.fx, st.cx + 70 * self.spec.scale, st.top - 20, t - x.t0))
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
        if USE_LIB:
            return rsvg_lib.over(np.asarray(bg), rsvg_lib.svg_to_premult_bgra(svg, rules.WIDTH, rules.HEIGHT))
        fg = Image.open(io.BytesIO(svg_to_png(svg, rules.WIDTH, rules.HEIGHT))).convert("RGBA")
        bg = bg.convert("RGBA")
        bg.alpha_composite(fg)
        return np.asarray(bg.convert("RGB"))

    def frame_gray_proxy(self, f: int, size: tuple[int, int] = (270, 480)) -> np.ndarray:
        """Fotograma em cinzento a baixa resolução (mesma escala das métricas de píxeis) para o Retention Director."""
        svg, (x0, y0, vw, vh) = self.frame_svg_chars(f)
        s = self._bg_scale
        bg = self._bg.resize(size, Image.BILINEAR, box=(x0 * s, y0 * s, (x0 + vw) * s, (y0 + vh) * s))
        if USE_LIB:
            rgb = rsvg_lib.over(np.asarray(bg), rsvg_lib.svg_to_premult_bgra(svg, *size))
        else:
            fg = Image.open(io.BytesIO(svg_to_png(svg, *size))).convert("RGBA")
            b2 = bg.convert("RGBA"); b2.alpha_composite(fg); rgb = np.asarray(b2.convert("RGB"))
        return np.asarray(Image.fromarray(rgb).convert("L"), np.float32) / 255.0

    # ------------------------------------------------------------------ verificação antes do render (main)
    def dry_run(self) -> dict:
        """Passa por todos os fotogramas sem rasterizar: relatório do Framing Guard + cobertura de vida."""
        alive, total, prev = 0, 0, {}
        for f in range(self.n_frames):
            _, _, states, _ = self.plan(f)
            for st in states:
                sig = (st.blink, round(st.squash[1], 4), round(st.cx, 2), round(st.tilt, 2), st.gaze, st.expr, st.arms)
                if st.char in prev:
                    total += 1
                    alive += prev[st.char] != sig
                prev[st.char] = sig
        return {"framing": self.guard.to_json(), "life_alive_fraction": round(alive / max(1, total), 4),
                "life_director": self.life.version, "scene_approved": self.scene.approved,
                "widgets": [w.id for w in self.widgets]}


def _fx_svg(kind: str, x: float, y: float, lt: float) -> str:
    """Acento visual do Retention Director: '!' , '?' ou gota de suor, com entrada elástica."""
    k = min(1.0, lt / 0.22)
    sc = 1.25 * easing.ease_out(k) if k < 1 else 1.0 + 0.04 * math.sin(lt * 9)
    if kind == "sweat":
        body = ('<path d="M0,-34 C14,-12 18,0 0,12 C-18,0 -14,-12 0,-34 Z" fill="#7EC8F2" stroke="#1B1B1B" '
                'stroke-width="4"/><ellipse cx="-5" cy="-2" rx="4" ry="6" fill="#FFFFFF" opacity="0.8"/>')
    else:
        body = (f'<text x="0" y="0" font-family="DejaVu Sans" font-weight="bold" font-size="78" text-anchor="middle" '
                f'fill="#FFD23F" stroke="#1B1B1B" stroke-width="6" paint-order="stroke">{kind}</text>')
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({sc:.3f})">{body}</g>'
