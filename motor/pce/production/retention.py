"""Retention Director (v1.2, arq. 33 · diretrizes 1, 13, 16): nenhum momento parado chega ao render.

Problema que resolve: quando uma personagem fala, as outras só respiram e pestanejam. É vida,
mas o olho não a sente como mudança (métrica de píxeis < SIGNIFICANT), e o Early Exit Detector
marca "imagem parada" sempre que isso dura mais de 1,5 s (T0002: 2,8 s e 12,4 s).

Como funciona (antes do render, sem tocar no guião):
  1. passagem rápida a baixa resolução (270×480, a mesma escala das métricas de píxeis) para
     prever a curva de movimento do episódio;
  2. procura intervalos > TARGET_STATIC_S sem mudança significativa (fora da CTA);
  3. corrige cada um com a 1.ª opção da escada que funcione, por esta ordem:
        reaction → push → pose → fx → cut
     (reação de quem ouve · micro push de 2% · mudança de pose · acento visual · corte);
  4. volta a medir: uma correção só fica se partir mesmo o intervalo; senão sobe um degrau.

Regras que respeita:
  - não muda a expressão que o guião definiu para esse beat (só acrescenta o "take" físico);
  - quem fala não reage a si próprio; prefere quem não reagiu há mais tempo;
  - zoom ≤ 1,05 e Framing Guard por cima de tudo (o push pode ser anulado; então sobe um degrau);
  - tudo determinístico (mesmo YAML → mesmas correções) e registado em retention.json.
"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, field, asdict

import numpy as np

from .. import rules
from ..metrics import pixel as px

LADDER = ("reaction", "push", "pose", "fx", "cut")

# Reação de quem ouve, pela função do beat no cartão de história (story.beats)
REACTION_BY_ROLE = {
    "hook": "surprised", "setup": "suspicious", "escalation": "surprised", "turn": "suspicious",
    "twist": "shocked", "payoff": "laugh", "reaction": "sad",
}
# Braços que combinam com a expressão (pose do degrau "pose" e da reação)
ARMS_FOR_EXPR = {
    "shocked": ("both_up", "both_up"), "surprised": ("both_up", "both_up"), "scared": ("both_up", "both_up"),
    "suspicious": ("cross", "cross"), "deadpan": ("cross", "cross"), "smug": ("hips", "hips"),
    "laugh": ("belly", "belly"), "happy": ("belly", "belly"), "angry": ("fist_up", "hips"),
    "sad": ("facepalm", "down"), "crying": ("facepalm", "down"), "love": ("front", "front"),
    "embarrassed": ("facepalm", "down"), "pout": ("cross", "cross"), "neutral": ("shrug", "shrug"),
}
FX_FOR_EXPR = {"shocked": "!", "surprised": "!", "scared": "sweat", "suspicious": "?", "deadpan": "?",
               "smug": "?", "laugh": "!", "sad": "sweat", "crying": "sweat", "embarrassed": "sweat"}

TAKE_S = 0.35          # duração do "take" (salto de reação)
TAKE_PX = 34           # altura do take (px no mundo)
PUSH = 0.02            # micro push
# A passagem rápida (rasterizar já a 270×480) mede ~5% mais movimento do que o vídeo final
# (que é reduzido a partir de 1080×1920). Para nunca deixar passar um caso no limiar
# (T0001: 0,0064 na passagem rápida = 0,0060 no vídeo), o Retention Director exige 12% de folga.
PROXY_MARGIN = 1.12
THRESHOLD = px.SIGNIFICANT * PROXY_MARGIN


@dataclass
class Fix:
    id: str
    kind: str                     # reaction | push | pose | fx | cut
    t0: float
    t1: float                     # até ao fim do segmento (depois o guião volta a mandar)
    char: str | None = None
    expr: str | None = None
    arms: tuple | None = None
    take_px: float = 0.0
    fx: str | None = None
    zoom: float = 0.0
    reason: str = ""
    gap_s: float = 0.0            # intervalo parado que corrigiu

    def to_json(self) -> dict:
        d = asdict(self)
        d["arms"] = list(self.arms) if self.arms else None
        return d

    @staticmethod
    def from_json(d: dict) -> "Fix":
        d = dict(d)
        d["arms"] = tuple(d["arms"]) if d.get("arms") else None
        return Fix(**d)


def load(out_dir: str) -> list[Fix]:
    p = os.path.join(out_dir, "retention.json")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return [Fix.from_json(x) for x in json.load(f)["fixes"]]


def static_runs(motion: np.ndarray, fps: int, until_s: float, target_s: float = rules.TARGET_STATIC_S,
                threshold: float = px.SIGNIFICANT):
    """Intervalos (início_f, fim_f) sem mudança significativa, mais longos que target_s, antes de until_s.
    Igual ao Early Exit Detector (o 1.º fotograma não conta: não tem anterior)."""
    out, run, start = [], 0, 0
    m = np.asarray(motion, dtype=float)
    for i in range(1, len(m) + 1):
        if i < len(m) and m[i] < threshold:
            if run == 0:
                start = i
            run += 1
            continue
        if run / fps > target_s and start / fps < until_s:
            out.append((start, start + run))
        run = 0
    return out


@dataclass
class RetentionReport:
    version: str
    fixes: list = field(default_factory=list)
    tried: list = field(default_factory=list)          # tentativas que não partiram o intervalo
    before_runs: list = field(default_factory=list)
    after_runs: list = field(default_factory=list)
    proxy_frames: int = 0
    seconds: float = 0.0

    def to_json(self) -> dict:
        return {"version": self.version, "fixes": [f.to_json() for f in self.fixes], "tried": self.tried,
                "before_runs_s": self.before_runs, "after_runs_s": self.after_runs,
                "proxy_frames": self.proxy_frames, "seconds": round(self.seconds, 1)}


class RetentionDirector:
    version = "1.2.0"
    MAX_FIXES = 12

    def __init__(self, src) -> None:
        self.src = src                         # YamlFrameSource (sem correções aplicadas)
        self.fps = src.fps
        self._gray: dict[int, np.ndarray] = {}
        self._renders = 0
        story = src.spec.story or {}
        self.roles = dict(story.get("beats", {}))
        self.cta_start = next((s["t0"] for s in src.segments if s.get("cta")), src.duration_s)

    # ------------------------------------------------------------------ medição (proxy)
    def _motion(self) -> np.ndarray:
        n = self.src.n_frames
        for f in range(n):
            if f not in self._gray:
                self._gray[f] = self.src.frame_gray_proxy(f)
                self._renders += 1
        g = np.stack([self._gray[f] for f in range(n)])
        return px.motion_series(g)

    def _invalidate(self, t0: float, t1: float) -> None:
        for f in range(max(0, int(t0 * self.fps) - 1), min(self.src.n_frames, int(t1 * self.fps) + 2)):
            self._gray.pop(f, None)

    # ------------------------------------------------------------------ candidatos
    def _listeners(self, seg: dict, t: float, used: dict[str, float]) -> list[str]:
        beat = self.src._beat(seg)
        speaker = seg.get("who")
        focus = beat.focus if beat else None
        cands = [c for c in self.src.spec.cast if c != speaker]
        # quem não reagiu há mais tempo primeiro; depois quem está em foco (é para onde o olho vai)
        return sorted(cands, key=lambda c: (used.get(c, -99.0) > t - 3.0, c != focus, used.get(c, -99.0), c))

    def _candidate(self, kind: str, seg: dict, t: float, used: dict[str, float], n: int) -> Fix | None:
        beat = self.src._beat(seg)
        role = self.roles.get(seg["id"], "setup")
        t1 = seg["t1"]
        fid = f"r{n + 1}"
        if kind == "push":
            return Fix(fid, "push", t, t1, zoom=PUSH, reason=f"micro push de {PUSH:.0%}")
        if kind == "cut":
            others = [c for c in self.src.spec.cast if c != (beat.focus if beat else None)]
            lis = [c for c in self._listeners(seg, t, used) if c in others]
            if not lis:
                return None
            return Fix(fid, "cut", t, t1, char=lis[0], reason=f"corte para a reação de {lis[0]}")
        for c in self._listeners(seg, t, used):
            cur_e, cur_a, _ = self.src._state(c, t)
            fixed = beat is not None and c in beat.expr          # o guião escolheu esta expressão: não mexer
            want = cur_e if fixed else REACTION_BY_ROLE.get(role, "surprised")
            if kind == "reaction":
                if not fixed and want == cur_e:
                    want = "surprised" if cur_e != "surprised" else "suspicious"
                return Fix(fid, "reaction", t, t1, char=c, expr=None if fixed else want, take_px=TAKE_PX,
                           reason=f"reação de {c} ({'take' if fixed else want}) ao beat '{role}'")
            if kind == "pose":
                arms = ARMS_FOR_EXPR.get(want, ("shrug", "shrug"))
                if tuple(cur_a) == arms:
                    arms = ("think", "down") if arms != ("think", "down") else ("hips", "hips")
                return Fix(fid, "pose", t, t1, char=c, arms=arms, reason=f"{c} muda de pose ({arms[0]})")
            if kind == "fx":
                sym = FX_FOR_EXPR.get(want, "!")
                return Fix(fid, "fx", t, min(t1, t + 1.2), char=c, fx=sym, reason=f"acento visual '{sym}' em {c}")
        return None

    # ------------------------------------------------------------------ ciclo principal
    def run(self) -> RetentionReport:
        import time
        t_start = time.perf_counter()
        rep = RetentionReport(self.version)
        fixes: list[Fix] = []
        used: dict[str, float] = {}
        self.src.retention = fixes
        motion = self._motion()
        runs = static_runs(motion, self.fps, self.cta_start, threshold=THRESHOLD)
        rep.before_runs = [[round(a / self.fps, 2), round(b / self.fps, 2)] for a, b in runs]
        guard = 0
        while runs and len(fixes) < self.MAX_FIXES and guard < 60:
            guard += 1
            a, b = runs[0]
            length = (b - a) / self.fps
            # parte o intervalo: a meio se cabe, senão a 1,2 s do início e volta a medir o resto
            off = length / 2 if length <= 2 * rules.TARGET_STATIC_S - 0.1 else 1.2
            t = round((a / self.fps) + off, 3)
            seg = self.src._seg(t)
            if seg.get("cta"):
                break
            placed = False
            for kind in LADDER:
                fx = self._candidate(kind, seg, t, used, len(fixes))
                if fx is None:
                    continue
                fx.gap_s = round(length, 2)
                fixes.append(fx)
                self._invalidate(fx.t0, fx.t1)
                m2 = self._motion()
                # funcionou se houver mudança significativa nos 0,4 s depois de t
                f0 = int(t * self.fps)
                if (m2[f0: f0 + int(0.4 * self.fps)] >= THRESHOLD).any():
                    motion, placed = m2, True
                    if fx.char:
                        used[fx.char] = t
                    break
                fixes.pop()
                self._invalidate(fx.t0, fx.t1)
                rep.tried.append({"t_s": t, "kind": kind, "char": fx.char, "why": "não chegou a mudança significativa"})
            if not placed:
                rep.tried.append({"t_s": t, "kind": "todas", "why": "nenhum degrau partiu o intervalo"})
                break
            runs = static_runs(motion, self.fps, self.cta_start, threshold=THRESHOLD)
        rep.fixes = fixes
        rep.after_runs = [[round(a / self.fps, 2), round(b / self.fps, 2)] for a, b in runs]
        rep.proxy_frames = self._renders
        rep.seconds = time.perf_counter() - t_start
        return rep


def direct(src, out_dir: str) -> RetentionReport:
    """Corre o Retention Director e grava retention.json (lido pela fonte de fotogramas no render)."""
    rep = RetentionDirector(src).run()
    with open(os.path.join(out_dir, "retention.json"), "w", encoding="utf-8") as f:
        json.dump(rep.to_json(), f, ensure_ascii=False, indent=1)
    return rep
