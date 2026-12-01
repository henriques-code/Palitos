"""Cartão de história = registo do episódio na base de conhecimento (arq. 34, diretriz 9).

Guarda Hook, Conflito, Curiosidade, Twist, Punchline e Final num formato fixo e validado
contra `knowledge/taxonomy.yaml`, para que os episódios se possam comparar ao longo do tempo.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Any, Optional

import yaml

KNOWLEDGE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "knowledge"))


def load_taxonomy(knowledge_dir: str = KNOWLEDGE_DIR) -> dict[str, list[str]]:
    with open(os.path.join(knowledge_dir, "taxonomy.yaml"), encoding="utf-8") as f:
        return yaml.safe_load(f)


@dataclass(frozen=True)
class Loop:
    question: str
    open: float
    close: Optional[float]          # None = nunca fecha (erro de história)
    main: bool = False


@dataclass
class StoryCard:
    id: str
    title: str
    status: str
    hook_type: str
    hook_text: str
    face_frame0: bool
    caption_frame0: bool
    hook_intensity: float
    conflict: str
    device: str
    device_span: Optional[tuple[float, float]]
    loops: list[Loop]
    escalation: list[str]
    twist_type: str
    twist_text: str
    twist_at: Optional[float]
    twist_recontextualizes: bool
    punchline_text: str
    punchline_at: float
    valence_flip: bool
    reaction_intensity: float
    payoff_sfx: bool
    payoff_camera: bool
    final_type: str
    cta_start: float
    final_text: str
    gags: int
    hidden_details: int
    beats: dict[str, str]
    cast: list[str] = field(default_factory=list)
    environment: str = ""
    script: str = ""
    published: Optional[str] = None
    duration_s: Optional[float] = None
    raw: dict = field(default_factory=dict, repr=False)

    @property
    def main_loop(self) -> Optional[Loop]:
        mains = [l for l in self.loops if l.main]
        return mains[0] if mains else None


class CardError(ValueError):
    pass


def _req(d: dict, path: str) -> Any:
    cur: Any = d
    for k in path.split("."):
        if not isinstance(cur, dict) or k not in cur:
            raise CardError(f"falta o campo obrigatório '{path}'")
        cur = cur[k]
    return cur


def parse(d: dict, taxonomy: Optional[dict] = None) -> StoryCard:
    tx = taxonomy or load_taxonomy()

    def check(kind: str, value: str) -> str:
        if value not in tx[kind]:
            raise CardError(f"{kind} desconhecido: {value!r} (permitidos: {', '.join(tx[kind])}); "
                            f"acrescentar a knowledge/taxonomy.yaml se for um tipo novo")
        return value

    loops = [Loop(str(_req(l, "q")), float(_req(l, "open")),
                  None if l.get("close") is None else float(l["close"]), bool(l.get("main", False)))
             for l in _req(d, "curiosity.loops")]
    if sum(l.main for l in loops) != 1:
        raise CardError("tem de haver exatamente 1 loop principal (main: true): o que o payoff fecha")
    beats = dict(d.get("beats", {}))
    for seg, role in beats.items():
        check("beat_role", role)
    span = d["curiosity"].get("device_span")
    return StoryCard(
        id=str(_req(d, "id")), title=str(_req(d, "title")), status=check("status", _req(d, "status")),
        hook_type=check("hook_type", _req(d, "hook.type")), hook_text=str(_req(d, "hook.text")),
        face_frame0=bool(_req(d, "hook.face_frame0")), caption_frame0=bool(_req(d, "hook.caption_frame0")),
        hook_intensity=float(_req(d, "hook.intensity")), conflict=str(_req(d, "conflict")),
        device=check("curiosity_device", _req(d, "curiosity.device")),
        device_span=tuple(span) if span else None, loops=loops,
        escalation=list(d.get("escalation", [])),
        twist_type=check("twist_type", _req(d, "twist.type")), twist_text=str(d["twist"].get("text", "")),
        twist_at=d["twist"].get("at"), twist_recontextualizes=bool(d["twist"].get("recontextualizes", False)),
        punchline_text=str(_req(d, "punchline.text")), punchline_at=float(_req(d, "punchline.at")),
        valence_flip=bool(_req(d, "payoff.valence_flip")), reaction_intensity=float(_req(d, "payoff.reaction_intensity")),
        payoff_sfx=bool(d["payoff"].get("sfx", False)), payoff_camera=bool(d["payoff"].get("camera_accent", False)),
        final_type=check("final_type", _req(d, "final.type")), cta_start=float(_req(d, "final.cta_start")),
        final_text=str(d["final"].get("text", "")),
        gags=int(d.get("gags", 0)), hidden_details=int(d.get("hidden_details", 0)), beats=beats,
        cast=list(d.get("cast", [])), environment=str(d.get("environment", "")), script=str(d.get("script", "")),
        published=d.get("published"), duration_s=d.get("duration_s"), raw=d,
    )


def load(path: str, taxonomy: Optional[dict] = None) -> StoryCard:
    with open(path, encoding="utf-8") as f:
        return parse(yaml.safe_load(f), taxonomy)
