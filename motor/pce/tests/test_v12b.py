"""Testes da v1.2 (parte 2): Emotion Director, Sound Director, cenários com profundidade, CTA sem cortes."""
import os

import pytest

from pce.production import emotion as em
from pce.production import sound
from pce.render import overlays

_SONS = os.environ.get("SONS", "/home/claude/sons_stub")
needs_sounds = pytest.mark.skipif(not os.path.exists(os.path.join(_SONS, "cartoon", "pop.wav")), reason="sem biblioteca de sons")


@pytest.fixture(autouse=True)
def _sons(monkeypatch):
    monkeypatch.setattr(sound.au, "SONS", _SONS)


def test_emotion_library_is_44_and_uses_only_existing_shapes():
    from pce.adapters.rig_adapter import RigSVG
    assert em.counts() == {"total": 44, "rig": 18, "param": 26}
    r = RigSVG()
    mouths = {v["mouth"] for v in r.rig.E.values()}
    fxs = {f for v in r.rig.E.values() for f in v["fx"]}
    d = em.EmotionDirector(r)
    for e in em.LIB.values():
        assert e.base in r.rig.E
        assert e.face.get("mouth", "smile") in mouths            # regra 22: nenhuma boca nova
        assert set(e.face.get("fx", [])) <= fxs                  # nenhum extra novo
        assert d.rig_key(e.id) in r.rig.E and d.rig_key(e.id) + "@ov" in r.rig.E
        assert all(a in r.rig.ARMS for a in (e.arms or ()))
    assert [d.transition(f)[0] for f in (0, 2, 5, 9)] == ["antic", "overshoot", "settle", "hold"]


def _cue(t, f, src, burst=False):
    return sound.Cue(t, f, src, "teste", burst=burst)


@needs_sounds
def test_sound_director_rules():
    segs = [{"t0": 0, "t1": 2, "talk0": 0.1, "talk1": 1.5}]
    lic = {"cartoon/pop.wav", "cartoon/boing.wav", "cartoon/surpresa.wav"}
    cues = [_cue(0.5, "cartoon/surpresa.wav", "emotion"), _cue(0.6, "cartoon/boing.wav", "beat"),
            _cue(5.0, "cartoon/pop.wav", "retention"), _cue(5.0, "nao/existe.wav", "beat")]
    out = sound.place(cues, segs, 30, lic)
    st = {(c.file, c.status) for c in out}
    assert ("cartoon/boing.wav", "colocado") in st                       # o guião ganha
    assert ("cartoon/surpresa.wav", "eliminado") in st                   # colidia / < 2 s
    assert ("nao/existe.wav", "eliminado") in st                         # sem licença
    assert sound.qc(out)["sfx_overlaps"] == 0
    boing = next(c for c in out if c.file == "cartoon/boing.wav")
    assert boing.ducked and boing.gain_db == pytest.approx(-6.0)         # a voz manda


@needs_sounds
def test_comic_burst_allows_close_sounds():
    lic = {"cartoon/pop.wav", "cartoon/boing.wav"}
    out = sound.place([_cue(1.0, "cartoon/pop.wav", "beat", True), _cue(1.6, "cartoon/boing.wav", "beat", True)], [], 30, lic)
    assert all(c.status == "colocado" for c in out)


def test_cta_text_never_overflows():
    svg = overlays.cta_banner("COULD YOU HOLD IT? COMMENT YES or NO", 1.0)
    assert svg.count("<text") == 2                                       # partiu em 2 linhas


def test_depth_scenes_registered():
    from pce.adapters import depth_scenes, scenery_library as lib
    for name in ("estudio_tv", "sala_exame"):
        info = lib.get(name)
        assert info.source == "depth" and info.key_props and not info.approved   # espera "OK cenário"
        assert depth_scenes.svg(name, "back") and depth_scenes.svg(name, "front")


@pytest.mark.skipif(not os.path.exists("/home/claude/work/S05v4/timeline.json"), reason="precisa do áudio do piloto")
def test_pilot_front_layer_never_covers_and_no_static():
    from pce.production.frame_source import YamlSpec
    y = os.path.join(os.path.dirname(__file__), "..", "..", "..", "episodes", "S05v4_quietest_exam.yaml")
    src = YamlSpec(os.path.abspath(y), "/home/claude/work/S05v4").build()
    d = src.dry_run()
    assert d["front_layer"] and d["framing"]["violation_frames"] == 0
