"""Testes das métricas (Fase 1)."""
import numpy as np

from pce.metrics import logical, pixel


def _video(n=60, h=48, w=27):
    g = np.zeros((n, h, w), np.float32)
    g[30:] = 1.0                      # corte seco no fotograma 30 (muda tudo)
    return g


def test_shot_change_and_hard_cut():
    g = _video()
    shots, hard = pixel.shot_changes(pixel.changed_fraction(g), 30)
    assert shots == [30] and hard == [30]


def test_longest_quiet():
    m = np.zeros(91); m[45] = 0.05
    dur, at = pixel.longest_quiet(m, 30)
    assert dur == 45 / 30 and at == 46 / 30


def test_quiet_windows_detects_static_video():
    m = np.zeros(121)
    assert len(pixel.quiet_windows(m, 30)) == 2


def test_logical_segments():
    segs = [{"t0": 0, "t1": 2, "talk0": 0.05, "talk1": 1.8, "en": "StickBot! One MILLION views. NOW!"},
            {"t0": 2, "t1": 5, "en": None},
            {"t0": 5, "t1": 6, "talk0": 5.1, "talk1": 5.8, "en": "It was ME."}]
    ag = {"lexi": [(-99, "angry", None), (0, "angry", None), (2, "happy", None), (5, "shocked", None)]}
    r = logical.analyze_segments(segs, 18.0, ag)
    assert r.lines == 2 and r.words == 8 and r.hook_words == 5 and r.punchline_words == 3
    assert r.expression_changes == 2 and r.expressions_used == 3
    assert abs(r.first_speech_s - 0.05) < 1e-9
