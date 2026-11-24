"""Curvas de animação (easing). Todas recebem k em [0,1] e devolvem [0,1] (exceto back/elastic, que ultrapassam)."""
from __future__ import annotations

import math
from typing import Callable

Easing = Callable[[float], float]


def _clamp(k: float) -> float:
    return 0.0 if k < 0.0 else 1.0 if k > 1.0 else k


def linear(k: float) -> float:
    return _clamp(k)


def smooth(k: float) -> float:
    """Smoothstep — igual ao ease() dos scripts S05–S07."""
    k = _clamp(k)
    return k * k * (3 - 2 * k)


def ease_out(k: float) -> float:
    """Cúbica de saída — igual ao eout() dos scripts."""
    k = _clamp(k)
    return 1 - (1 - k) ** 3


def ease_in(k: float) -> float:
    k = _clamp(k)
    return k ** 3


def ease_in_out(k: float) -> float:
    k = _clamp(k)
    return 4 * k ** 3 if k < 0.5 else 1 - (-2 * k + 2) ** 3 / 2


def back_out(k: float, s: float = 1.70158) -> float:
    """Ultrapassa e volta: overshoot de reações exageradas."""
    k = _clamp(k) - 1
    return k * k * ((s + 1) * k + s) + 1


def elastic_out(k: float) -> float:
    k = _clamp(k)
    if k in (0.0, 1.0):
        return k
    return 2 ** (-10 * k) * math.sin((k * 10 - 0.75) * (2 * math.pi) / 3) + 1


def step(k: float) -> float:
    """Sem interpolação: muda no fim (cortes, mudanças instantâneas)."""
    return 1.0 if k >= 1.0 else 0.0


CURVES: dict[str, Easing] = {
    "linear": linear, "smooth": smooth, "ease_out": ease_out, "ease_in": ease_in,
    "ease_in_out": ease_in_out, "back_out": back_out, "elastic_out": elastic_out, "step": step,
}


def get(name: str) -> Easing:
    try:
        return CURVES[name]
    except KeyError:
        raise KeyError(f"curva desconhecida: {name!r} (disponíveis: {', '.join(sorted(CURVES))})") from None
