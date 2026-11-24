"""Aleatório determinístico: a mesma semente produz sempre o mesmo vídeo.

Cada Director/personagem pede um gerador com nome (`rng("life.lexi")`); o gerador
depende só da semente do episódio e do nome, nunca da ordem em que é pedido.
"""
from __future__ import annotations

import hashlib
import random

import numpy as np


def _derive(seed: int, name: str) -> int:
    h = hashlib.blake2b(f"{seed}:{name}".encode(), digest_size=8).digest()
    return int.from_bytes(h, "little")


class SeedBank:
    def __init__(self, seed: int) -> None:
        self.seed = int(seed)

    def py(self, name: str) -> random.Random:
        return random.Random(_derive(self.seed, name))

    def np(self, name: str) -> np.random.Generator:
        return np.random.default_rng(_derive(self.seed, name))
