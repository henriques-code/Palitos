"""Render Engine (Fase 1): render paralelo, com cache por conteúdo, para PNGs e/ou MP4 por pipe.

Desenho:
- Cada processo constrói a SUA fonte de fotogramas (`source_spec.build()`), por isso cada
  processo tem a sua cópia isolada do rig (sem estado partilhado).
- Os fotogramas são distribuídos por blocos contíguos (bom para a cache: fotogramas
  vizinhos repetem SVG em cenas paradas/congeladas).
- Cache por conteúdo: se o SVG de um fotograma for igual ao anterior já rasterizado
  naquele processo, reaproveita o PNG (sem chamar o rsvg).
- O MP4 é escrito por pipe direto para o ffmpeg, na ordem certa.
"""
from __future__ import annotations

import hashlib
import multiprocessing as mp
import os
import time
from collections import OrderedDict
from dataclasses import dataclass, field
from typing import Any, Optional, Protocol

import numpy as np

from .encoder import FFmpegPipe
from .rsvg import png_to_array, svg_to_png


class FrameSource(Protocol):
    n_frames: int
    fps: int
    size: tuple[int, int]

    def frame_svg(self, f: int) -> str: ...


class SourceSpec(Protocol):
    def build(self) -> FrameSource: ...


@dataclass
class RenderStats:
    frames: int = 0
    rsvg_calls: int = 0
    cache_hits: int = 0
    seconds: float = 0.0
    workers: int = 1
    per_frame_ms: float = 0.0
    extra: dict = field(default_factory=dict)

    def to_json(self) -> dict:
        return dict(frames=self.frames, rsvg_calls=self.rsvg_calls, cache_hits=self.cache_hits,
                    seconds=round(self.seconds, 2), workers=self.workers,
                    per_frame_ms=round(self.per_frame_ms, 1), **self.extra)


# ---------------------------------------------------------------- trabalho dentro de cada processo
_SRC: Any = None
_CACHE: "OrderedDict[str, bytes]" = OrderedDict()
_CACHE_MAX = 64
_OUT_SIZE: tuple[int, int] = (1080, 1920)


def _init_worker(spec: SourceSpec, out_size: tuple[int, int]) -> None:
    global _SRC, _OUT_SIZE
    _SRC = spec.build()
    _OUT_SIZE = out_size
    _CACHE.clear()


def _raster(f: int) -> tuple[int, bytes, bool]:
    svg = _SRC.frame_svg(f)
    key = hashlib.blake2b(svg.encode("utf-8"), digest_size=16).hexdigest()
    if key in _CACHE:
        _CACHE.move_to_end(key)
        return f, _CACHE[key], True
    png = svg_to_png(svg, *_OUT_SIZE)
    _CACHE[key] = png
    if len(_CACHE) > _CACHE_MAX:
        _CACHE.popitem(last=False)
    return f, png, False


def _rgb(f: int) -> tuple[int, bytes, bool]:
    """Fontes por camadas (episódios YAML): o processo devolve o fotograma RGB já composto."""
    arr = _SRC.frame_rgb(f)
    if (arr.shape[1], arr.shape[0]) != _OUT_SIZE:
        from PIL import Image
        arr = np.asarray(Image.fromarray(arr).resize(_OUT_SIZE, Image.LANCZOS))
    return f, arr.tobytes(), False


def _job_png(args: tuple[int, str]) -> tuple[int, bool]:
    f, out_dir = args
    f, png, hit = _raster(f)
    with open(os.path.join(out_dir, f"f{f:04d}.png"), "wb") as fh:
        fh.write(png)
    return f, hit


def _job_bytes(f: int) -> tuple[int, bytes, bool]:
    if hasattr(_SRC, "frame_rgb"):
        return _rgb(f)
    return _raster(f)


# ---------------------------------------------------------------- API
def render(spec: SourceSpec, *, png_dir: Optional[str] = None, mp4: Optional[str] = None,
           audio: Optional[str] = None, frames: Optional[range] = None, workers: Optional[int] = None,
           out_size: Optional[tuple[int, int]] = None, crf: int = 20, preset: str = "medium",
           collect_gray: Optional[list] = None) -> RenderStats:
    """Renderiza fotogramas de `spec` para uma pasta de PNGs e/ou um MP4 (pipe)."""
    if not png_dir and not mp4:
        raise ValueError("indicar png_dir e/ou mp4")
    probe = spec.build()                       # valida o episódio e lê n_frames/fps/size
    frames = frames or range(probe.n_frames)
    size = out_size or probe.size
    workers = max(1, workers or os.cpu_count() or 1)
    chunk = max(1, min(16, len(frames) // (workers * 4) or 1))
    stats = RenderStats(workers=workers)
    t0 = time.perf_counter()
    # "spawn" e não "fork": o processo principal pode já ter usado a librsvg/cairo/fontconfig
    # (Framing Guard, verificação antes do render); fazer fork depois disso pode bloquear os filhos.
    ctx = mp.get_context("spawn")
    with ctx.Pool(workers, initializer=_init_worker, initargs=(spec, size)) as pool:
        if mp4:
            enc = FFmpegPipe(mp4, probe.fps, size, audio=audio, crf=crf, preset=preset)
            try:
                rgb_src = hasattr(probe, "frame_rgb")
                for f, payload, hit in pool.imap(_job_bytes, frames, chunksize=chunk):
                    if rgb_src:
                        arr = np.frombuffer(payload, np.uint8).reshape(size[1], size[0], 3)
                    else:
                        arr = png_to_array(payload, "RGB")
                    if png_dir:
                        from PIL import Image
                        Image.fromarray(arr).save(os.path.join(png_dir, f"f{f:04d}.png"))
                    if collect_gray is not None:
                        from PIL import Image
                        collect_gray.append(np.asarray(Image.fromarray(arr).convert("L").resize((270, 480), Image.BILINEAR),
                                                       np.float32) / 255.0)
                    enc.write(arr)
                    stats.frames += 1
                    stats.cache_hits += hit
                enc.close()
            except BaseException:
                enc._p.kill()
                raise
        else:
            os.makedirs(png_dir, exist_ok=True)
            for f, hit in pool.imap_unordered(_job_png, [(f, png_dir) for f in frames], chunksize=chunk):
                stats.frames += 1
                stats.cache_hits += hit
    stats.seconds = time.perf_counter() - t0
    stats.rsvg_calls = stats.frames - stats.cache_hits
    stats.per_frame_ms = 1000 * stats.seconds / max(1, stats.frames)
    return stats
