"""Contrato comum de todos os departamentos (arq. 21.1).

Um Director:
  1. só escreve as pistas que declara em `spec.writes`;
  2. não tem estado global (tudo sai no TimelinePatch ou em ctx.artifacts);
  3. é determinístico (aleatório só por ctx.seeds);
  4. lê limites de pce.rules;
  5. explica as decisões em ctx.decide(...) → decisions.jsonl.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any, Protocol, runtime_checkable

from ..core.events import KNOWN_TYPES
from ..core.rng import SeedBank
from ..core.timebase import Timebase
from ..core.timeline import Timeline, TimelinePatch

_SEMVER = re.compile(r"^\d+\.\d+\.\d+$")


@dataclass(frozen=True)
class DirectorSpec:
    name: str
    version: str
    reads: tuple[str, ...] = ()
    writes: tuple[str, ...] = ()
    consumes: tuple[str, ...] = ()
    emits: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not _SEMVER.match(self.version):
            raise ValueError(f"{self.name}: versão {self.version!r} não é semver (x.y.z)")
        unknown = (set(self.consumes) | set(self.emits)) - KNOWN_TYPES
        if unknown:
            raise ValueError(f"{self.name}: eventos desconhecidos {sorted(unknown)}")

    @property
    def tag(self) -> str:
        return f"{self.name}@{self.version}"


@dataclass
class EpisodeContext:
    episode_id: str
    seed: int
    timebase: Timebase
    config: dict = field(default_factory=dict)
    artifacts: dict[str, Any] = field(default_factory=dict)
    decisions: list[dict] = field(default_factory=list)

    @property
    def seeds(self) -> SeedBank:
        return SeedBank(self.seed)

    def decide(self, director: str, frame: int | None, decision: str, reason: str,
               alternatives: list[str] | None = None, criteria: dict | None = None, scene: str | None = None) -> None:
        self.decisions.append({"frame": frame, "scene": scene, "director": director, "decision": decision,
                               "alternatives": alternatives or [], "criteria": criteria or {}, "reason": reason})

    def write_decisions(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            for d in self.decisions:
                f.write(json.dumps(d, ensure_ascii=False) + "\n")


@runtime_checkable
class Director(Protocol):
    spec: DirectorSpec

    def run(self, ctx: EpisodeContext, tl: Timeline) -> TimelinePatch: ...


def run_director(director: Director, ctx: EpisodeContext, tl: Timeline) -> Timeline:
    """Executa um Director e aplica o patch com verificação do contrato."""
    patch = director.run(ctx, tl)
    if not isinstance(patch, TimelinePatch):
        raise TypeError(f"{director.spec.tag} devolveu {type(patch).__name__}, esperado TimelinePatch")
    bad = [e.type for e in patch.events if e.type not in director.spec.emits]
    if bad:
        raise PermissionError(f"{director.spec.tag} emitiu eventos não declarados: {sorted(set(bad))}")
    if patch.author != director.spec.tag:
        patch = TimelinePatch(director.spec.tag, patch.tracks, patch.events, patch.meta)
    return tl.apply(patch, allowed_writes=director.spec.writes)
