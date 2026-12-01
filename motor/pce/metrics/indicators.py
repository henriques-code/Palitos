"""Os 3 indicadores do João (diretriz 15, arq. 36): Viral Potential · Story Strength · Production Quality.

Tudo o resto (notas, janelas, métricas) fica interno. Os pesos são HIPÓTESES iniciais: o
Correlation Report diz quais peças se correlacionam com o desempenho real.
"""
from __future__ import annotations

from typing import Optional

from .scores import at_least

VERSION = "1.0.0"


def _wavg(parts: list[tuple[float, Optional[float]]]) -> Optional[float]:
    used = [(w, v) for w, v in parts if v is not None]
    tot = sum(w for w, _ in used)
    return None if tot == 0 else sum(w * v for w, v in used) / tot


def compute(scores: dict, story: dict, audience: dict, production: Optional[dict] = None,
            pixel: Optional[dict] = None) -> dict:
    v = lambda k: scores[k]["value"]
    wins = {w["window"]: w["score"] for w in audience["windows"]}
    win_mean = sum(wins.values()) / len(wins)
    high = sum(1 for e in audience["early_exits"] if e["severity"] == "alta")
    viral = (0.30 * v("retention") + 0.20 * v("rewatch") + 0.25 * win_mean + 0.25 * v("hook")) - min(20, 5 * high)

    failed = [g for g in story["gates"] if not g["ok"]]
    story_strength = (0.30 * v("hook") + 0.25 * v("curiosity") + 0.30 * v("payoff") + 0.15 * v("emotion")) \
        - min(45, 15 * len(failed))

    framing = life = None
    if production:
        fr = production["framing"]
        framing = 100.0 * (1 - fr["violation_frames"] / max(1, fr["frames"]))
        life = 100.0 * production["life_alive_fraction"]
    elif pixel:
        life = 100.0 * at_least(pixel["subtle_coverage"], 0.4, 0.9)
    quality = _wavg([(0.40, v("quality")), (0.30, framing), (0.30, life)])

    clip = lambda x: None if x is None else round(max(0.0, min(100.0, x)), 1)
    return {
        "viral_potential": clip(viral),
        "story_strength": clip(story_strength),
        "production_quality": clip(quality),
        "_why": {
            "viral_potential": {"retention": v("retention"), "rewatch": v("rewatch"), "janelas_média": round(win_mean, 1),
                                "hook": v("hook"), "riscos_altos": high},
            "story_strength": {"portões_falhados": [f"{g.get('category', '')}: {g['gate']}" for g in failed]},
            "production_quality": {"quality": v("quality"), "proteção_cortes": framing, "vida": life,
                                   "nota": None if production else "episódio antigo: proteção contra cortes sem dado"},
            "version": VERSION,
        },
    }


def headline(ind: dict) -> str:
    f = lambda x: "sem dado" if x is None else f"{x:.0f}"
    return (f"Viral Potential {f(ind['viral_potential'])} · Story Strength {f(ind['story_strength'])} · "
            f"Production Quality {f(ind['production_quality'])}")
