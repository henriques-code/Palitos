"""Ponte PCE → Remotion (v2.0-R).

O Python continua a ser o CÉREBRO e a VOZ:
  vozes Kokoro + lip sync Rhubarb · Story Director (veto) · Emotion Director (44) · Life Director ·
  Sound Director · masterização −12 LUFS · notas e aprendizagem.
O Remotion é o CORPO: câmaras 2.5D, luz, cenários de 6 camadas, legendas e render.

As personagens continuam a sair do rig APROVADO (regra 22: nada muda no desenho). Cada desenho
único (expressão + braços + boca + piscar) é exportado UMA vez; por fotograma vão só números
(posição, respiração, inclinação). Assim o episódio inteiro cabe em poucos MB.

Rhythm Director (regra do João: nada visualmente igual mais de 2 s): parte os beats longos em
planos de câmara diferentes e verifica a linha do tempo de mudanças visuais antes do render.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil

from .. import rules
from ..adapters.rig_adapter import FOOT_Y
from . import sound
from .episode import EpisodeSpec, build_audio, load_spec
from .frame_source import YamlFrameSource

CAMS = ("CAM_HERO", "CAM_CLOSE", "CAM_EXTREME", "CAM_TOP", "CAM_SIDE", "CAM_OVER_SHOULDER",
        "CAM_PUSH", "CAM_PULL", "CAM_ORBIT", "CAM_DUTCH")
# Plano seguinte quando um beat dura demasiado (complementar ao anterior, nunca igual)
FOLLOW = {"CAM_PUSH": "CAM_CLOSE", "CAM_PULL": "CAM_SIDE", "CAM_HERO": "CAM_SIDE", "CAM_SIDE": "CAM_CLOSE",
          "CAM_CLOSE": "CAM_PUSH", "CAM_EXTREME": "CAM_CLOSE", "CAM_TOP": "CAM_PUSH", "CAM_ORBIT": "CAM_CLOSE",
          "CAM_DUTCH": "CAM_CLOSE", "CAM_OVER_SHOULDER": "CAM_CLOSE"}
MAX_SHOT_S = 1.8          # um plano nunca dura mais do que isto (≤ 2 s com folga)
MAX_STILL_S = 2.0          # regra: nenhum momento visualmente igual mais de 2 s


class ExportSource(YamlFrameSource):
    """Fonte de estados das personagens para episódios com vários cenários (sem desenhar fundo)."""

    def _validate_framing(self) -> None:          # a validação é por cenário (validate_scenes)
        return


def validate_scenes(spec: EpisodeSpec, rig) -> list[str]:
    errs = []
    if len(spec.scenes) < rules.MIN_SCENES:
        errs.append(f"só {len(spec.scenes)} cenários (regra: mínimo {rules.MIN_SCENES} por vídeo)")
    for sid, sc in spec.scenes.items():
        xs = sorted(float(c["x"]) for c in sc["cast"].values())
        for a, b in zip(xs, xs[1:]):
            if b - a < 300 * spec.scale:
                errs.append(f"{sid}: personagens a {b - a:.0f} px (mínimo {300 * spec.scale:.0f})")
        for c, cfg in sc["cast"].items():
            x = float(cfg["x"])
            if x - 170 * spec.scale < rules.SIDE_MARGIN_PX or x + 170 * spec.scale > rules.WIDTH - rules.SIDE_MARGIN_PX:
                errs.append(f"{sid}: {c} em x={x:.0f} fora da margem lateral")
    for b in spec.beats:
        if b.cam and b.cam not in CAMS:
            errs.append(f"beat {b.id}: câmara {b.cam} não existe (biblioteca: {', '.join(CAMS)})")
        for c in [*b.expr, *b.arms, *b.legs]:
            if c not in spec.scenes[b.scene]["cast"]:
                errs.append(f"beat {b.id}: {c} não está no cenário {b.scene}")
    return errs


def plan_shots(spec: EpisodeSpec, segs: list[dict]) -> list[dict]:
    """Rhythm Director: planos de câmara (≤ MAX_SHOT_S cada)."""
    shots = []
    by_id = {s["id"]: s for s in segs}
    for b in spec.beats:
        s = by_id[b.id]
        t0, t1 = s["t0"], s["t1"]
        cam, n = b.cam or "CAM_PUSH", max(1, int((t1 - t0) / MAX_SHOT_S + 0.999))
        step = (t1 - t0) / n
        focus = b.focus or b.who
        for i in range(n):
            shots.append({"beat": b.id, "scene": b.scene, "t0": round(t0 + i * step, 4), "t1": round(t0 + (i + 1) * step, 4),
                          "cam": cam, "focus": focus, "from": b.cam_from, "split": i > 0})
            cam = FOLLOW[cam]
            if i == 0 and b.who and b.who != focus:
                focus = b.who                       # no 2.º plano, a câmara vai para quem fala
    cta = next((s for s in segs if s.get("cta")), None)
    if cta:
        last = shots[-1]
        shots.append({"beat": "cta", "scene": last["scene"], "t0": cta["t0"], "t1": cta["t1"], "cam": "CAM_PULL",
                      "focus": None, "from": None, "split": False})
    return shots


def visual_changes(src: ExportSource, shots: list[dict], segs: list[dict]) -> dict:
    """Linha do tempo de mudanças visuais fortes (plano, cenário, expressão/pose, legenda). Maior intervalo."""
    ev = [s["t0"] for s in shots]
    for c, changes in src._emo_changes.items():
        ev += [t for t, _ in changes]
    for c, ag in src._agenda.items():
        ev += [t for t, *_ in ag if t >= 0]
    ev += [s["t0"] for s in segs if s.get("en") or s.get("cta")]
    ev = sorted({round(t, 3) for t in ev if t >= 0} | {0.0})
    dur = segs[-1]["t1"]
    gaps = [(b - a, a) for a, b in zip(ev, ev[1:] + [dur])]
    worst = max(gaps)
    return {"events": len(ev), "max_gap_s": round(worst[0], 2), "max_gap_at_s": round(worst[1], 2),
            "ok": worst[0] <= MAX_STILL_S}


def export(yaml_path: str, public_dir: str, work_dir: str, force_audio: bool = False) -> dict:
    spec = load_spec(yaml_path)
    os.makedirs(work_dir, exist_ok=True)
    if force_audio or not os.path.exists(os.path.join(work_dir, "timeline.json")):
        build_audio(spec, work_dir)
    with open(os.path.join(work_dir, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)
    segs = tl["timeline"]
    src = ExportSource(spec, work_dir)
    errs = validate_scenes(spec, src.rig)
    if errs:
        raise ValueError("cenários inválidos:\n  - " + "\n  - ".join(errs))
    # som (com cortes de cenário) + master
    snd = sound.direct(src, work_dir)
    shots = plan_shots(spec, segs)
    rhythm = visual_changes(src, shots, segs)
    seg_scene = {b.id: b.scene for b in spec.beats}
    last_scene = spec.beats[-1].scene
    # personagens: desenhos únicos + números por fotograma
    sprites: dict[str, str] = {}
    frames = []
    for f in range(src.n_frames):
        t, seg, states, _ = src.plan(f)
        scene = seg_scene.get(seg["id"], last_scene)
        cast = spec.scenes[scene]["cast"]
        row = []
        for st in states:
            if st.char not in cast:
                continue
            svg = src.rig.inner(st)
            k = hashlib.blake2b(svg.encode(), digest_size=6).hexdigest()
            sprites.setdefault(k, svg)
            x0, y0, x1, y1 = src.rig.bbox(st)
            em, since = src._emotion_at(st.char, t)
            row.append({"c": st.char, "k": k,
                        "x": round(float(cast[st.char]["x"]) + (st.cx - float(spec.cast[st.char]["x"])) + st.shake, 2),
                        "dy": round(st.top - src.top + st.bob, 2), "r": round(st.tilt, 2),
                        "sx": round(st.squash[0], 4), "sy": round(st.squash[1], 4),
                        "box": [round(x0 - st.cx), round(y0 - st.top), round(x1 - st.cx), round(y1 - st.top)],
                        "acc": [em.accent, round(since, 3)] if (em and em.accent and since < 1.2) else None})
        frames.append(row)
    beats = []
    for s in segs:
        b = next((x for x in spec.beats if x.id == s["id"]), None)
        beats.append({"id": s["id"], "t0": s["t0"], "t1": s["t1"], "scene": seg_scene.get(s["id"], last_scene),
                      "caption": s.get("en"), "who": s.get("who"), "cta": s.get("cta"),
                      "emotion": b.emotion if b else None, "fx": b.fx if b else [], "cam": b.cam if b else None, "role": (spec.story or {}).get("beats", {}).get(s["id"])})
    meter = None
    if spec.meter:
        meter = {"scene": spec.meter["scene"],
                 "keys": [[round(src.resolve_time(t), 3), float(v)] for t, v in spec.meter["keys"]]}
    ep = {"id": spec.id, "title": spec.title, "fps": spec.fps, "width": rules.WIDTH, "height": rules.HEIGHT,
          "durationInFrames": src.n_frames, "scale": spec.scale, "footY": FOOT_Y,
          "scenes": spec.scenes, "beats": beats, "shots": shots, "meter": meter,
          "defs": src.rig.defs(), "sprites": sprites, "frames": frames,
          "audio": "master.wav", "rhythm": rhythm, "sound": snd["qc"], "master": snd["master"]}
    os.makedirs(public_dir, exist_ok=True)
    with open(os.path.join(public_dir, "episode.json"), "w", encoding="utf-8") as f:
        json.dump(ep, f, ensure_ascii=False, separators=(",", ":"))
    shutil.copy(os.path.join(work_dir, "master.wav"), os.path.join(public_dir, "master.wav"))
    return {"id": spec.id, "frames": src.n_frames, "sprites": len(sprites), "shots": len(shots), "rhythm": rhythm,
            "sound": snd["qc"], "master": snd["master"],
            "json_mb": round(os.path.getsize(os.path.join(public_dir, "episode.json")) / 1e6, 2)}
