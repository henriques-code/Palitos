"""Rasterização SVG dentro do processo (librsvg + cairo por ctypes), sem arrancar o rsvg-convert.

Porquê: medido na v1.0, ~54 ms de cada fotograma eram só o arranque do programa
rsvg-convert. Aqui a mesma biblioteca de desenho (librsvg/cairo) corre dentro do
processo de render e devolve o RGBA diretamente (sem PNG pelo meio).

Se a biblioteca não existir (ex.: Windows sem GTK), `available()` é False e o motor
continua com o rsvg-convert (render/rsvg.py). O resultado de ambos é validado por teste.
"""
from __future__ import annotations

import ctypes
import ctypes.util
from typing import Optional

import numpy as np

_LIBS: Optional[tuple] = None


class _Rect(ctypes.Structure):
    _fields_ = [("x", ctypes.c_double), ("y", ctypes.c_double), ("width", ctypes.c_double), ("height", ctypes.c_double)]


def _load() -> Optional[tuple]:
    global _LIBS
    if _LIBS is not None:
        return _LIBS or None
    try:
        rsvg = ctypes.CDLL(ctypes.util.find_library("rsvg-2") or "librsvg-2.so.2")
        cairo = ctypes.CDLL(ctypes.util.find_library("cairo") or "libcairo.so.2")
        gobj = ctypes.CDLL(ctypes.util.find_library("gobject-2.0") or "libgobject-2.0.so.0")
    except OSError:
        _LIBS = ()
        return None
    rsvg.rsvg_handle_new_from_data.restype = ctypes.c_void_p
    rsvg.rsvg_handle_new_from_data.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.POINTER(ctypes.c_void_p)]
    rsvg.rsvg_handle_render_document.restype = ctypes.c_int
    rsvg.rsvg_handle_render_document.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(_Rect), ctypes.POINTER(ctypes.c_void_p)]
    cairo.cairo_image_surface_create.restype = ctypes.c_void_p
    cairo.cairo_image_surface_create.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int]
    cairo.cairo_create.restype = ctypes.c_void_p
    cairo.cairo_create.argtypes = [ctypes.c_void_p]
    cairo.cairo_image_surface_get_data.restype = ctypes.POINTER(ctypes.c_ubyte)
    cairo.cairo_image_surface_get_data.argtypes = [ctypes.c_void_p]
    cairo.cairo_image_surface_get_stride.restype = ctypes.c_int
    cairo.cairo_image_surface_get_stride.argtypes = [ctypes.c_void_p]
    for fn in ("cairo_surface_flush", "cairo_surface_destroy"):
        getattr(cairo, fn).argtypes = [ctypes.c_void_p]
    cairo.cairo_destroy.argtypes = [ctypes.c_void_p]
    gobj.g_object_unref.argtypes = [ctypes.c_void_p]
    _LIBS = (rsvg, cairo, gobj)
    return _LIBS


def available() -> bool:
    return bool(_load())


def svg_to_premult_bgra(svg: str, width: int, height: int) -> np.ndarray:
    """Devolve (H, W, 4) uint8 em BGRA pré-multiplicado (formato nativo do cairo ARGB32)."""
    libs = _load()
    if not libs:
        raise RuntimeError("librsvg/cairo indisponíveis")
    rsvg, cairo, gobj = libs
    data = svg.encode("utf-8")
    err = ctypes.c_void_p()
    h = rsvg.rsvg_handle_new_from_data(data, len(data), ctypes.byref(err))
    if not h:
        raise RuntimeError("librsvg: SVG inválido")
    surf = cairo.cairo_image_surface_create(0, width, height)        # CAIRO_FORMAT_ARGB32
    cr = cairo.cairo_create(surf)
    try:
        ok = rsvg.rsvg_handle_render_document(h, cr, ctypes.byref(_Rect(0, 0, width, height)), ctypes.byref(err))
        if not ok:
            raise RuntimeError("librsvg: falhou a desenhar")
        cairo.cairo_surface_flush(surf)
        stride = cairo.cairo_image_surface_get_stride(surf)
        ptr = cairo.cairo_image_surface_get_data(surf)
        buf = np.ctypeslib.as_array(ptr, shape=(height * stride,))
        return buf.reshape(height, stride)[:, : width * 4].reshape(height, width, 4).copy()
    finally:
        cairo.cairo_destroy(cr)
        cairo.cairo_surface_destroy(surf)
        gobj.g_object_unref(h)


def over(bg_rgb: np.ndarray, fg_premult_bgra: np.ndarray) -> np.ndarray:
    """Compõe o SVG (pré-multiplicado) por cima de um fundo RGB opaco."""
    fg = fg_premult_bgra.astype(np.uint16)
    a = fg[..., 3:4]
    rgb = fg[..., [2, 1, 0]]
    out = rgb + (bg_rgb.astype(np.uint16) * (255 - a) + 127) // 255
    return np.clip(out, 0, 255).astype(np.uint8)


def svg_to_rgb(svg: str, width: int, height: int) -> np.ndarray:
    """SVG opaco (fundo branco por baixo, como o PNG do rsvg-convert visto num leitor)."""
    return over(np.full((height, width, 3), 255, np.uint8), svg_to_premult_bgra(svg, width, height))
