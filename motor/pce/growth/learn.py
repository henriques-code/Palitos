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
from ..metrics.indicators import compute as indicators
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

    ind = indicators(scores, story, audience, None, pixel)
    scores["indicators"] = ind
    stamp = {"engine": __version__, "rules_wps_band": list(rules.WPS_BAND),
             "evaluated_at": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")}
    _write(os.path.join(d, "story.json"), {**story, "_meta": stamp})
    _write(os.path.join(d, "scores.json"), {**scores, "_meta": stamp})
    _write(os.path.join(d, "audience.json"), {**audience, "_meta": stamp})
    return {"id": ep_id, "indicators": {k: ind[k] for k in ("viral_potential", "story_strength", "production_quality")},
            "PRI": scores["PRI"], "veto": story["veto"],
            "hook": scores["hook"]["value"], "curiosity": scores["curiosity"]["value"],
            "retention": scores["retention"]["value"], "payoff": scores["payoff"]["value"],
            "rewatch": scores["rewatch"]["value"], "emotion": scores["emotion"]["value"],
            "quality": scores["quality"]["value"],
            "windows": {w["window"]: w["score"] for w in audience["windows"]},
            "attention_end": audience["attention_end"],
            "early_exits": [(e["t_s"], e["severity"], e["kind"]) for e in audience["early_exits"]]}


def card_from_spec(spec, segs: list[dict], duration: float):
    """Cartão de história de um YAML, com os tempos resolvidos pela timeline produzida.

    No bloco `story:` os tempos podem ser números ou referências a beats: "b3" (início),
    "b3.end" (fim), "b3+0.5". A punchline e a CTA preenchem-se sozinhas.
    """
    import copy
    import re
    from ..story.card import parse
    by = {s["id"]: s for s in segs}
    rx = re.compile(r"^(?P<id>[A-Za-z0-9_]+)(?P<end>\.end)?(?P<off>[+-]\d+(\.\d+)?)?$")

    def T(v):
        if v is None or isinstance(v, (int, float)):
            return v
        m = rx.match(str(v))
        if not m or m["id"] not in by:
            raise ValueError(f"story: tempo inválido {v!r}")
        sg = by[m["id"]]
        base = sg["t1"] if m["end"] else sg.get("talk0", sg["t0"])
        return base + float(m["off"] or 0)

    d = copy.deepcopy(spec.story)
    payoff_id = next(k for k, v in d["beats"].items() if v == "payoff")
    ps = by[payoff_id]
    if d["punchline"].get("at") is None:
        d["punchline"]["at"] = ps.get("talk0", ps["t0"])
    else:
        d["punchline"]["at"] = T(d["punchline"]["at"])
    cta = by.get("cta")
    d["final"]["cta_start"] = cta["t0"] if cta else duration
    for l in d["curiosity"]["loops"]:
        l["open"], l["close"] = T(l["open"]), T(l.get("close"))
        if l.get("main") and l.get("close") is None:
            l["close"] = d["punchline"]["at"]
    if d["curiosity"].get("device_span"):
        d["curiosity"]["device_span"] = [T(x) for x in d["curiosity"]["device_span"]]
    if d["twist"].get("at") is not None:
        d["twist"]["at"] = T(d["twist"]["at"])
    return parse(d)


def story_check(spec, out_dir: str) -> dict:
    """Story Director ANTES do render (diretriz 18): devolve a análise com os portões e o veto."""
    tl = _read(os.path.join(out_dir, "timeline.json"))
    card = card_from_spec(spec, tl["timeline"], float(tl["DUR"]))
    return story_analyze(card, tl["timeline"], float(tl["DUR"])).to_json()


def learn_produced(spec, out_dir: str) -> dict:
    """Notas de um episódio YAML acabado de produzir (sem o gravar na base de conhecimento).

    O cartão vem do bloco `story:` do YAML; os tempos que só existem depois das vozes
    (punchline, CTA) são preenchidos a partir da timeline produzida.
    Para o guardar na base: `pce learn` depois de copiar para knowledge/episodes/<ID>/.
    """
    tl = _read(os.path.join(out_dir, "timeline.json"))
    segs, duration = tl["timeline"], float(tl["DUR"])
    card = card_from_spec(spec, segs, duration)
    metrics = _read(os.path.join(out_dir, "metrics.json"))
    motion = _read(os.path.join(out_dir, "motion.json"))
    logical, pixel = metrics["logical"], metrics["pixel"]
    story = story_analyze(card, segs, duration).to_json()
    scores = all_scores(card, story, logical, pixel, duration)
    audience = audience_evaluate(card, story, scores, segs, motion, int(pixel["fps"]), duration, logical, pixel).to_json()
    prod_path = os.path.join(out_dir, "production_check.json")
    production = _read(prod_path) if os.path.exists(prod_path) else None
    ind = indicators(scores, story, audience, production, pixel)
    scores["indicators"] = ind
    _write(os.path.join(out_dir, "story.json"), story)
    _write(os.path.join(out_dir, "scores.json"), scores)
    _write(os.path.join(out_dir, "audience.json"), audience)
    return {"indicators": {k: ind[k] for k in ("viral_potential", "story_strength", "production_quality")},
            "PRI": scores["PRI"], "veto": story["veto"],
            "gates_failed": [f'{g.get("category", "")}: {g["gate"]}' for g in story["gates"] if not g["ok"]],
            "windows": {w["window"]: w["score"] for w in audience["windows"]},
            "early_exits": [(e["t_s"], e["severity"], e["kind"]) for e in audience["early_exits"]]}
