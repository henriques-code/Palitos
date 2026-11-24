"""Testes da v1.0: base de conhecimento, Story Director, notas, Audience/Early Exit, Growth, produção YAML."""
import json
import os
import shutil

import numpy as np
import pytest
import yaml

from pce import rules
from pce.directors.story_director import analyze
from pce.growth.learn import learn
from pce.story.card import KNOWLEDGE_DIR, CardError, load, parse

EP = os.path.join(KNOWLEDGE_DIR, "episodes")


def _card(ep):
    return load(os.path.join(EP, ep, "card.yaml"))


def _segs(ep):
    with open(os.path.join(EP, ep, "legacy_timeline.json")) as f:
        d = json.load(f)
    return d["timeline"], d["DUR"]


def test_rules_wps_band_approved():
    assert rules.WPS_BAND == (1.6, 2.6)


def test_cards_load_and_taxonomy_is_enforced():
    for ep in ("S0003", "S0005", "S0006"):
        assert _card(ep).id == ep
    d = yaml.safe_load(open(os.path.join(EP, "S0006", "card.yaml")))
    d["twist"]["type"] = "plot_twist_typo"
    with pytest.raises(CardError):
        parse(d)
    d = yaml.safe_load(open(os.path.join(EP, "S0006", "card.yaml")))
    for l in d["curiosity"]["loops"]:
        l["main"] = False
    with pytest.raises(CardError):
        parse(d)


def test_story_director_vetoes_s03_and_passes_s06():
    s03 = analyze(_card("S0003"), *_segs("S0003"))
    s06 = analyze(_card("S0006"), *_segs("S0006"))
    failed03 = {g["gate"] for g in s03.gates if not g["ok"]}
    assert s03.veto and "rosto no fotograma 0" in failed03 and "duração 15–22 s" in failed03
    assert not s06.veto and s06.main_loop_closes_at_punch and s06.punch_words == 3


def test_learning_ranks_s06_over_s03_and_flags_exits(tmp_path):
    kd = tmp_path / "knowledge"
    shutil.copytree(KNOWLEDGE_DIR, kd, ignore=shutil.ignore_patterns("catalog.sqlite", "WINNERS_REPORT.md"))
    r03, r06 = learn("S0003", str(kd)), learn("S0006", str(kd))
    assert r06["PRI"] > r03["PRI"]
    kinds03 = {k for _, _, k in r03["early_exits"]}
    assert {"sem rosto no fotograma 0", "cartão final parado", "duração"} <= kinds03
    assert set(r06["windows"]) == {"0-2s", "2-5s", "5-10s", "recompensa final"}


def test_winners_report(tmp_path):
    from pce.growth.growth_director import build_report
    kd = tmp_path / "knowledge"
    shutil.copytree(KNOWLEDGE_DIR, kd, ignore=shutil.ignore_patterns("catalog.sqlite", "WINNERS_REPORT.md"))
    for ep in ("S0003", "S0005", "S0006"):
        learn(ep, str(kd))
    rep = build_report(str(kd))
    assert "Amostra pequena (n = 3)" in rep and "sem dado" in rep
    assert rep.index("S0006") < rep.index("S0003")          # mais forte primeiro
    assert "Confiança: **fraca**" in rep


def test_rig_adapter_isolated_and_order_independent():
    from pce.adapters.rig_adapter import CharState, RigSVG
    a, b = RigSVG(), RigSVG()
    assert a.rig is not b.rig
    k1 = a.arms_mix("down", "cross", 0.55)
    b.arms_mix("down", "cross", 0.2); b.arms_mix("cross", "down", 0.7)
    k2 = b.arms_mix("down", "cross", 0.55)
    assert k1 == k2 and (k1 in a.rig.FRONT) == (k2 in b.rig.FRONT)
    svg = a.draw(CharState("olive", "deadpan", ("cross", "cross"), mouth="D"))
    assert svg.startswith("<g") and "olive" not in a.rig.ARMS
    with pytest.raises(ValueError):
        a.draw(CharState("olive", "expressao_inexistente"))


def test_rsvg_lib_matches_cli_within_antialias_tolerance():
    from pce.render import rsvg_lib
    from pce.render.rsvg import svg_to_array
    if not rsvg_lib.available():
        pytest.skip("librsvg indisponível")
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="200" height="100"><rect width="200" height="100" fill="#7FA03A"/>'
           '<circle cx="60" cy="50" r="30" fill="#E3402F" stroke="#1E1A18" stroke-width="8"/></svg>')
    a = svg_to_array(svg, 200, 100).astype(int)
    b = rsvg_lib.svg_to_rgb(svg, 200, 100).astype(int)
    assert np.abs(a - b).max() <= 8


def test_yaml_episode_validation(tmp_path):
    from pce.production.episode import load_spec
    base = {"id": "X1", "scene": {"environment": "escola"}, "cast": {"olive": {"x": 300}},
            "beats": [{"line": {"who": "olive", "text": "Hi."}}]}
    p = tmp_path / "e.yaml"
    p.write_text(yaml.safe_dump(base))
    assert load_spec(str(p)).beats[0].who == "olive"
    bad = dict(base, cast={"newguy": {"x": 300}})
    p.write_text(yaml.safe_dump(bad))
    with pytest.raises(ValueError):
        load_spec(str(p))
    bad = dict(base, beats=[{"line": {"who": "olive", "text": "Hi."}, "pause": 1.0}])
    p.write_text(yaml.safe_dump(bad))
    with pytest.raises(ValueError):
        load_spec(str(p))
