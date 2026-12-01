"""Testes da v1.1: vida obrigatória, Framing Guard, widgets, veto por categoria, 3 indicadores, correlação."""
import json
import os
import shutil

import pytest

from pce import rules
from pce.production import framing_guard as fg
from pce.production.life import LifeDirector
from pce.production.widgets import Widget


def test_life_is_mandatory_deterministic_and_never_static():
    a = LifeDirector(7, ["olive", "lexi"], 10.0, 30)
    b = LifeDirector(7, ["olive", "lexi"], 10.0, 30)
    fa = [a.frame("olive", f, "neutral", 5.0, False) for f in range(300)]
    fb = [b.frame("olive", f, "neutral", 5.0, False) for f in range(300)]
    assert fa == fb                                                    # mesma semente, mesmo resultado
    assert all(x != y for x, y in zip(fa, fa[1:]))                     # muda em todos os fotogramas
    assert any(x.blink for x in fa)                                    # pisca
    assert {round(x.gaze) for x in fa} == {5}                          # olha para o alvo
    lexi = a.frame("lexi", 10, "neutral", 8.0, False)
    assert lexi.gaze == 0.0 and lexi.tilt != 0.0                       # óculos escuros: olha com o corpo
    assert not any(a.frame("olive", f, "shocked", 0, False).blink for f in range(300))


def test_framing_guard_protects_scene_props_on_zoom():
    clock = (930, 180, 1070, 320)
    chars = [(70, 950, 390, 1520), (380, 950, 700, 1520), (690, 950, 1010, 1520)]
    st = fg.GuardStats()
    x0, y0, vw, vh = fg.solve(540, 1220, 1.04, chars + [clock], st)
    assert x0 <= clock[0] and x0 + vw >= clock[2] and y0 <= clock[1]   # relógio inteiro
    assert vw < rules.WIDTH                                            # o zoom pedido mantém-se quando cabe
    assert not st.violations


def test_framing_guard_reduces_zoom_when_needed_and_reports_impossible():
    st = fg.GuardStats()
    x0, y0, vw, vh = fg.solve(540, 960, 1.05, [(5, 10, 1075, 1910)], st)
    assert vw == pytest.approx(rules.WIDTH) and st.zoom_reduced == 1
    st2 = fg.GuardStats()
    fg.solve(540, 960, 1.0, [(-50, 100, 300, 400)], st2)
    assert st2.violations


def test_widgets_counter_and_timer():
    c = Widget("v", "counter", (0, 0, 400, 300), ((1.0, 12), (3.0, 1_000_000)), "LIKES", "exp")
    assert c.value(0.5) == 12 and c.value(3.5) == 1_000_000 and 12 < c.value(2.0) < 1_000_000
    assert c.active(2.0) and not c.active(3.5)
    t = Widget("t", "timer", (0, 0, 300, 120), ((0.0, 20), (10.0, 0)))
    assert "0:20" in t.svg(0.0) and "0:00" in t.svg(10.0) and "#FF4F5E" in t.svg(9.0)


def test_story_gates_by_category_include_twist_and_final():
    from pce.directors.story_director import analyze
    from pce.story.card import KNOWLEDGE_DIR, load
    ep = os.path.join(KNOWLEDGE_DIR, "episodes", "S0003")
    card = load(os.path.join(ep, "card.yaml"))
    tl = json.load(open(os.path.join(ep, "legacy_timeline.json")))
    an = analyze(card, tl["timeline"], tl["DUR"])
    cats = {g["category"] for g in an.gates}
    assert {"Hook", "Conflito", "Curiosidade", "Twist", "Final", "Duração"} <= cats
    failed = {(g["category"], g["gate"]) for g in an.gates if not g["ok"]}
    assert ("Final", "sem cartão final parado") in failed and ("Hook", "rosto no fotograma 0") in failed


def test_indicators_three_numbers(tmp_path):
    from pce.growth.learn import learn
    from pce.story.card import KNOWLEDGE_DIR
    kd = tmp_path / "k"
    shutil.copytree(KNOWLEDGE_DIR, kd, ignore=shutil.ignore_patterns("catalog.sqlite", "*.md"))
    r03, r06 = learn("S0003", str(kd)), learn("S0006", str(kd))
    for r in (r03, r06):
        assert set(r["indicators"]) == {"viral_potential", "story_strength", "production_quality"}
        assert all(0 <= v <= 100 for v in r["indicators"].values())
    assert r06["indicators"]["story_strength"] > r03["indicators"]["story_strength"]


def test_correlation_needs_enough_data_and_spearman(tmp_path):
    from pce.growth.correlation import add_reading, build_report, spearman
    from pce.story.card import KNOWLEDGE_DIR
    assert spearman([1, 2, 3, 4, 5], [10, 20, 30, 40, 50]) == pytest.approx(1.0)
    assert spearman([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]) == pytest.approx(-1.0)
    kd = tmp_path / "k"
    shutil.copytree(KNOWLEDGE_DIR, kd, ignore=shutil.ignore_patterns("catalog.sqlite", "*.md"))
    rec = add_reading("S0006", "youtube", "2026-11-24", "teste", str(kd), views=100, likes=5)
    assert rec["pct_viewed"] is None and rec["likes"] == 5
    rep = build_report(str(kd))
    assert "Insuficiente" in rep and "+1.00" not in rep
