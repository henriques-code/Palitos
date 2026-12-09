"""Sound Director automático (v1.2, arq. 13): o som nasce dos eventos da linha temporal.

Eventos recolhidos (por prioridade):
  9  beat.sfx            — som pedido no guião (o João/argumentista manda)
  7  widget              — contador começa a subir · temporizador chega a 0
  6  emotion             — dica de som da emoção (Emotion Director), na troca de expressão
  5  cta                 — notificação na chamada para ação
  4  hop                 — salto de uma personagem (boing)
  2  retention           — "take" de reação do Retention Director (pop discreto)

Regras impostas (regras 14, 20, 31 e doc 06 §8):
  - nunca 2 SFX a tocar ao mesmo tempo (guarda de 120 ms); se colidir, atrasa até 4 fotogramas depois
    do fim do outro ou é eliminado — e fica escrito porquê;
  - no máximo 1 SFX a cada 2 s, exceto em beats `comic_burst: true`;
  - a voz manda: SFX por cima de fala leva −6 dB (ducking);
  - só sons listados em sons/sons_licencas.csv (CC0/sintetizados);
  - saída auditável: sfx_cues.json (colocados + eliminados com a razão) e QC de sobreposições = 0.
"""
from __future__ import annotations

import csv
import json
import os
from dataclasses import dataclass, asdict

import numpy as np
import soundfile as sf

from .. import rules
from ..adapters import audio_adapter as au

GUARD_S = 0.12
DELAY_MAX_F = 4
DUCK_DB = -6.0
PRIORITY = {"beat": 9, "widget": 7, "emotion": 6, "cta": 5, "hop": 4, "cut": 3, "retention": 2}
GAIN_DB = {"beat": 0.0, "widget": -6.0, "emotion": -8.0, "cta": -8.0, "hop": -10.0, "cut": -9.0, "retention": -14.0}
DEFAULTS = {"hop": "cartoon/boing.wav", "retention": "cartoon/pop.wav", "cta": "cartoon/notificacao.wav",
            "counter": "cartoon/apito_sobe.wav", "timer_end": "cartoon/microondas_bip.wav"}
# v1.3 (09/12/2026): sons REAIS da biblioteca em vez de repetir sempre os mesmos sintéticos de cartoon/.
# Só para cues automáticos (emoção, corte, retenção, CTA, salto, widget); o que o guião pede (beat.sfx) vale sempre.
# Escolha determinística por episódio (id + ordem), sem repetir o mesmo ficheiro dentro do episódio enquanto houver alternativas.
REAL_POOLS = {
    "cartoon/whoosh_rapido.wav": [("objetos/cloth_belt.wav", None), ("objetos/cloth_1.wav", None), ("objetos/cloth_2.wav", None),
                                  ("objetos/cloth_3.wav", None), ("objetos/cloth_4.wav", None), ("portas/door_open_1.wav", 0.6)],
    "cartoon/pop.wav": [("objetos/book_place_1.wav", None), ("objetos/book_place_2.wav", None), ("objetos/book_place_3.wav", None),
                        ("objetos/chop.wav", None), ("impactos_quedas/drop_002.wav", None), ("impactos_quedas/drop_003.wav", None)],
    "cartoon/surpresa.wav": [("impactos_pancadas/impact_soft_heavy_001.wav", None), ("impactos_pancadas/impact_soft_medium_002.wav", None),
                             ("multidao/fs763993_crwdreac_crowd_gasping_in_surprise_voice.wav", 0.9)],
    "cartoon/apito_desce.wav": [("multidao/fs547589_awwwww.wav", 1.1), ("multidao/fs124996_aww.wav", 1.1)],
    "cartoon/notificacao.wav": [("telemovel_interface/confirmation_001.wav", None), ("telemovel_interface/confirmation_002.wav", None),
                                ("telemovel_interface/confirmation_003.wav", None), ("telemovel_interface/confirmation_004.wav", None)],
    "cartoon/boing.wav": [("impactos_quedas/drop_001.wav", None), ("impactos_quedas/drop_004.wav", None),
                          ("passos/footstep_carpet_001.wav", None), ("passos/footstep_carpet_002.wav", None)],
    "cartoon/brilho.wav": [("campainhas/fs879797_shine_chime.wav", 1.0)],
    "cartoon/apito_sobe.wav": [("campainhas/fs879797_shine_chime.wav", 1.0), ("telemovel_interface/confirmation_003.wav", None)],
}


