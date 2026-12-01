"""Cenários reutilizáveis com cache (frente Produção; arq. 10, 14, 25.5).

Os cenários de `codigo/cenarios.py` são desenhados UMA vez por (cenário, dia/noite,
resolução) e guardados em cache no disco, endereçados por conteúdo. Todos os fotogramas
de todos os episódios que usam esse cenário reaproveitam o mesmo PNG.

O cenário é rasterizado com sobreamostragem (1,05×) para o zoom de câmara até 5%
continuar nítido.
"""
from __future__ import annotations

import hashlib
import io
import os

import numpy as np
from PIL import Image

from .. import rules
from ..render.rsvg import svg_to_png
from .isolation import fresh_modules

CACHE_DIR = os.environ.get("PCE_CACHE", os.path.join(os.path.expanduser("~"), ".cache", "pce", "scenery"))
SUPERSAMPLE = rules.MAX_ZOOM


class Scenery:
    version = "1.0.0"

    def __init__(self, cache_dir: str = CACHE_DIR) -> None:
        with fresh_modules():
            import cenarios
            import premium
        self._c, self._p = cenarios, premium
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
        from .scenery_library import LIBRARY
        self.names = tuple(sorted(LIBRARY))
        self.floor_y = float(cenarios.CHAO)
        self.stats = {"hits": 0, "renders": 0}

    def _svg(self, body: str) -> str:
        W, H = rules.WIDTH, rules.HEIGHT
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
                f'{self._p.defs()}{body}</svg>')

    def info(self, name: str):
        from . import scenery_library
        return scenery_library.get(name)

    def layer_svg(self, name: str, layer: str, night: float = 0.0) -> str:
        info = self.info(name)
        if info.source == "depth":
            from . import depth_scenes
            return self._svg(depth_scenes.svg(name, layer))
        if info.source.startswith("legacy:"):
            from .scenery_library import legacy_scene_svg
            if layer == "back":
                return self._svg(legacy_scene_svg(info.source.split(":", 1)[1], name))
            return self._svg("")
        if name not in self._c.CENARIOS:
            raise ValueError(f"cenário desconhecido: {name} (disponíveis: {', '.join(self.names)})")
        if layer == "back":
            return self._svg(self._c.fundo(name, noite=night, dx=0.0, uid="pce"))
        if layer == "front":
            return self._svg(self._c.frente(name, noite=night, dx=0.0))
        raise ValueError("layer tem de ser 'back' ou 'front'")

    def layer(self, name: str, layer: str, night: float = 0.0, supersample: float = SUPERSAMPLE) -> np.ndarray:
        """RGBA (uint8) do cenário, desenhado a W×H×supersample. Fica em cache no disco."""
        svg = self.layer_svg(name, layer, night)
        w, h = round(rules.WIDTH * supersample), round(rules.HEIGHT * supersample)
        key = hashlib.blake2b(f"{w}x{h}|".encode() + svg.encode(), digest_size=16).hexdigest()
        path = os.path.join(self.cache_dir, f"{name}_{layer}_{key}.png")
        if os.path.exists(path):
            self.stats["hits"] += 1
        else:
            png = svg_to_png(svg, w, h)
            tmp = path + ".tmp"
            with open(tmp, "wb") as f:
                f.write(png)
            os.replace(tmp, path)
            self.stats["renders"] += 1
        return np.asarray(Image.open(path).convert("RGBA"))
