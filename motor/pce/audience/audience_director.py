"""Audience Director (arq. 29, 33; diretrizes 12 e 13): o "espetador de teste".

Avalia 4 janelas (0–2 s, 2–5 s, 5–10 s, recompensa final), calcula um índice de atenção
(MODELO, não previsão de views) e corre o Early Exit Detector.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict

import numpy as np

from .. import rules
from ..metrics import pixel as px
from ..metrics.scores import at_least, at_most
from ..story.card import StoryCard
from .early_exit import detect


def _covered(spans: list[tuple[float, float]], a: float, b: float) -> float:
    """Fração de [a,b] coberta pela união de spans."""
    if b <= a:
        return 0.0
    tot, cur = 0.0, a
    for s0, s1 in sorted(spans):
        s0, s1 = max(s0, cur), min(s1, b)
        if s1 > s0:
            tot += s1 - s0
            cur = s1
    return tot / (b - a)


def _loop_spans(card: StoryCard, duration: float) -> list[tuple[float, float]]:
    sp = [(l.open, l.close if l.close is not None else duration) for l in card.loops]
    if card.device_span:
        sp.append(tuple(card.device_span))
    return sp


def _quiet_in(motion: np.ndarray, fps: int, a: float, b: float) -> float:
    seg = motion[int(a * fps): int(b * fps)]
    if len(seg) == 0:
        return 0.0
    q, _ = px.longest_quiet(np.concatenate([[1.0], seg]), fps)
    return q


def window_score(name: str, a: float, b: float, card: StoryCard, story: dict, segments: list[dict],
                 motion: np.ndarray, fps: int, duration: float) -> dict:
    loops = _loop_spans(card, duration)
    info = [t for t in story["info_events"] if a <= t < b]
    talk = [(s["talk0"], s["talk1"]) for s in segments if "talk0" in s]
    seg = motion[int(a * fps): int(b * fps)]
    active = (seg >= px.SIGNIFICANT).astype(float)
    t_axis = a + np.arange(len(seg)) / fps
    for t0, t1 in talk:
        active[(t_axis >= t0) & (t_axis < t1)] = 1.0
    comps = {
        "informação nova": at_least(len(info) / ((b - a) / 2.5), 0.0, 1.0),
        "pergunta em aberto": _covered(loops, a, b),
        "sem imagem parada": at_most(_quiet_in(motion, fps, a, b), rules.TARGET_STATIC_S, 2.5),
        "fala ou ação": float(active.mean()) if len(active) else 0.0,
        "dispositivo de progresso": _covered([tuple(card.device_span)], a, b) if card.device_span else 0.0,
    }
    w = {"informação nova": 25, "pergunta em aberto": 25, "sem imagem parada": 25, "fala ou ação": 15, "dispositivo de progresso": 10}
    if name == "0-2s":
        comps = {
            "rosto no fotograma 0": 1.0 if card.face_frame0 else 0.0,
            "conflito até 1 s": at_most(story["first_loop_open_s"], 1.0, 3.0),
            "1.ª fala até 0,5 s": at_most(min((t for t, _ in talk), default=99), 0.5, 2.0),
            "legenda no fotograma 0": 1.0 if card.caption_frame0 else 0.0,
            "movimento visual": at_least(float(seg.mean()) if len(seg) else 0.0, 0.0, 0.012),
            "mudança significativa": 1.0 if (seg >= px.SIGNIFICANT).any() else 0.0,
        }
        w = {"rosto no fotograma 0": 25, "conflito até 1 s": 25, "1.ª fala até 0,5 s": 15,
             "legenda no fotograma 0": 10, "movimento visual": 15, "mudança significativa": 10}
    score = 100 * sum(w[k] * comps[k] for k in comps) / sum(w.values())
    return {"window": name, "from_s": a, "to_s": b, "score": round(score, 1),
            "components": {k: round(v, 3) for k, v in comps.items()}}


def attention_curve(card: StoryCard, story: dict, segments: list[dict], motion: np.ndarray, fps: int,
                    duration: float, step: float = 0.5) -> list[tuple[float, float]]:
    """Índice de atenção 0–100 (MODELO heurístico v1; calibrar com curvas reais quando existirem)."""
    loops = _loop_spans(card, duration)
    talk = [(s["talk0"], s["talk1"]) for s in segments if "talk0" in s]
    info = story["info_events"]
    a = 100.0
    if not card.face_frame0:
        a -= 8
    if story["first_loop_open_s"] > 1.0:
        a -= 5
    out = [(0.0, round(a, 1))]
    t = 0.0
    while t + step <= duration + 1e-9:
        seg = motion[int(t * fps): int((t + step) * fps)]
        quiet = not (seg >= px.SIGNIFICANT).any()
        talking = any(t0 < t + step and t1 > t for t0, t1 in talk)
        open_q = _covered(loops, t, t + step) > 0.5
        d = 1.0 + (1.5 if quiet else 0) + (1.5 if not open_q and t < card.punchline_at else 0) \
            + (1.0 if (not talking and quiet) else 0)
        if any(t <= x < t + step for x in info):
            d -= 1.5
        if t <= card.punchline_at < t + step:
            d -= 3.0
        if t >= card.cta_start and card.final_type == "static_end_card":
            d += 2.0
        a = max(0.0, min(100.0, a - d))
        t += step
        out.append((round(t, 2), round(a, 1)))
    return out


@dataclass
class AudienceReport:
    windows: list[dict]
    final_reward: float
    attention_end: float
    attention_curve: list[tuple[float, float]]
    early_exits: list[dict]

    def to_json(self) -> dict:
        return asdict(self)


def evaluate(card: StoryCard, story: dict, scores: dict, segments: list[dict], motion: list[float] | np.ndarray,
             fps: int, duration: float, logical: dict, pixel: dict) -> AudienceReport:
    m = np.asarray(motion, dtype=float)
    wins = [window_score(n, a, b, card, story, segments, m, fps, duration) for n, a, b in rules.AUDIENCE_WINDOWS]
    reward = 0.5 * scores["payoff"]["value"] + 0.5 * scores["rewatch"]["value"]
    wins.append({"window": "recompensa final", "from_s": card.punchline_at, "to_s": duration, "score": round(reward, 1),
                 "components": {"payoff": scores["payoff"]["value"], "rewatch": scores["rewatch"]["value"]}})
    curve = attention_curve(card, story, segments, m, fps, duration)
    exits = detect(card, story, segments, m, fps, duration, logical, pixel)
    return AudienceReport(wins, round(reward, 1), curve[-1][1], curve, exits)
