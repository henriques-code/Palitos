"""Episódios em YAML (frente Produção, v1.0).

Um episódio deixa de ser um script de ~530 linhas: passa a ser um ficheiro YAML com
cenário, elenco, beats (falas, pausas, expressões, braços, câmara, SFX) e CTA. O builder:

  1. valida contra as regras (elenco aprovado, expressões existentes, duração);
  2. gera as vozes (Kokoro, vozes fixas) e o lip sync (Rhubarb);
  3. monta a linha do tempo de segmentos (mesmo formato do timeline.json dos scripts,
     para as métricas e a aprendizagem funcionarem igual) e a mistura de som (1 SFX por ação);
  4. masteriza a −12 LUFS.

Formato: ver `episodes/T0001_teste_motor.yaml`.
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from typing import Any, Optional

import numpy as np
import soundfile as sf
import yaml

from .. import rules
from ..adapters import audio_adapter as au

GAP = 0.10            # pausa entre falas (igual ao S06)
LEAD = 0.06           # a voz começa 60 ms depois do início do segmento
# Correção das vozes (Episódio 8, 07/12/2026): o Kokoro entrega falas com volumes muito diferentes
# (até 16 dB de diferença) e com silêncio no fim. Iguala-se o volume ativo de cada fala (o timbre não
# muda) e corta-se o silêncio do fim, deixando TAIL_KEEP_S. Todas as falas ficam com o mesmo RMS ativo.
VOICE_TARGET_RMS_DB = -21.0   # RMS dos trechos com fala, em dBFS (o loudnorm por fala do Kokoro falha em frases curtas)
VOICE_MAX_PEAK = 0.85         # o ganho nunca faz o pico passar disto
TAIL_KEEP_S = 0.12            # silêncio mantido depois da última sílaba
CAMERAS = ("full", "push", "snap")


@dataclass
class Beat:
    id: str
    who: Optional[str] = None
    text: Optional[str] = None
    pause: Optional[float] = None
    expr: dict = field(default_factory=dict)
    arms: dict = field(default_factory=dict)
    legs: dict = field(default_factory=dict)
    camera: str = "full"
    focus: Optional[str] = None
    sfx: Optional[str] = None
    sfx_gain: float = 0.6
    caption: Optional[str] = None      # por omissão = texto da fala
    hop: list = field(default_factory=list)   # personagens que dão um salto neste beat
    look: dict = field(default_factory=dict)  # olhar: {"gus": "olive"} ou {"gus": "camera"}
    comic_burst: bool = False                  # permite SFX a menos de 2 s neste beat (doc 06 §8)
    scene: Optional[str] = None                # v2.0-R: cenário do beat (episódios com vários cenários)
    cam: Optional[str] = None                  # v2.0-R: câmara da biblioteca (CAM_HERO, CAM_TOP, …)
    cam_from: Optional[str] = None             # over-the-shoulder: de quem é o ombro
    emotion: Optional[str] = None              # emoção dominante da cena (Viral Director Mode)
    fx: list = field(default_factory=list)     # v2.0-R: efeitos visuais do Remotion (shockwave, confetti, …)
    pose: dict = field(default_factory=dict)   # v2.0-R: biblioteca universal de poses {char: pose_id}


@dataclass
class EpisodeSpec:
    id: str
    title: str
    seed: int
    environment: str
    night: float
    scale: float
    cast: dict                       # char -> {"x": float}
    beats: list[Beat]
    cta_text: Optional[str]
    cta_seconds: float
    fps: int = rules.FPS
    story: Optional[dict] = None     # cartão de história (mesmo esquema de knowledge/), opcional
    path: str = ""
    widgets: list = field(default_factory=list)    # contadores/temporizadores (production/widgets.py)
    protect: dict = field(default_factory=dict)    # objetos importantes: {"telemovel": [x, y, w, h]}
    scenes: dict = field(default_factory=dict)     # v2.0-R: {id: {light, cast: {char: {x}}}}
    meter: Optional[dict] = None                   # v2.0-R: medidor de volume (dispositivo de progresso)
    format: str = "pce"                            # "pce" (render Python) | "remotion"


def load_spec(path: str) -> EpisodeSpec:
    with open(path, encoding="utf-8") as f:
        d = yaml.safe_load(f)
    scenes = dict(d.get("scenes", {}))
    if scenes:                                   # v2.0-R: elenco = união dos elencos dos cenários
        cast = {}
        for sc in scenes.values():
            for c, cfg in sc["cast"].items():
                cast.setdefault(c, dict(cfg))
    else:
        cast = d["cast"]
    bad = rules.check_cast(cast)
    if bad:
        raise ValueError("; ".join(v.detail for v in bad))
    beats = []
    for i, b in enumerate(d["beats"]):
        line = b.get("line") or {}
        bt = Beat(id=str(b.get("id", f"b{i + 1}")), who=line.get("who"), text=line.get("text"), pause=b.get("pause"),
                  expr=dict(b.get("expr", {})), arms={k: tuple(v) for k, v in b.get("arms", {}).items()},
                  legs=dict(b.get("legs", {})), camera=b.get("camera", "full"), focus=b.get("focus"),
                  sfx=b.get("sfx"), sfx_gain=float(b.get("sfx_gain", 0.6)), caption=b.get("caption"),
                  hop=list(b.get("hop", [])), look=dict(b.get("look", {})), comic_burst=bool(b.get("comic_burst", False)),
                  scene=b.get("scene"), cam=b.get("cam"), cam_from=b.get("from"), emotion=b.get("emotion"),
                  fx=list(b.get("fx", [])), pose=dict(b.get("pose", {})))
        if scenes and bt.scene not in scenes:
            raise ValueError(f"beat {bt.id}: cenário {bt.scene!r} não está em scenes:")
        if (bt.text is None) == (bt.pause is None):
            raise ValueError(f"beat {bt.id}: tem de ter 'line' OU 'pause'")
        if bt.who and bt.who not in cast:
            raise ValueError(f"beat {bt.id}: {bt.who} não está no elenco do episódio")
        if bt.camera not in CAMERAS and not scenes:
            raise ValueError(f"beat {bt.id}: câmara {bt.camera!r} (permitidas: {', '.join(CAMERAS)})")
        for c in [*bt.expr, *bt.arms, *bt.legs, *bt.hop, *bt.pose]:
            if c not in cast:
                raise ValueError(f"beat {bt.id}: {c} não está no elenco")
        beats.append(bt)
    cta = d.get("cta") or {}
    sc = d.get("scene", {"environment": "escola"})
    return EpisodeSpec(id=str(d["id"]), title=str(d.get("title", "")), seed=int(d.get("seed", 1)),
                       environment=sc["environment"], night=float(sc.get("night", 0.0)),
                       scale=float(d.get("scale", 0.95)), cast=cast, beats=beats,
                       cta_text=cta.get("text"), cta_seconds=float(cta.get("seconds", 1.4)),
                       story=d.get("story"), path=os.path.abspath(path),
                       widgets=list(d.get("widgets", [])), protect=dict(d.get("protect", {})),
                       scenes=scenes, meter=d.get("meter"), format=str(d.get("format", "pce")))


def prep_voice(a: np.ndarray, sr: int) -> np.ndarray:
    """Iguala o volume da fala e corta o silêncio final (mesma voz, mesmo timbre; só ganho e fim)."""
    n = int(0.02 * sr)
    k = len(a) // n
    if k < 2 or not np.any(a):
        return a
    fr = np.sqrt((a[: k * n].reshape(k, n) ** 2).mean(1))
    peak = float(np.abs(a).max())
    act = fr > fr.max() * 10 ** (-25 / 20)
    arms = float(np.sqrt((a[: k * n].reshape(k, n)[act] ** 2).mean()))
    gain = 10 ** (VOICE_TARGET_RMS_DB / 20) / max(arms, 1e-9)
    gain = min(gain, VOICE_MAX_PEAK / max(peak, 1e-9))
    voiced = np.where(fr > peak * 10 ** (-45 / 20))[0]
    end = min(len(a), int(((voiced[-1] + 1) * n) + TAIL_KEEP_S * sr)) if len(voiced) else len(a)
    out = (a[:end] * gain).astype(np.float32)
    fade = min(len(out), int(0.04 * sr))
    if fade and end < len(a):
        out[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    return out


def build_audio(spec: EpisodeSpec, out_dir: str, voices: Optional[au.Voices] = None) -> dict:
    """Vozes + lip sync + mistura + master. Escreve timeline.json, mix.wav e master.wav em out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    voices = voices or au.Voices()
    sr = au.SR
    audio = np.zeros(int(sr * 40), np.float32)
    voice = np.zeros(int(sr * 40), np.float32)      # só vozes: o Sound Director (v1.2) põe os SFX por cima
    t, segs, last_sfx = 0.0, [], -99.0
    sfx_cues = []
    for b in spec.beats:
        if b.text is not None:
            mp3 = os.path.join(out_dir, f"{b.id}.mp3")
            voices.speak(b.who, b.text, mp3)
            a = prep_voice(au.load_audio(mp3, sr), sr)
            vis = au.lipsync(mp3, b.text, spec.fps)
            s = int((t + LEAD) * sr)
            audio[s:s + len(a)] += a * 0.9
            voice[s:s + len(a)] += a * 0.9
            d = len(a) / sr + LEAD
            seg = dict(id=b.id, scene=b.id, t0=t, t1=t + d + GAP, talk0=t + LEAD, talk1=t + d,
                       vis={b.who: vis}, en=b.caption or b.text, who=b.who)
        else:
            seg = dict(id=b.id, scene=b.id, t0=t, t1=t + b.pause, en=b.caption)
        if b.sfx and isinstance(b.sfx, str) and "@" not in b.sfx:
            at = seg["t0"] + 0.02
            if at - last_sfx < rules.SFX_MIN_GAP_S:
                sfx_cues.append({"beat": b.id, "sfx": b.sfx, "skipped": "≤ 1 SFX a cada 2 s (doc 06 §8)"})
            else:
                x = au.load_sfx(b.sfx, sr)
                s = int(at * sr)
                n = min(len(x), len(audio) - s)
                audio[s:s + n] += x[:n] * b.sfx_gain
                last_sfx = at
                sfx_cues.append({"beat": b.id, "sfx": b.sfx, "t": round(at, 3)})
        segs.append(seg)
        t = seg["t1"]
    if spec.cta_text:
        segs.append(dict(id="cta", scene="cta", t0=t, t1=t + spec.cta_seconds, en=None, cta=spec.cta_text))
        t += spec.cta_seconds
    dur = t
    audio = audio[: int(dur * sr) + 1]
    sf.write(os.path.join(out_dir, "voice.wav"), np.clip(voice[: int(dur * sr) + 1], -1, 1), sr)
    mix = os.path.join(out_dir, "mix.wav")
    sf.write(mix, np.clip(audio, -1, 1), sr)
    lufs, tp = au.master(mix, os.path.join(out_dir, "master.wav"))
    tl = dict(timeline=segs, DUR=dur, sfx=sfx_cues, master={"lufs": lufs, "true_peak_dbtp": tp})
    with open(os.path.join(out_dir, "timeline.json"), "w", encoding="utf-8") as f:
        json.dump(tl, f, ensure_ascii=False, indent=1)
    return tl
