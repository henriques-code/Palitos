"""Teste golden: compara fotograma a fotograma duas renderizações do mesmo episódio."""
from __future__ import annotations

import glob
import os

import numpy as np
from PIL import Image


def compare_dirs(dir_a: str, dir_b: str) -> dict:
    fa = {os.path.basename(p): p for p in glob.glob(os.path.join(dir_a, "f*.png"))}
    fb = {os.path.basename(p): p for p in glob.glob(os.path.join(dir_b, "f*.png"))}
    common = sorted(set(fa) & set(fb))
    if not common:
        raise FileNotFoundError("nenhum fotograma em comum")
    identical, worst, worst_name, total_mad = 0, 0.0, None, 0.0
    differing = []
    for n in common:
        a = np.asarray(Image.open(fa[n]).convert("RGB"), np.int16)
        b = np.asarray(Image.open(fb[n]).convert("RGB"), np.int16)
        if a.shape != b.shape:
            raise ValueError(f"{n}: tamanhos diferentes {a.shape} vs {b.shape}")
        d = np.abs(a - b)
        mx = int(d.max())
        if mx == 0:
            identical += 1
            continue
        mad = float(d.mean())
        total_mad += mad
        differing.append({"frame": n, "max_abs": mx, "mean_abs": round(mad, 5),
                          "pixels_changed": int((d.max(axis=2) > 0).sum())})
        if mad > worst:
            worst, worst_name = mad, n
    return {"frames": len(common), "identical_frames": identical,
            "only_in_a": sorted(set(fa) - set(fb))[:10], "only_in_b": sorted(set(fb) - set(fa))[:10],
            "differing_frames": len(differing), "worst_frame": worst_name, "worst_mean_abs": round(worst, 5),
            "mean_abs_over_differing": round(total_mad / len(differing), 5) if differing else 0.0,
            "differing_sample": differing[:20]}
