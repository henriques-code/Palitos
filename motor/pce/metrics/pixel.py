"""Métricas de píxeis (arq. 22): medem o vídeo como o espetador o vê.

Trabalham sobre fotogramas reduzidos a cinzento (por omissão 270×480) para serem rápidas.
Todas as funções são puras: recebem arrays e devolvem números/listas.
"""
from __future__ import annotations

import glob
import os
from dataclasses import dataclass, asdict

import numpy as np
from PIL import Image

# Limiares (diferença média absoluta entre fotogramas, escala 0–1), calibrados na Fase 1
# com S03/S05/S06 (ver RELATORIO_S03_S05_S06.md §2): respiração/piscar ≈ 0,001–0,004;
# gesto/expressão ≈ 0,006–0,03.
SUBTLE = 0.0015
SIGNIFICANT = 0.006
# Mudança de plano: fração de píxeis que mudam (> 8/255) FORA da faixa das legendas (20% de cima).
# Nas mudanças de enquadramento dos episódios antigos vale 0,30–0,50; nos cortes secos para outro
# plano (grandes planos, ecrã dividido) vale > 0,70.
CAPTION_BAND = 0.20
PIX_CHANGED = 8 / 255
SHOT_CHANGE = 0.30
HARD_CUT = 0.70
MIN_SHOT_GAP_S = 0.4


def load_gray_dir(png_dir: str, size: tuple[int, int] = (270, 480)) -> np.ndarray:
    files = sorted(glob.glob(os.path.join(png_dir, "f*.png")))
    if not files:
        raise FileNotFoundError(f"sem fotogramas f*.png em {png_dir}")
    return np.stack([np.asarray(Image.open(p).convert("L").resize(size, Image.BILINEAR), np.float32) / 255.0
                     for p in files])


def motion_series(gray: np.ndarray) -> np.ndarray:
    """Diferença média absoluta entre fotogramas consecutivos (o 1.º vale 0)."""
    d = np.abs(np.diff(gray, axis=0)).mean(axis=(1, 2))
    return np.concatenate([[0.0], d])


def changed_fraction(gray: np.ndarray) -> np.ndarray:
    """Fração de píxeis que mudam entre fotogramas, sem a faixa das legendas (o 1.º vale 0)."""
    y0 = int(gray.shape[1] * CAPTION_BAND)
    d = np.abs(np.diff(gray[:, y0:, :], axis=0))
    return np.concatenate([[0.0], (d > PIX_CHANGED).mean(axis=(1, 2))])


def shot_changes(frac: np.ndarray, fps: int) -> tuple[list[int], list[int]]:
    """Fotogramas com mudança de plano (picos locais ≥ SHOT_CHANGE, separados ≥ MIN_SHOT_GAP_S) e, entre eles, os cortes secos."""
    gap = int(MIN_SHOT_GAP_S * fps)
    cand = [i for i in range(1, len(frac)) if frac[i] >= SHOT_CHANGE
            and frac[i] >= frac[i - 1] and (i + 1 >= len(frac) or frac[i] >= frac[i + 1])]
    out: list[int] = []
    for i in cand:
        if out and i - out[-1] < gap:
            if frac[i] > frac[out[-1]]:
                out[-1] = i
            continue
        out.append(i)
    return out, [i for i in out if frac[i] >= HARD_CUT]


def edge_density(gray: np.ndarray) -> np.ndarray:
    """Densidade de contornos por fotograma (proxy de densidade visual / detalhe)."""
    gx = np.abs(np.diff(gray, axis=2)).mean(axis=(1, 2))
    gy = np.abs(np.diff(gray, axis=1)).mean(axis=(1, 2))
    return gx + gy


def longest_quiet(motion: np.ndarray, fps: int, threshold: float = SIGNIFICANT) -> tuple[float, float]:
    """Maior intervalo sem nenhuma mudança significativa. Devolve (duração_s, início_s)."""
    best, best_start, run, start = 0, 0, 0, 0
    for i, m in enumerate(motion[1:], start=1):
        if m < threshold:
            if run == 0:
                start = i
            run += 1
            if run > best:
                best, best_start = run, start
        else:
            run = 0
    return best / fps, best_start / fps


def quiet_windows(motion: np.ndarray, fps: int, window_s: float = 2.0, threshold: float = SIGNIFICANT) -> list[float]:
    """Inícios (s) das janelas de `window_s` sem nenhum fotograma com mudança significativa."""
    w = int(window_s * fps)
    sig = motion >= threshold
    out = []
    i = 1
    while i + w <= len(motion):
        if not sig[i:i + w].any():
            out.append(i / fps)
            i += w
        else:
            i += 1
    return out


@dataclass
class PixelReport:
    frames: int
    fps: int
    duration_s: float
    motion_mean: float
    motion_p90: float
    subtle_coverage: float          # % de fotogramas com algum movimento (≥ SUBTLE)
    significant_per_s: float        # eventos de mudança significativa por segundo (inícios de bursts)
    shot_changes: int
    shot_changes_per_10s: float
    hard_cuts: int
    mean_shot_s: float
    longest_quiet_s: float
    longest_quiet_at_s: float
    quiet_2s_windows: int
    first_change_s: float           # 1.ª mudança significativa (gancho visual)
    motion_first_1s: float
    motion_last_3s: float
    edge_density_mean: float

    def to_json(self) -> dict:
        return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in asdict(self).items()}


def analyze(gray: np.ndarray, fps: int) -> tuple[PixelReport, np.ndarray]:
    m = motion_series(gray)
    n = len(m)
    sig = m >= SIGNIFICANT
    onsets = int(np.sum(sig[1:] & ~sig[:-1]))
    shots, hard = shot_changes(changed_fraction(gray), fps)
    lq, lq_at = longest_quiet(m, fps)
    first = next((i / fps for i in range(1, n) if sig[i]), float("nan"))
    one = max(2, fps)
    rep = PixelReport(
        frames=n, fps=fps, duration_s=n / fps,
        motion_mean=float(m[1:].mean()), motion_p90=float(np.percentile(m[1:], 90)),
        subtle_coverage=float((m[1:] >= SUBTLE).mean()),
        significant_per_s=onsets / (n / fps),
        shot_changes=len(shots), shot_changes_per_10s=len(shots) / (n / fps) * 10, hard_cuts=len(hard),
        mean_shot_s=(n / fps) / (len(shots) + 1),
        longest_quiet_s=lq, longest_quiet_at_s=lq_at,
        quiet_2s_windows=len(quiet_windows(m, fps)),
        first_change_s=first,
        motion_first_1s=float(m[1:one].mean()), motion_last_3s=float(m[-3 * fps:].mean()),
        edge_density_mean=float(edge_density(gray).mean()),
    )
    return rep, m
