"""Linha temporal: o único sítio onde os Directors escrevem (arq. 3.2).

- Pistas (tracks) com chaves (keys) em fotogramas inteiros.
- `sample(track, frame)` interpola com a curva da chave seguinte.
- Imutável: `apply(patch)` devolve uma nova Timeline e guarda o histórico de versões.
"""
from __future__ import annotations

import bisect
import fnmatch
import json
from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping

from . import easing
from .events import Event, EventBus


@dataclass(frozen=True)
class Key:
    frame: int
    value: Any
    curve: str = "step"        # como se chega a ESTE valor a partir da chave anterior

    def __post_init__(self) -> None:
        if self.frame < 0:
            raise ValueError("frame negativo")
        easing.get(self.curve)   # valida o nome


def _lerp(a: Any, b: Any, t: float) -> Any:
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return a + (b - a) * t
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b):
        return tuple(_lerp(x, y, t) for x, y in zip(a, b))
    if isinstance(a, Mapping) and isinstance(b, Mapping) and a.keys() == b.keys():
        return {k: _lerp(a[k], b[k], t) for k in a}
    return b if t >= 1.0 else a      # valores discretos (ex.: id de expressão)


class Track:
    def __init__(self, name: str, keys: Iterable[Key] = ()) -> None:
        self.name = name
        ks = sorted(keys, key=lambda k: k.frame)
        frames = [k.frame for k in ks]
        if len(frames) != len(set(frames)):
            raise ValueError(f"pista {name}: duas chaves no mesmo fotograma")
        self.keys: tuple[Key, ...] = tuple(ks)
        self._frames = frames

    def sample(self, frame: int, default: Any = None) -> Any:
        if not self.keys:
            return default
        i = bisect.bisect_right(self._frames, frame)
        if i == 0:
            return self.keys[0].value
        prev = self.keys[i - 1]
        if i == len(self.keys):
            return prev.value
        nxt = self.keys[i]
        span = nxt.frame - prev.frame
        t = easing.get(nxt.curve)((frame - prev.frame) / span)
        return _lerp(prev.value, nxt.value, t)

    def changes(self) -> list[int]:
        """Fotogramas onde o valor muda (para métricas de frequência)."""
        out, last = [], object()
        for k in self.keys:
            if k.value != last:
                out.append(k.frame)
            last = k.value
        return out

    def to_json(self) -> list:
        return [[k.frame, k.value, k.curve] for k in self.keys]


@dataclass(frozen=True)
class TimelinePatch:
    """O que um Director devolve: pistas novas/substituídas + eventos novos."""
    author: str
    tracks: Mapping[str, Track] = field(default_factory=dict)
    events: tuple[Event, ...] = ()
    meta: Mapping[str, Any] = field(default_factory=dict)


class Timeline:
    def __init__(self, n_frames: int, fps: int, tracks: Mapping[str, Track] | None = None,
                 events: EventBus | None = None, history: tuple[str, ...] = (),
                 meta: Mapping[str, Any] | None = None) -> None:
        if n_frames <= 0:
            raise ValueError("n_frames tem de ser positivo")
        self.n_frames = n_frames
        self.fps = fps
        self.tracks: dict[str, Track] = dict(tracks or {})
        self.events = events or EventBus()
        self.history = history
        self.meta = dict(meta or {})

    @property
    def duration_s(self) -> float:
        return self.n_frames / self.fps

    def track(self, name: str) -> Track:
        return self.tracks.get(name) or Track(name)

    def sample(self, name: str, frame: int, default: Any = None) -> Any:
        return self.track(name).sample(frame, default)

    def matching(self, pattern: str) -> dict[str, Track]:
        return {n: t for n, t in self.tracks.items() if fnmatch.fnmatchcase(n, pattern)}

    def apply(self, patch: TimelinePatch, allowed_writes: Iterable[str] | None = None) -> "Timeline":
        """Aplica um patch. Se `allowed_writes` for dado (contrato do Director), rejeita escritas fora dele."""
        if allowed_writes is not None:
            pats = list(allowed_writes)
            for name in patch.tracks:
                if not any(fnmatch.fnmatchcase(name, p) for p in pats):
                    raise PermissionError(f"{patch.author} escreveu a pista {name!r}, não declarada em writes={pats}")
        for e in patch.events:
            if e.frame >= self.n_frames:
                raise ValueError(f"{patch.author}: evento {e.type} no fotograma {e.frame} ≥ {self.n_frames}")
        tracks = dict(self.tracks)
        tracks.update(patch.tracks)
        meta = dict(self.meta)
        meta.update(patch.meta)
        return Timeline(self.n_frames, self.fps, tracks, self.events.with_added(patch.events),
                        self.history + (patch.author,), meta)

    def to_json(self) -> dict:
        return {"n_frames": self.n_frames, "fps": self.fps, "history": list(self.history),
                "meta": self.meta,
                "tracks": {n: t.to_json() for n, t in sorted(self.tracks.items())},
                "events": [e.to_json() for e in self.events]}

    def dump(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_json(), f, ensure_ascii=False, indent=1, default=str)
