"""Rasterização SVG → PNG com o rsvg-convert (o mesmo programa do motor atual).

Sem ficheiros temporários: o SVG entra por stdin e o PNG sai por stdout.
"""
from __future__ import annotations

import io
import shutil
import subprocess

import numpy as np
from PIL import Image

RSVG = shutil.which("rsvg-convert") or "rsvg-convert"


def svg_to_png(svg: str, width: int, height: int) -> bytes:
    r = subprocess.run([RSVG, "-w", str(width), "-h", str(height)], input=svg.encode("utf-8"),
                       capture_output=True, check=False)
    if r.returncode != 0 or not r.stdout:
        raise RuntimeError(f"rsvg-convert falhou ({r.returncode}): {r.stderr.decode(errors='replace')[:400]}")
    return r.stdout


def png_to_array(png: bytes, mode: str = "RGB") -> np.ndarray:
    return np.asarray(Image.open(io.BytesIO(png)).convert(mode))


def svg_to_array(svg: str, width: int, height: int, mode: str = "RGB") -> np.ndarray:
    return png_to_array(svg_to_png(svg, width, height), mode)
