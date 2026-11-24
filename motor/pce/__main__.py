"""CLI do PCE (Fase 1).

  python -m pce legacy-render <script> <out_dir> [--png DIR] [--mp4 FILE] [--audio WAV]
                              [--workers N] [--scale 0.5] [--from A --to B]
  python -m pce golden <dir_a> <dir_b> [--json FILE]
  python -m pce analyze <script> <out_dir> --png DIR [--json FILE]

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

    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
