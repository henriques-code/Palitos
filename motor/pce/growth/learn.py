"""Aprendizagem contínua (arq. 34; diretriz 8): avalia um episódio e guarda tudo na base de conhecimento.

Entrada (em knowledge/episodes/<ID>/): card.yaml, legacy_timeline.json (ou timeline do PCE),
metrics.json, motion.json.  Saída: story.json, scores.json, audience.json.
"""
from __future__ import annotations

import datetime as _dt
import json
import os

from .. import __version__, rules
from ..audience.audience_director import evaluate as audience_evaluate
from ..directors.story_director import analyze as story_analyze
from ..metrics.scores import all_scores
from ..story.card import KNOWLEDGE_DIR, load as load_card


def episode_dir(ep_id: str, knowledge_dir: str = KNOWLEDGE_DIR) -> str:
    return os.path.join(knowledge_dir, "episodes", ep_id)


def _read(path: str):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _write(path: str, data) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1, default=float)


def learn(ep_id: str, knowledge_dir: str = KNOWLEDGE_DIR) -> dict:
    d = episode_dir(ep_id, knowledge_dir)
    card = load_card(os.path.join(d, "card.yaml"))
    tl = _read(os.path.join(d, "legacy_timeline.json"))
    segments, duration = tl["timeline"], float(tl["DUR"])
    metrics = _read(os.path.join(d, "metrics.json"))
    motion = _read(os.path.join(d, "motion.json"))
    logical, pixel = metrics["logical"], metrics["pixel"]
    fps = int(pixel["fps"])

    story = story_analyze(card, segments, duration).to_json()
    scores = all_scores(card, story, logical, pixel, duration)
    audience = audience_evaluate(card, story, scores, segments, motion, fps, duration, logical, pixel).to_json()

    stamp = {"engine": __version__, "rules_wps_band": list(rules.WPS_BAND),
             "evaluated_at": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")}
    _write(os.path.join(d, "story.json"), {**story, "_meta": stamp})
    _write(os.path.join(d, "scores.json"), {**scores, "_meta": stamp})
    _write(os.path.join(d, "audience.json"), {**audience, "_meta": stamp})
    return {"id": ep_id, "PRI": scores["PRI"], "veto": story["veto"],
            "hook": scores["hook"]["value"], "curiosity": scores["curiosity"]["value"],
            "retention": scores["retention"]["value"], "payoff": scores["payoff"]["value"],
            "rewatch": scores["rewatch"]["value"], "emotion": scores["emotion"]["value"],
            "quality": scores["quality"]["value"],
            "windows": {w["window"]: w["score"] for w in audience["windows"]},
            "attention_end": audience["attention_end"],
            "early_exits": [(e["t_s"], e["severity"], e["kind"]) for e in audience["early_exits"]]}


def learn_produced(spec, out_dir: str) -> dict:
    """Notas de um episódio YAML acabado de produzir (sem o gravar na base de conhecimento).

    O cartão vem do bloco `story:` do YAML; os tempos que só existem depois das vozes
    (punchline, CTA) são preenchidos a partir da timeline produzida.
    Para o guardar na base: `pce learn` depois de copiar para knowledge/episodes/<ID>/.
    """
    import copy
    from ..story.card import parse
    tl = _read(os.path.join(out_dir, "timeline.json"))
    segs, duration = tl["timeline"], float(tl["DUR"])
    d = copy.deepcopy(spec.story)
    punch_seg = next(s for s in segs if s["id"] == next(k for k, v in d["beats"].items() if v == "payoff"))
    d["punchline"]["at"] = punch_seg.get("talk0", punch_seg["t0"])
    cta = next((s for s in segs if s["id"] == "cta"), None)
    d["final"]["cta_start"] = cta["t0"] if cta else duration
    for l in d["curiosity"]["loops"]:
        if l.get("main") and l.get("close") is None:
            l["close"] = d["punchline"]["at"]
    card = parse(d)
    metrics = _read(os.path.join(out_dir, "metrics.json"))
    motion = _read(os.path.join(out_dir, "motion.json"))
    logical, pixel = metrics["logical"], metrics["pixel"]
    story = story_analyze(card, segs, duration).to_json()
    scores = all_scores(card, story, logical, pixel, duration)
    audience = audience_evaluate(card, story, scores, segs, motion, int(pixel["fps"]), duration, logical, pixel).to_json()
    _write(os.path.join(out_dir, "story.json"), story)
    _write(os.path.join(out_dir, "scores.json"), scores)
    _write(os.path.join(out_dir, "audience.json"), audience)
    return {"PRI": scores["PRI"], "veto": story["veto"],
            "gates_failed": [g["gate"] for g in story["gates"] if not g["ok"]],
            "windows": {w["window"]: w["score"] for w in audience["windows"]},
            "early_exits": [(e["t_s"], e["severity"], e["kind"]) for e in audience["early_exits"]]}
