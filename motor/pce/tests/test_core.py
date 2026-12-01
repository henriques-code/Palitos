"""Testes do núcleo da Fase 1: regras, base de tempo, linha temporal, eventos, contratos, isolamento."""
import sys

import pytest

from pce import rules
from pce.contracts.director import DirectorSpec, EpisodeContext, run_director
from pce.contracts.registry import parse_ref
from pce.core import easing
from pce.core.events import EventBus, make
from pce.core.rng import SeedBank
from pce.core.timebase import Timebase
from pce.core.timeline import Key, Timeline, TimelinePatch, Track


# ---------------------------------------------------------------- regras
def test_rules_hard_limits():
    assert rules.MAX_ZOOM == 1.05
    assert (rules.MIN_DURATION_S, rules.MAX_DURATION_S) == (15.0, 22.0)
    assert rules.LOUDNESS_LUFS == -12.0
    assert set(rules.CAST) == {"matchy", "olive", "grandpa", "gus", "stickbot", "lagzilla", "lexi"}
    assert abs(sum(rules.PRI_WEIGHTS.values()) - 1.0) < 1e-9


def test_rules_checks():
    assert rules.check_duration(18.37) == []
    assert rules.check_duration(29.0)[0].rule == "duration"          # o erro do S03
    assert rules.check_cast(["lexi", "newguy"])[0].rule == "cast"
    assert rules.clamp_zoom(1.2) == 1.05 and rules.clamp_zoom(0.9) == 1.0
    assert rules.clamp_roll(-9) == -3.0


def test_cast_is_read_only():
    with pytest.raises(TypeError):
        rules.CAST["newguy"] = "af_x"


# ---------------------------------------------------------------- tempo e curvas
def test_timebase_matches_legacy_nfr():
    tb = Timebase(30)
    assert tb.frame_count(18.38) == int(18.38 * 30)
    assert tb.to_frame(1.0) == 30 and tb.to_seconds(45) == 1.5
    assert tb.to_samples(30, 48000) == 48000


def test_easing_endpoints():
    for name, fn in easing.CURVES.items():
        assert fn(0.0) == pytest.approx(0.0, abs=1e-9), name
        assert fn(1.0) == pytest.approx(1.0, abs=1e-9), name
    assert easing.back_out(0.6) > 1.0            # overshoot existe
    assert easing.smooth(0.5) == 0.5


# ---------------------------------------------------------------- linha temporal
def test_track_sampling():
    t = Track("zoom", [Key(0, 1.0), Key(30, 1.04, "linear"), Key(60, 1.04)])
    assert t.sample(0) == 1.0 and t.sample(15) == pytest.approx(1.02)
    assert t.sample(45) == 1.04 and t.sample(999) == 1.04
    e = Track("emotion.lexi", [Key(0, "happy"), Key(10, "shocked", "step")])
    assert e.sample(9) == "happy" and e.sample(10) == "shocked"
    assert e.changes() == [0, 10]


def test_track_rejects_duplicate_frames():
    with pytest.raises(ValueError):
        Track("x", [Key(5, 1), Key(5, 2)])


def test_timeline_is_immutable_and_versioned():
    tl = Timeline(100, 30)
    tl2 = tl.apply(TimelinePatch("camera@1.0.0", {"camera": Track("camera", [Key(0, 1.0)])}))
    assert "camera" not in tl.tracks and "camera" in tl2.tracks
    assert tl2.history == ("camera@1.0.0",)


def test_timeline_enforces_declared_writes():
    tl = Timeline(100, 30)
    patch = TimelinePatch("fx@1.0.0", {"camera": Track("camera")})
    with pytest.raises(PermissionError):
        tl.apply(patch, allowed_writes=["fx"])
    tl.apply(TimelinePatch("life@1.0.0", {"life.lexi": Track("life.lexi")}), allowed_writes=["life.*"])


# ---------------------------------------------------------------- eventos
def test_events_validation_and_order():
    with pytest.raises(ValueError):
        make(3, "typo_event")
    bus = EventBus([make(20, "cut"), make(5, "land", "blocking.matchy", 0.8, pos=(1, 2))])
    assert [e.frame for e in bus] == [5, 20]
    assert bus.of_type("land")[0].get("pos") == (1, 2)


# ---------------------------------------------------------------- aleatório
def test_seedbank_is_order_independent():
    a, b = SeedBank(606), SeedBank(606)
    x1 = a.py("life.lexi").random(); a.py("life.olive").random()
    b.py("life.olive").random(); x2 = b.py("life.lexi").random()
    assert x1 == x2
    assert SeedBank(606).py("life.lexi").random() != SeedBank(607).py("life.lexi").random()


# ---------------------------------------------------------------- contratos
class _GoodDirector:
    spec = DirectorSpec("demo", "1.0.0", reads=("story",), writes=("camera",), emits=("cut",))

    def run(self, ctx, tl):
        ctx.decide(self.spec.tag, 0, "full_body", "teste")
        return TimelinePatch(self.spec.tag, {"camera": Track("camera", [Key(0, 1.0)])}, (make(0, "cut"),))


class _BadDirector(_GoodDirector):
    def run(self, ctx, tl):
        return TimelinePatch(self.spec.tag, {"camera": Track("camera")}, (make(0, "impact"),))


def test_director_contract():
    ctx = EpisodeContext("S0006", 606, Timebase())
    tl = run_director(_GoodDirector(), ctx, Timeline(50, 30))
    assert tl.history == ("demo@1.0.0",) and len(ctx.decisions) == 1
    with pytest.raises(PermissionError):
        run_director(_BadDirector(), ctx, Timeline(50, 30))


def test_spec_validation():
    with pytest.raises(ValueError):
        DirectorSpec("x", "1.0")
    with pytest.raises(ValueError):
        DirectorSpec("x", "1.0.0", emits=("nope",))
    assert parse_ref("pce.directors.camera_director:CameraDirector@1") == (
        "pce.directors.camera_director", "CameraDirector", 1)
    with pytest.raises(ValueError):
        parse_ref("camera")


# ---------------------------------------------------------------- isolamento do rig (lacuna G4)
def test_rig_isolation():
    from pce.adapters.isolation import fresh_modules
    with fresh_modules():
        import rig, rig_plus  # noqa: F401
        rig_a = rig
        rig_a.ARMS["__contaminado__"] = [(0, 0)]
    with fresh_modules():
        import rig
        rig_b = rig
    assert rig_a is not rig_b
    assert "__contaminado__" not in rig_b.ARMS
    assert "rig" not in sys.modules or sys.modules["rig"] not in (rig_a, rig_b)
