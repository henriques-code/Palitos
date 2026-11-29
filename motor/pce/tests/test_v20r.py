"""Testes v2.0-R: biblioteca de poses, ecossistema de 100 cenários, regras de cenários e ritmo, ponte Remotion."""
import os

import pytest

from pce import rules
from pce.library import poses, scenes_catalog
from pce.production import remotion_export as rx

E008 = os.path.join(os.path.dirname(__file__), "..", "..", "..", "episodes", "E008_gus_silent_anywhere.yaml")


def test_pose_library_is_universal_and_valid():
    s = poses.summary()
    assert s["total"] >= 150 and s["frente_precisa_rig"] == 0
    for p in poses.POSES:
        assert set(p.arms) <= poses.RIG_ARMS and p.legs in poses.RIG_LEGS
        assert p.prioridade in ("P0", "P1", "P2")
    assert len({p.id for p in poses.POSES}) == len(poses.POSES)


def test_scene_ecosystem_has_100_places_with_layers():
    cat = scenes_catalog.catalog()
    assert len(cat) == 100 and len({c["id"] for c in cat}) == 100
    assert all(len(c["camadas"]) >= rules.MIN_SCENE_LAYERS for c in cat)
    assert all(c["luz"].startswith("LIGHT_") and c["recorrente"] for c in cat)


def test_episode_rules_min_scenes_and_rhythm():
    from pce.production.episode import load_spec
    spec = load_spec(E008)
    assert len(spec.scenes) >= rules.MIN_SCENES
    assert all(b.cam in rx.CAMS for b in spec.beats)
    segs, t = [], 0.0
    for b in spec.beats:
        d = b.pause or 2.0
        segs.append({"id": b.id, "t0": t, "t1": t + d, "who": b.who})
        t += d
    shots = rx.plan_shots(spec, segs)
    assert max(s["t1"] - s["t0"] for s in shots) <= rx.MAX_SHOT_S + 1e-6
    assert all(a["cam"] != b["cam"] or a["beat"] != b["beat"] for a, b in zip(shots, shots[1:]))


@pytest.mark.skipif(not os.path.exists("/home/claude/work/E008/timeline.json"), reason="precisa do áudio do E008")
def test_export_validates_scenes():
    from pce.production.episode import load_spec
    from pce.production.remotion_export import ExportSource, validate_scenes
    spec = load_spec(E008)
    src = ExportSource(spec, "/home/claude/work/E008")
    assert validate_scenes(spec, src.rig) == []
