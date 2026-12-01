"""Life Director (v1.1, diretriz 16): vida automática OBRIGATÓRIA em todas as personagens.

Porque aumenta a retenção: o Early Exit Detector mostrou que "imagem parada" e "1.º segundo
parado" são os riscos mais frequentes (S05, S06). Uma personagem que respira, pisca, mexe o
peso e olha para quem fala nunca está parada: o olho do espetador tem sempre algo vivo.

Canais (todos determinísticos, com a semente do episódio):
  piscar · respiração · micro-movimento (deslocação + inclinação + troca de peso) · direção do olhar
"""
from __future__ import annotations

import math
from dataclasses import dataclass

from ..core.easing import smooth
from ..core.rng import SeedBank

WIDE_EYES = frozenset({"shocked", "pop", "surprised", "scared"})      # não pisca com olhos arregalados
CLOSED_EYES = frozenset({"laugh"})
FAST_BREATH = frozenset({"scared", "shocked", "pop", "fakecalm"})
NO_PUPILS = frozenset({"lexi", "stickbot"})                             # óculos escuros / visor: olha com o corpo


@dataclass(frozen=True)
class LifeFrame:
    blink: bool
    squash: tuple[float, float]       # respiração (escala a partir dos pés)
    dx: float                         # micro-movimento + troca de peso (px)
    tilt: float                       # inclinação (graus, a partir dos pés)
    gaze: float                       # deslocação das pupilas (px no desenho, + = direita)


class LifeDirector:
    version = "1.1.0"

    def __init__(self, seed: int, cast: list[str], duration_s: float, fps: int) -> None:
        self.fps = fps
        self._blinks: dict[str, set[int]] = {}
        self._params: dict[str, dict] = {}
        self._shifts: dict[str, list[tuple[float, float]]] = {}
        bank = SeedBank(seed)
        for c in cast:
            r = bank.py(f"life.{c}")
            t, frames = r.uniform(0.4, 2.0), set()
            while t < duration_s:
                f0 = int(t * fps)
                frames.update({f0 + 1, f0 + 2})
                if r.random() < 0.15:
                    frames.update({f0 + 6, f0 + 7})
                t += r.uniform(2.5, 5.0)
            self._blinks[c] = frames
            self._params[c] = {"ph1": r.uniform(0, 6.28), "ph2": r.uniform(0, 6.28), "ph3": r.uniform(0, 6.28),
                               "f1": r.uniform(0.17, 0.26), "f2": r.uniform(0.31, 0.43), "breath": r.uniform(0.22, 0.28)}
            shifts, t, side = [(0.0, 0.0)], r.uniform(1.0, 3.0), r.choice((-1, 1))
            while t < duration_s:
                shifts.append((t, side * r.uniform(2.5, 4.5)))
                side = -side
                t += r.uniform(3.0, 6.0)
            self._shifts[c] = shifts

    def frame(self, c: str, f: int, expr: str, gaze_target_dx: float, speaking: bool) -> LifeFrame:
        t = f / self.fps
        p = self._params[c]
        blink = f in self._blinks[c] and expr not in WIDE_EYES and expr not in CLOSED_EYES
        hz, amp = (0.6, 0.02) if expr in FAST_BREATH else (p["breath"], 0.012)
        b = math.sin(2 * math.pi * hz * t + p["ph3"])
        squash = (1.0 - amp * 0.4 * b, 1.0 + amp * b)
        noise = 2.0 * math.sin(2 * math.pi * p["f1"] * t + p["ph1"]) + 1.0 * math.sin(2 * math.pi * p["f2"] * t + p["ph2"])
        sh = self._shifts[c]
        i = max(j for j, (t0, _) in enumerate(sh) if t >= t0)
        t0, v = sh[i]
        prev = sh[i - 1][1] if i > 0 else 0.0
        shift = prev + (v - prev) * smooth((t - t0) / 0.45)
        tilt = 0.6 * math.sin(2 * math.pi * p["f1"] * 0.7 * t + p["ph2"])
        gaze = max(-9.0, min(9.0, gaze_target_dx))
        if c in NO_PUPILS:
            tilt += max(-1.5, min(1.5, gaze_target_dx * 0.17))
            gaze = 0.0
        if speaking:
            noise *= 0.6
        return LifeFrame(blink, squash, noise + shift, tilt, gaze)
