"""Notas automáticas (arq. 23, 27, 30): Hook, Curiosity, Retention, Payoff, Rewatch, Emotion, Quality → PRI.

Cada nota = soma ponderada de componentes 0–1. Cada componente regista o valor medido,
para que o relatório explique a nota ("porquê 62?"). Componentes sem dado são retirados
e os pesos renormalizados (nunca se inventa um valor).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Optional

from .. import rules
from ..story.card import StoryCard


def band(x: float, lo: float, hi: float, falloff: float | None = None) -> float:
    """1 dentro de [lo, hi]; cai linearmente até 0 a `falloff` de distância (por omissão, a largura da banda)."""
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return float("nan")
    w = falloff if falloff is not None else max(hi - lo, 1e-9)
    if lo <= x <= hi:
        return 1.0
    d = lo - x if x < lo else x - hi
    return max(0.0, 1.0 - d / w)


def at_most(x: float, good: float, zero: float) -> float:
    """1 até `good`, 0 a partir de `zero` (linear entre eles)."""
    if x <= good:
        return 1.0
    if x >= zero:
        return 0.0
    return 1.0 - (x - good) / (zero - good)


def at_least(x: float, zero: float, good: float) -> float:
    if x >= good:
        return 1.0
    if x <= zero:
        return 0.0
    return (x - zero) / (good - zero)


@dataclass
class Score:
    name: str
    value: Optional[float]
    components: list[dict] = field(default_factory=list)   # {"name","weight","score","measured"}

    def to_json(self) -> dict:
        return {"value": None if self.value is None else round(self.value, 1),
                "components": [{**c, "score": None if c["score"] is None else round(c["score"], 3)} for c in self.components]}


def _combine(name: str, comps: list[tuple[str, float, Optional[float], object]]) -> Score:
    used = [(n, w, s, m) for n, w, s, m in comps if s is not None and not (isinstance(s, float) and math.isnan(s))]
    tot = sum(w for _, w, _, _ in used)
    val = None if tot == 0 else 100 * sum(w * s for _, w, s, _ in used) / tot
    return Score(name, val, [{"name": n, "weight": w, "score": s if (s is None or not (isinstance(s, float) and math.isnan(s))) else None,
                              "measured": m} for n, w, s, m in comps])


def hook(card: StoryCard, story: dict, logical: dict, pixel: dict) -> Score:
    return _combine("hook", [
        ("rosto no fotograma 0", 20, 1.0 if card.face_frame0 else 0.0, card.face_frame0),
        ("conflito até 1 s", 20, at_most(story["first_loop_open_s"], 1.0, 3.0), story["first_loop_open_s"]),
        ("1.ª fala até 0,5 s", 15, at_most(logical["first_speech_s"], rules.HOOK_FIRST_ACTION_S, 2.0), logical["first_speech_s"]),
        ("intensidade 0–1 s", 15, at_least(card.hook_intensity, 0.2, 0.7), card.hook_intensity),
        ("movimento no 1.º segundo", 10, at_least(pixel["motion_first_1s"], 0.0, 0.015), pixel["motion_first_1s"]),
        ("legenda no fotograma 0", 10, 1.0 if card.caption_frame0 else 0.0, card.caption_frame0),
        ("premissa ≤ 8 palavras", 10, at_most(logical["hook_words"], 8, 14), logical["hook_words"]),
    ])


def curiosity(card: StoryCard, story: dict) -> Score:
    sec_ok = 0.0 if story["long_secondary_loops"] else 1.0
    loops = 0.5 * sec_ok + 0.5 * (1.0 if story["main_loop_closes_at_punch"] else 0.0)
    return _combine("curiosity", [
        ("cobertura de loops", 30, at_least(story["loop_coverage"], 0.4, 0.8), round(story["loop_coverage"], 3)),
        ("ritmo de informação", 25, at_most(story["max_info_gap_s"], 3.5, 7.0), story["max_info_gap_s"]),
        ("duração dos loops", 15, loops, {"longos": story["long_secondary_loops"], "principal_fecha": story["main_loop_closes_at_punch"]}),
        ("dispositivo de progresso", 15, 0.0 if card.device == "none" else 1.0, card.device),
        ("escalada", 15, at_least(story["escalation_steps"], 0, 2), story["escalation_steps"]),
    ])


def retention(logical: dict, pixel: dict, story: dict) -> Score:
    lo, hi = rules.WPS_BAND
    return _combine("retention", [
        ("tempo parado máximo", 30, at_most(pixel["longest_quiet_s"], rules.TARGET_STATIC_S, 2.5), pixel["longest_quiet_s"]),
        ("progressão/escalada", 20, at_least(story["escalation_steps"], 0, 3), story["escalation_steps"]),
        ("movimento contínuo", 15, at_least(pixel["subtle_coverage"], 0.4, 0.85), pixel["subtle_coverage"]),
        ("mudanças de plano / 10 s", 15, band(pixel["shot_changes_per_10s"], *rules.SHOT_CHANGES_PER_10S, 3.0), pixel["shot_changes_per_10s"]),
        ("intervalo sem fala", 10, at_most(logical["longest_no_speech_s"], 2.5, 5.0), logical["longest_no_speech_s"]),
        ("ritmo de fala", 10, band(logical["wps"], lo, hi, 0.8), logical["wps"]),
    ])


def payoff(card: StoryCard, story: dict) -> Score:
    lo, hi = (0.3, 0.6)
    pause = story["punch_pause_s"]
    return _combine("payoff", [
        ("posição (≤ 3 s antes da CTA)", 20, at_most(story["punch_to_cta_s"], rules.PAYOFF_WINDOW_S, 8.0), story["punch_to_cta_s"]),
        ("contraste", 25, 0.5 * (1.0 if card.valence_flip else 0.0) + 0.5 * at_least(card.reaction_intensity, 0.3, 0.8),
         {"viragem": card.valence_flip, "reação": card.reaction_intensity}),
        ("fecha o loop principal", 20, 1.0 if story["main_loop_closes_at_punch"] else 0.0, story["main_loop_closes_at_punch"]),
        ("punchline curta", 15, at_most(story["punch_words"], 5, 9), story["punch_words"]),
        ("pausa antes do golpe", 10, None if pause is None else band(pause, lo, hi, 0.6), pause),
        ("pontuação SFX + câmara", 10, 0.5 * card.payoff_sfx + 0.5 * card.payoff_camera,
         {"sfx": card.payoff_sfx, "câmara": card.payoff_camera}),
    ])


_FINAL_LOOP = {"loop_reset": 1.0, "in_world_cta": 0.5, "question_cta": 0.5, "freeze_reaction": 0.4, "static_end_card": 0.0}


def rewatch(card: StoryCard, duration_s: float) -> Score:
    cta_len = duration_s - card.cta_start
    return _combine("rewatch", [
        ("final em loop", 25, _FINAL_LOOP[card.final_type], card.final_type),
        ("twist que muda o início", 25, 1.0 if card.twist_recontextualizes else 0.0, card.twist_recontextualizes),
        ("densidade de piadas / 10 s", 15, at_least(card.gags / duration_s * 10, 1.0, 2.5), round(card.gags / duration_s * 10, 2)),
        ("detalhes escondidos", 15, at_least(card.hidden_details, 0, 2), card.hidden_details),
        ("duração curta", 10, at_most(duration_s, 18.0, 25.0), round(duration_s, 2)),
        ("CTA que não mata o loop", 10, 0.0 if card.final_type == "static_end_card" else at_most(cta_len, 2.0, 3.5), round(cta_len, 2)),
    ])


def emotion(card: StoryCard, logical: dict) -> Score:
    has_agenda = logical.get("expressions_used", 0) > 0
    return _combine("emotion", [
        ("mudanças de expressão / s", 35, band(logical["expression_changes_per_s"], 0.8, 2.5, 0.8) if has_agenda else None,
         logical["expression_changes_per_s"] if has_agenda else "sem dado"),
        ("variedade de expressões", 25, at_least(logical["expressions_used"], 3, 8) if has_agenda else None,
         logical["expressions_used"] if has_agenda else "sem dado"),
        ("intensidade da reação final", 25, at_least(card.reaction_intensity, 0.3, 0.8), card.reaction_intensity),
        ("intensidade do gancho", 15, at_least(card.hook_intensity, 0.2, 0.7), card.hook_intensity),
    ])


def quality(card: StoryCard, duration_s: float, pixel: dict) -> Score:
    """Só portão (nível 3). Para episódios antigos mede apenas o que é verificável sem o Framing Guard."""
    return _combine("quality", [
        ("duração dentro da regra", 40, 1.0 if not rules.check_duration(duration_s) else 0.0, round(duration_s, 2)),
        # "OK cortes" (29/11/2026): os cortes entre planos são permitidos; o que conta é nada ficar
        # visualmente igual mais de 2 s (regra do Viral Director Mode).
        ("nada visualmente igual > 2 s", 30, at_most(pixel["longest_quiet_s"], rules.MAX_VISUAL_STILL_S, rules.MAX_VISUAL_STILL_S + 1.0),
         round(pixel["longest_quiet_s"], 2)),
        ("sem cartão final parado", 30, 0.0 if card.final_type == "static_end_card" else 1.0, card.final_type),
    ])


def all_scores(card: StoryCard, story: dict, logical: dict, pixel: dict, duration_s: float) -> dict:
    s = {
        "hook": hook(card, story, logical, pixel),
        "curiosity": curiosity(card, story),
        "retention": retention(logical, pixel, story),
        "payoff": payoff(card, story),
        "rewatch": rewatch(card, duration_s),
        "emotion": emotion(card, logical),
        "quality": quality(card, duration_s, pixel),
    }
    pri = sum(rules.PRI_WEIGHTS[k] * s[k].value for k in rules.PRI_WEIGHTS)
    out = {k: v.to_json() for k, v in s.items()}
    out["PRI"] = round(pri, 1)
    out["quality_gate_ok"] = s["quality"].value is not None and s["quality"].value >= rules.QUALITY_GATE
    return out
