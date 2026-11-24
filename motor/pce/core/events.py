"""Barramento de eventos: os Directors não se chamam uns aos outros, publicam eventos.

Eventos conhecidos (arq. 3.3, 28.3, 29.3). Tipos novos têm de ser registados aqui
para evitar erros de escrita silenciosos.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any, Iterable

KNOWN_TYPES = frozenset({
    # blocking / life
    "step", "land", "fall", "jump", "enter", "exit", "exit_fast",
    # adereços
    "door_open", "door_slam", "screen_on", "notification", "counter",
    # emoção / ação
    "expression_change", "pose_change", "impact", "explode", "fight",
    # fala
    "line_start", "line_end",
    # câmara / montagem
    "cut", "camera_move",
    # FX / luz
    "fx_start", "light_change",
    # história (Story Director) e público (Audience Director)
    "beat_start", "loop_open", "loop_close", "punchline", "reveal", "swipe_risk",
})


@dataclass(frozen=True, order=True)
class Event:
    frame: int
    type: str
    source: str = ""
    strength: float = 1.0
    data: tuple = field(default_factory=tuple, compare=False)   # pares (chave, valor) imutáveis

    def __post_init__(self) -> None:
        if self.type not in KNOWN_TYPES:
            raise ValueError(f"tipo de evento desconhecido: {self.type!r}")
        if self.frame < 0:
            raise ValueError("frame negativo")

    def get(self, key: str, default: Any = None) -> Any:
        return dict(self.data).get(key, default)

    def to_json(self) -> dict:
        d = asdict(self)
        d["data"] = dict(self.data)
        return d


def make(frame: int, type: str, source: str = "", strength: float = 1.0, **data: Any) -> Event:
    return Event(frame, type, source, strength, tuple(sorted(data.items())))


class EventBus:
    """Lista ordenada e imutável por fora: cada passe acrescenta, nunca apaga."""

    def __init__(self, events: Iterable[Event] = ()) -> None:
        self._events: list[Event] = sorted(events)

    def __iter__(self):
        return iter(self._events)

    def __len__(self) -> int:
        return len(self._events)

    def with_added(self, events: Iterable[Event]) -> "EventBus":
        return EventBus([*self._events, *events])

    def of_type(self, *types: str) -> list[Event]:
        return [e for e in self._events if e.type in types]

    def between(self, f0: int, f1: int) -> list[Event]:
        return [e for e in self._events if f0 <= e.frame < f1]