def _real_picker(ep_id: str):
    import random
    used: dict[str, int] = {}

    def pick(file: str, cap=None):
        pool = REAL_POOLS.get(file)
        if not pool:
            return file, cap
        order = list(pool)
        random.Random(f"{ep_id}:{file}").shuffle(order)
        i = used.get(file, 0)
        used[file] = i + 1
        f, c = order[i % len(order)]
        return f, c
    return pick


LICENSES = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "sons", "sons_licencas.csv"))


@dataclass
class Cue:
    t: float
    file: str
    source: str            # beat | widget | emotion | cta | hop | retention
    why: str
    gain: float = 1.0      # linear, pedido pelo guião (beat) ou 1
    burst: bool = False
    max_s: float | None = None   # corta o som (com fade de 60 ms): "barriga/x.wav@0.1~1.2"
    dur: float = 0.0
    priority: int = 0
    gain_db: float = 0.0
    ducked: bool = False
    status: str = "pending"
    reason: str = ""


def licensed() -> set[str]:
    if not os.path.exists(LICENSES):
        return set()
    with open(LICENSES, encoding="utf-8") as f:
        return {r["ficheiro"].replace("\\", "/") for r in csv.DictReader(f)}


def _sfx_list(v) -> list[tuple[str, float]]:
    """beat.sfx: "cartoon/pop.wav", "a.wav@0.3" ou lista destes."""
    if not v:
        return []
    out = []
    for item in (v if isinstance(v, list) else [v]):
        name, _, rest = str(item).partition("@")
        off, _, cap = rest.partition("~")
        out.append((name.strip(), float(off) if off else 0.02, float(cap) if cap else None))
    return out


def collect(src) -> list[Cue]:
    """Eventos sonoros de um episódio já planeado (YamlFrameSource com emoções e correções)."""
    spec, cues = src.spec, []
    R = _real_picker(getattr(spec, "id", "EP"))
    for b in spec.beats:
        seg = src._seg_by_id[b.id]
        for name, off, cap in _sfx_list(b.sfx):
            cues.append(Cue(seg["t0"] + off, name, "beat", f"guião ({b.id})", b.sfx_gain, b.comic_burst, max_s=cap))
        for c in b.hop:
            f, cap = R(DEFAULTS["hop"])
            cues.append(Cue(seg["t0"] + 0.55, f, "hop", f"salto de {c} ({b.id})", burst=b.comic_burst, max_s=cap))
    for c, changes in src._emo_changes.items():
        for t0, name in changes:
            em = src.emo.get(name)
            if em and em.sfx:
                seg = src._seg(t0 + 1e-3)
                beat = src._beat(seg)
                f, cap = R(em.sfx)
                cues.append(Cue(t0 + 0.04, f, "emotion", f"{c} → {name}", burst=bool(beat and beat.comic_burst), max_s=cap))
    for w in src.widgets:
        if w.type == "counter" and len(w.keys) >= 2:
            ch = next(((a, b) for a, b in zip(w.keys, w.keys[1:]) if a[1] != b[1]), None)
            if ch:
                cues.append(Cue(ch[0][0] + 0.02, DEFAULTS["counter"], "widget", f"contador {w.id} começa a subir"))
        if w.type == "timer" and w.keys:
            t_end = next((t for t, v in w.keys if float(v) <= 0), None)
            if t_end is not None:
                prev = src._beat(src._seg(max(0.0, t_end - 0.05)))
                cues.append(Cue(t_end, DEFAULTS["timer_end"], "widget", f"temporizador {w.id} chega a 0",
                                burst=bool(prev and prev.comic_burst)))
    prev_scene = None
    for b in spec.beats:                          # v2.0-R: whoosh na mudança de cenário
        if b.scene and prev_scene and b.scene.split("__")[0] != prev_scene.split("__")[0]:
            f, cap = R("cartoon/whoosh_rapido.wav")
            cues.append(Cue(src._seg_by_id[b.id]["t0"] - 0.12, f, "cut",
                            f"mudança de cenário → {b.scene}", max_s=cap))
        prev_scene = b.scene or prev_scene
    for x in getattr(src, "retention", []):
        if x.kind == "reaction":
            f, cap = R(DEFAULTS["retention"])
            cues.append(Cue(x.t0 + 0.02, f, "retention", x.reason, max_s=cap))
    cta = next((s for s in src.segments if s.get("cta")), None)
    if cta:
        prev_b = next((b for b in reversed(spec.beats) if src._seg_by_id[b.id]["t0"] < cta["t0"]), None)
        f, cap = R(DEFAULTS["cta"])
        cues.append(Cue(cta["t0"] + 0.3, f, "cta", "chamada para ação", burst=bool(prev_b and prev_b.comic_burst), max_s=cap))
    return cues


