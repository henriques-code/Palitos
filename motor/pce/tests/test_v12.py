"""Testes da v1.2: Retention Director (nenhum momento parado > 1,5 s antes do render) e master novo."""
import os
import shutil

import numpy as np
import pytest

from pce import rules
from pce.metrics import pixel as px
from pce.production import retention as rt

T0002 = os.path.join(os.path.dirname(__file__), "..", "..", "..", "episodes", "T0002_teste_estudio.yaml")
WORK = "/home/claude/work/T0002"


def test_static_runs_matches_early_exit_rule():
    fps = 30
    m = np.full(300, 0.02)
    m[60:120] = 0.001          # 2,0 s parado → conta
    m[150:180] = 0.001         # 1,0 s parado → não conta
    m[250:300] = 0.001         # 1,67 s parado, mas depois da CTA → não conta
    runs = rt.static_runs(m, fps, until_s=8.0)
    assert runs == [(60, 120)]
    assert rules.TARGET_STATIC_S == 1.5


def test_fix_roundtrip_and_ladder_order():
    f = rt.Fix("r1", "pose", 1.0, 2.0, char="olive", arms=("cross", "cross"), reason="x", gap_s=1.7)
    assert rt.Fix.from_json(f.to_json()) == f
    assert rt.LADDER == ("reaction", "push", "pose", "fx", "cut")    # ordem aprovada pelo João


def test_master_settings_approved():
    src = open(os.path.join(os.path.dirname(__file__), "..", "..", "..", "codigo", "masterizar.py"),
               encoding="utf-8").read()
    assert "limit=0.87" in src and "range(6)" in src                 # "OK volume" 24/11/2026


@pytest.mark.skipif(not os.path.exists(os.path.join(WORK, "timeline.json")), reason="precisa do áudio do T0002")
def test_retention_director_removes_static_moments_in_t0002(tmp_path):
    from pce.production.frame_source import YamlSpec
    shutil.copy(os.path.join(WORK, "timeline.json"), tmp_path / "timeline.json")
    src = YamlSpec(os.path.abspath(T0002), str(tmp_path)).build()
    rep = rt.direct(src, str(tmp_path))
    assert rep.before_runs, "o T0002 original tinha momentos parados"
    assert rep.after_runs == []
    assert all(f.kind == "reaction" for f in rep.fixes)              # resolvido no 1.º degrau
    beats = {b.id: b for b in src.spec.beats}
    for f in rep.fixes:
        seg = src._seg(f.t0)
        assert f.char != seg.get("who")                              # quem fala não reage a si próprio
        if f.char in beats[seg["id"]].expr:
            assert f.expr is None                                    # não muda a expressão escolhida pelo guião
    # a fonte de render lê as mesmas correções e não corta nada
    src2 = YamlSpec(os.path.abspath(T0002), str(tmp_path)).build()
    assert len(src2.retention) == len(rep.fixes)
    assert src2.dry_run()["framing"]["violation_frames"] == 0
    # determinístico
    again = rt.RetentionDirector(YamlSpec(os.path.abspath(T0002), str(tmp_path)).build()).run()
    assert [f.to_json() for f in again.fixes] == [f.to_json() for f in rep.fixes]
