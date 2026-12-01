"""CLI do PCE (Fase 1).

  python -m pce legacy-render <script> <out_dir> [--png DIR] [--mp4 FILE] [--audio WAV]
                              [--workers N] [--scale 0.5] [--from A --to B]
  python -m pce golden <dir_a> <dir_b> [--json FILE]
  python -m pce analyze <script> <out_dir> --png DIR [--json FILE]
  python -m pce learn S0003 S0005 S0006     (aprendizagem: notas + Audience + Early Exit)
  python -m pce winners [--print]           (Growth Director → WINNERS REPORT)
  python -m pce produce episodes/T0001_teste_motor.yaml [--out DIR] [--workers N]

Correr a partir de PALITOS/motor (para o pacote `pce` estar no caminho).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys

from . import rules
from .adapters.legacy_episode import LegacySpec
from .render import render_engine


def _spec(a) -> LegacySpec:
    env = tuple(tuple(x.split("=", 1)) for x in (a.env or []))
    return LegacySpec(a.script, os.path.abspath(a.out_dir), env)


def cmd_legacy_render(a) -> int:
    spec = _spec(a)
    ep = spec.build()
    frames = range(a.start or 0, min(a.end or ep.n_frames, ep.n_frames))
    size = (round(ep.size[0] * a.scale), round(ep.size[1] * a.scale))
    if a.png:
        os.makedirs(a.png, exist_ok=True)
    st = render_engine.render(spec, png_dir=a.png, mp4=a.mp4, audio=a.audio, frames=frames,
                              workers=a.workers, out_size=size)
    out = {"episode": os.path.basename(a.script), "duration_s": round(ep.duration_s, 3),
           "n_frames": ep.n_frames, "size": size, **st.to_json()}
    print(json.dumps(out, ensure_ascii=False))
    return 0


def cmd_golden(a) -> int:
    from .metrics.golden import compare_dirs
    rep = compare_dirs(a.dir_a, a.dir_b)
    txt = json.dumps(rep, ensure_ascii=False, indent=1)
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            f.write(txt)
    print(txt)
    return 0 if rep["identical_frames"] == rep["frames"] else 1


def cmd_analyze(a) -> int:
    from .metrics import logical, pixel
    ep = _spec(a).build()
    lg = logical.analyze_segments(ep.segments, ep.duration_s, logical.agenda_from_namespace(ep.namespace_get))
    gray = pixel.load_gray_dir(a.png)
    px, motion = pixel.analyze(gray, ep.fps)
    out = {"episode": os.path.basename(a.script), "rules": {"duration_ok": not rules.check_duration(ep.duration_s)},
           "logical": lg.to_json(), "pixel": px.to_json(),
           "motion_per_frame": [round(float(x), 5) for x in motion]}
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "motion_per_frame"}, ensure_ascii=False, indent=1))
    return 0


def cmd_learn(a) -> int:
    from .growth.learn import learn
    for ep in a.ids:
        print(json.dumps(learn(ep), ensure_ascii=False))
    return 0


def cmd_catalog(a) -> int:
    from .growth.catalog import rebuild
    print(rebuild())
    return 0


def cmd_winners(a) -> int:
    from .growth.growth_director import build_report
    out = build_report()
    print(out if a.print else "knowledge/WINNERS_REPORT.md atualizado")
    return 0


def cmd_produce(a) -> int:
    """Frente Produção + Aprendizagem no mesmo passo: YAML → áudio → MP4 → métricas → notas."""
    import time
    import numpy as np
    from .production.episode import load_spec, build_audio
    from .production.frame_source import YamlSpec
    from .metrics import logical, pixel
    spec = load_spec(a.episode)
    out = os.path.abspath(a.out or os.path.join("out", spec.id))
    os.makedirs(out, exist_ok=True)
    t0 = time.perf_counter()
    if a.force_audio or not os.path.exists(os.path.join(out, "timeline.json")):
        build_audio(spec, out)
    t_audio = time.perf_counter() - t0
    with open(os.path.join(out, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)
    viol = rules.check_duration(tl["DUR"])
    # Diretriz 18: Story Director ANTES do render, com poder de veto
    if spec.story:
        from .growth.learn import story_check
        st_an = story_check(spec, out)
        failed = [g for g in st_an["gates"] if not g["ok"]]
        if failed:
            print("⛔ STORY DIRECTOR — a história falha antes do render:")
            for g in failed:
                print(f"   • {g.get('category', '')}: {g['gate']} ({g['detail']})")
            if not a.ignore_veto:
                print("Render cancelado. Corrigir o guião ou usar --ignore-veto (só para testes).")
                return 2
            print("(--ignore-veto: a continuar só porque é um teste)")
    # Retention Director (v1.2): nenhum momento parado > 1,5 s chega ao render
    retention_rep = None
    rpath = os.path.join(out, "retention.json")
    if os.path.exists(rpath):
        os.remove(rpath)                       # decidir sempre de novo a partir do guião atual
    if not a.no_retention:
        from .production import retention as rt
        retention_rep = rt.direct(YamlSpec(os.path.abspath(a.episode), out).build(), out)
        for fx in retention_rep.fixes:
            print(f"🎬 RETENTION {fx.t0:5.2f}s  {fx.kind:<8} {fx.reason}  (intervalo de {fx.gap_s:.1f} s)")
        if retention_rep.after_runs:
            print(f"⚠️  RETENTION: ficam {len(retention_rep.after_runs)} momentos parados: {retention_rep.after_runs}")
    # Sound Director (v1.2): SFX automáticos a partir dos eventos (guião, emoções, widgets, saltos, retenção)
    sound_rep = None
    if not a.no_sound_director and os.path.exists(os.path.join(out, "voice.wav")):
        from .production import sound
        sound_rep = sound.direct(YamlSpec(os.path.abspath(a.episode), out).build(), out)
        q = sound_rep["qc"]
        print(f"🔊 SOUND {q['placed']} SFX colocados · {q['removed']} eliminados · sobreposições {q['sfx_overlaps']} · "
              f"master {sound_rep['master']['lufs']} LUFS / {sound_rep['master']['true_peak_dbtp']} dBTP")
        tl["master"] = sound_rep["master"]
    # Framing Guard + vida: verificação completa (já com as correções) antes de gastar tempo de render
    src_check = YamlSpec(os.path.abspath(a.episode), out).build()
    production = src_check.dry_run()
    with open(os.path.join(out, "production_check.json"), "w", encoding="utf-8") as f:
        json.dump(production, f, ensure_ascii=False, indent=1)
    if production["framing"]["violation_frames"]:
        print(f"⛔ FRAMING GUARD: {production['framing']['violation_frames']} fotogramas com algo protegido fora do ecrã")
        return 3
    gray: list = []
    mp4 = os.path.join(out, f"{spec.id}.mp4")
    st = render_engine.render(YamlSpec(os.path.abspath(a.episode), out), mp4=mp4,
                              audio=os.path.join(out, "master.wav"), workers=a.workers, collect_gray=gray)
    lg = logical.analyze_segments(tl["timeline"], tl["DUR"])
    px_rep, motion = pixel.analyze(np.stack(gray), spec.fps)
    metrics = {"episode": spec.id, "logical": lg.to_json(), "pixel": px_rep.to_json()}
    with open(os.path.join(out, "metrics.json"), "w", encoding="utf-8") as f:
        json.dump(metrics, f, ensure_ascii=False, indent=1)
    with open(os.path.join(out, "motion.json"), "w") as f:
        json.dump([round(float(x), 5) for x in motion], f)
    report = {"episode": spec.id, "mp4": mp4, "duration_s": round(tl["DUR"], 3),
              "rules_violations": [v.detail for v in viol], "master": tl.get("master"), "sfx": tl.get("sfx"),
              "audio_s": round(t_audio, 1), "render": st.to_json()}
    report["production_check"] = {"framing": {k: production["framing"][k] for k in ("frames", "recentred", "zoom_reduced", "violation_frames")},
                                  "life_alive_fraction": production["life_alive_fraction"]}
    if sound_rep is not None:
        report["sound"] = sound_rep["qc"]
        report["master"] = sound_rep["master"]
    if retention_rep is not None:
        report["retention"] = {"version": retention_rep.version, "fixes": len(retention_rep.fixes),
                               "by_kind": {k: sum(f.kind == k for f in retention_rep.fixes) for k in
                                           sorted({f.kind for f in retention_rep.fixes})},
                               "static_before_s": retention_rep.before_runs, "static_after_s": retention_rep.after_runs,
                               "seconds": round(retention_rep.seconds, 1)}
    if spec.story:
        from .growth.learn import learn_produced
        from .metrics.indicators import headline
        report["learning"] = learn_produced(spec, out)
        print("\n▶ " + spec.id + ": " + headline(report["learning"]["indicators"]) + "\n")
    with open(os.path.join(out, "produce_report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1, default=float)
    print(json.dumps(report, ensure_ascii=False, indent=1, default=float) if a.verbose else
          f"(detalhe interno em {os.path.join(out, 'produce_report.json')})")
    return 0


def cmd_export(a) -> int:
    """v2.0-R: exporta um episódio YAML para o Remotion (personagens, timeline, câmaras, som)."""
    from .production.remotion_export import export
    from .production.episode import load_spec
    spec = load_spec(a.episode)
    pub = os.path.abspath(a.public or os.path.join(os.path.dirname(__file__), "..", "..", "remotion", "public", "episodes", spec.id))
    work = os.path.abspath(a.work or os.path.join("out", spec.id))
    rep = export(a.episode, pub, work, force_audio=a.force_audio)
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    print(f"\n▶ render: cd remotion && npx remotion render Episode out/{spec.id}.mp4 --props='{{\"id\":\"{spec.id}\"}}'")
    return 0


def cmd_score_video(a) -> int:
    """v2.0-R: mede um MP4 do Remotion (píxeis + lógica) e calcula as notas e os 3 indicadores."""
    import subprocess
    import numpy as np
    from .production.episode import load_spec
    from .metrics import logical, pixel
    from .growth.learn import learn_produced
    from .metrics.indicators import headline
    spec = load_spec(a.episode)
    work = os.path.abspath(a.work or os.path.join("out", spec.id))
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", a.mp4, "-vf", "scale=270:480,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    gray = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270).astype(np.float32) / 255.0
    with open(os.path.join(work, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)
    lg = logical.analyze_segments(tl["timeline"], tl["DUR"])
    px_rep, motion = pixel.analyze(gray, spec.fps)
    with open(os.path.join(work, "metrics.json"), "w", encoding="utf-8") as f:
        json.dump({"episode": spec.id, "logical": lg.to_json(), "pixel": px_rep.to_json()}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(work, "motion.json"), "w") as f:
        json.dump([round(float(x), 5) for x in motion], f)
    learn = learn_produced(spec, work)
    still = px_rep.longest_quiet_s
    rep = {"episode": spec.id, "frames": int(gray.shape[0]), "longest_still_s": round(still, 2),
           "rule_still_2s": still <= rules.MAX_VISUAL_STILL_S, "pixel": px_rep.to_json(), "learning": learn}
    with open(os.path.join(work, "score_video.json"), "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1, default=float)
    print(json.dumps(rep, ensure_ascii=False, indent=1, default=float) if a.verbose else
          f"maior momento visualmente igual: {still:.2f} s ({'OK' if rep['rule_still_2s'] else 'FALHA'} regra ≤ 2 s)")
    print("\n▶ " + spec.id + ": " + headline(learn["indicators"]))
    return 0


def cmd_platform(a) -> int:
    from .growth.correlation import add_reading
    rec = add_reading(a.id, a.platform, a.date, a.source, views=a.views, unique_viewers=a.unique_viewers,
                      avg_view_duration_s=a.avg_view_duration, pct_viewed=a.pct_viewed, likes=a.likes,
                      comments=a.comments, shares=a.shares)
    print(json.dumps(rec, ensure_ascii=False))
    return 0


def cmd_correlation(a) -> int:
    from .growth.correlation import build_report
    out = build_report()
    print(out if a.print else "knowledge/CORRELATION_REPORT.md atualizado")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="pce", description="Palitoons Cinematic Engine")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("legacy-render", help="renderiza um episódio antigo (script shortNN) com o motor do PCE")
    r.add_argument("script"); r.add_argument("out_dir")
    r.add_argument("--png"); r.add_argument("--mp4"); r.add_argument("--audio")
    r.add_argument("--workers", type=int); r.add_argument("--scale", type=float, default=1.0)
    r.add_argument("--from", dest="start", type=int); r.add_argument("--to", dest="end", type=int)
    r.add_argument("--env", action="append", help="VAR=valor para o script (ex.: HOOK=A)")
    r.set_defaults(fn=cmd_legacy_render)

    g = sub.add_parser("golden", help="compara duas pastas de fotogramas (teste golden)")
    g.add_argument("dir_a"); g.add_argument("dir_b"); g.add_argument("--json")
    g.set_defaults(fn=cmd_golden)

    z = sub.add_parser("analyze", help="métricas lógicas + de píxeis de um episódio já renderizado")
    z.add_argument("script"); z.add_argument("out_dir"); z.add_argument("--png", required=True)
    z.add_argument("--json"); z.add_argument("--env", action="append")
    z.set_defaults(fn=cmd_analyze)

    l = sub.add_parser("learn", help="avalia episódios e guarda notas na base de conhecimento")
    l.add_argument("ids", nargs="+", help="ex.: S0003 S0005 S0006")
    l.set_defaults(fn=cmd_learn)
    c = sub.add_parser("catalog", help="regenera knowledge/catalog.sqlite a partir dos ficheiros")
    c.set_defaults(fn=cmd_catalog)
    w = sub.add_parser("winners", help="Growth Director: gera knowledge/WINNERS_REPORT.md")
    w.add_argument("--print", action="store_true")
    w.set_defaults(fn=cmd_winners)

    pr = sub.add_parser("produce", help="produz um episódio YAML (áudio + MP4 + métricas + notas)")
    pr.add_argument("episode"); pr.add_argument("--out"); pr.add_argument("--workers", type=int)
    pr.add_argument("--force-audio", action="store_true")
    pr.add_argument("--ignore-veto", action="store_true", help="só para testes técnicos")
    ex = sub.add_parser("export", help="v2.0-R: exporta um episódio YAML para o Remotion")
    ex.add_argument("episode"); ex.add_argument("--public"); ex.add_argument("--work")
    ex.add_argument("--force-audio", action="store_true")
    ex.set_defaults(fn=cmd_export)
    sv = sub.add_parser("score-video", help="v2.0-R: notas e métricas de um MP4 renderizado no Remotion")
    sv.add_argument("episode"); sv.add_argument("mp4"); sv.add_argument("--work"); sv.add_argument("--verbose", action="store_true")
    sv.set_defaults(fn=cmd_score_video)
    pr.add_argument("--no-sound-director", action="store_true", help="usa só os SFX do guião (mistura antiga)")
    pr.add_argument("--no-retention", action="store_true", help="desliga o Retention Director (comparações A/B)")
    pr.add_argument("--verbose", action="store_true", help="mostra o relatório interno completo")
    pr.set_defaults(fn=cmd_produce)

    pl = sub.add_parser("platform", help="regista uma leitura REAL de uma plataforma (o que não souber, não pôr)")
    pl.add_argument("id"); pl.add_argument("platform", choices=["youtube", "tiktok", "instagram", "facebook"])
    pl.add_argument("--date", required=True); pl.add_argument("--source", default="introduzido pelo João")
    for n, t in (("views", int), ("unique-viewers", int), ("avg-view-duration", float), ("pct-viewed", float),
                 ("likes", int), ("comments", int), ("shares", int)):
        pl.add_argument(f"--{n}", type=t)
    pl.set_defaults(fn=cmd_platform)
    co = sub.add_parser("correlation", help="Correlation Report: notas × dados reais")
    co.add_argument("--print", action="store_true")
    co.set_defaults(fn=cmd_correlation)

    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