def place(cues: list[Cue], segments: list[dict], fps: int, lic: set[str] | None = None) -> list[Cue]:
    """Aplica as regras: licença, prioridade, sem sobreposição, 1 SFX/2 s, ducking."""
    lic = licensed() if lic is None else lic
    talks = [(s["talk0"], s["talk1"]) for s in segments if "talk0" in s]
    placed: list[Cue] = []
    for c in cues:
        c.priority = PRIORITY[c.source]
        c.gain_db = GAIN_DB[c.source]
    for c in sorted(cues, key=lambda c: (-c.priority, c.t)):
        if lic and c.file not in lic:
            c.status, c.reason = "eliminado", "sem licença registada em sons_licencas.csv"
            continue
        try:
            c.dur = au.load_sfx(c.file, au.SR).shape[0] / au.SR
            if c.max_s:
                c.dur = min(c.dur, c.max_s)
        except Exception as e:                          # noqa: BLE001
            c.status, c.reason = "eliminado", f"ficheiro em falta ({e.__class__.__name__})"
            continue
        t = c.t
        for _ in range(3):
            clash = next((p for p in placed if t < p.t + p.dur + GUARD_S and p.t < t + c.dur + GUARD_S), None)
            if clash is None:
                break
            nt = clash.t + clash.dur + GUARD_S
            if nt - c.t > DELAY_MAX_F / fps:
                t = None
                c.status, c.reason = "eliminado", f"sobrepunha-se a {clash.file} ({clash.source}, prioridade {clash.priority})"
                break
            t = nt
        if t is None:
            continue
        near = next((p for p in placed if abs(p.t - t) < rules.SFX_MIN_GAP_S and not (p.burst and c.burst)), None)
        if near is not None:
            c.status, c.reason = "eliminado", f"≤ 1 SFX a cada 2 s ({near.file} a {near.t:.2f} s)"
            continue
        c.t = round(t, 4)
        if any(a < c.t + c.dur and c.t < b for a, b in talks):
            c.ducked, c.gain_db = True, c.gain_db + DUCK_DB
        c.status = "colocado"
        placed.append(c)
    return sorted(cues, key=lambda c: c.t)


def qc(cues: list[Cue]) -> dict:
    p = sorted((c for c in cues if c.status == "colocado"), key=lambda c: c.t)
    overlaps = sum(1 for a, b in zip(p, p[1:]) if b.t < a.t + a.dur)
    return {"placed": len(p), "removed": sum(c.status == "eliminado" for c in cues), "sfx_overlaps": overlaps,
            "ducked": sum(c.ducked for c in p), "by_source": {s: sum(c.source == s for c in p) for s in PRIORITY}}


def direct(src, out_dir: str) -> dict:
    """Coloca os SFX por cima da voz (voice.wav), grava mix.wav + master.wav + sfx_cues.json."""
    voice_p = os.path.join(out_dir, "voice.wav")
    voice, sr = sf.read(voice_p, dtype="float32")
    cues = place(collect(src), src.segments, src.fps)
    audio = voice.copy()
    for c in cues:
        if c.status != "colocado":
            continue
        x = au.load_sfx(c.file, sr)[: int(c.dur * sr)].copy()
        fade = min(len(x), int(0.06 * sr))
        if c.max_s and fade:
            x[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
        x = x * c.gain * 10 ** (c.gain_db / 20)
        s = int(c.t * sr)
        n = max(0, min(len(x), len(audio) - s))
        audio[s:s + n] += x[:n]
    mix = os.path.join(out_dir, "mix.wav")
    sf.write(mix, np.clip(audio, -1, 1), sr)
    lufs, tp = au.master(mix, os.path.join(out_dir, "master.wav"))
    rep = {"version": "1.2.0", "qc": qc(cues), "master": {"lufs": lufs, "true_peak_dbtp": tp},
           "cues": [asdict(c) | {"dur": round(c.dur, 3)} for c in cues]}
    with open(os.path.join(out_dir, "sfx_cues.json"), "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    return rep
