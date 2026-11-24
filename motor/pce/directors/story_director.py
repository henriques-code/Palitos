"""Story Director (arq. 28 e 32): analisa a estrutura da história e tem direito de veto.

Corre antes de qualquer departamento visual. Entrada: cartão de história + segmentos
(falas com tempos). Saída: análise estrutural (loops, ritmo de informação, punchline,
payoff) + portões de história. Se um portão falhar, o builder para antes do render.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Optional

from .. import rules
from ..contracts.director import DirectorSpec, EpisodeContext
from ..core.timeline import Key, Timeline, TimelinePatch, Track
from ..core import events as ev
from ..story.card import StoryCard

MAX_INFO_GAP_S = 3.5
MAX_SECONDARY_LOOP_S = 8.0
LOOP_COVERAGE_TARGET = 0.80
PUNCH_PAUSE_BAND = (0.3, 0.6)


@dataclass
class StoryAnalysis:
    duration_s: float
    loop_coverage: float               # % do tempo até à punchline com ≥ 1 pergunta em aberto (ou dispositivo)
    uncovered_spans: list[tuple[float, float]]
    max_info_gap_s: float
    max_info_gap_at_s: float
    info_events: list[float]
    first_loop_open_s: float
    main_loop_closes_at_punch: bool
    long_secondary_loops: list[str]
    unclosed_loops: list[str]
    escalation_steps: int
    punch_words: int
    punch_pause_s: Optional[float]
    punch_to_cta_s: float
    tail_after_punch_s: float
    gates: list[dict] = field(default_factory=list)   # {"gate":…, "ok":bool, "detail":…}

    @property
    def veto(self) -> bool:
        return any(not g["ok"] for g in self.gates)

    def to_json(self) -> dict:
        d = asdict(self)
        d["veto"] = self.veto
        return d


def _words(t: str) -> int:
    import re
    return len(re.findall(r"[A-Za-z0-9']+", t))


def _union(spans: list[tuple[float, float]]) -> list[tuple[float, float]]:
    out: list[list[float]] = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


def analyze(card: StoryCard, segments: list[dict], duration_s: float) -> StoryAnalysis:
    end = card.punchline_at
    spans = [(l.open, min(l.close if l.close is not None else duration_s, end)) for l in card.loops if l.open < end]
    if card.device_span:
        spans.append((card.device_span[0], min(card.device_span[1], end)))
    cov = _union([s for s in spans if s[1] > s[0]])
    covered = sum(b - a for a, b in cov)
    uncovered, t = [], 0.0
    for a, b in cov:
        if a - t > 0.05:
            uncovered.append((round(t, 2), round(a, 2)))
        t = max(t, b)
    if end - t > 0.05:
        uncovered.append((round(t, 2), round(end, 2)))

    # informação nova: início de cada segmento + twist + punchline + abertura/fecho de loops
    info = {round(s["t0"], 2) for s in segments}
    info |= {round(l.open, 2) for l in card.loops} | {round(l.close, 2) for l in card.loops if l.close is not None}
    if card.twist_at is not None:
        info.add(round(card.twist_at, 2))
    info.add(round(card.punchline_at, 2))
    info_s = sorted(x for x in info if x <= card.cta_start)
    gaps = [(info_s[i + 1] - info_s[i], info_s[i]) for i in range(len(info_s) - 1)]
    gaps.append((card.cta_start - info_s[-1], info_s[-1]))
    max_gap, max_gap_at = max(gaps) if gaps else (0.0, 0.0)

    main = card.main_loop
    main_ok = bool(main and main.close is not None and abs(main.close - card.punchline_at) <= 1.5)
    long_sec = [l.question for l in card.loops if not l.main and l.close is not None and l.close - l.open > MAX_SECONDARY_LOOP_S]
    unclosed = [l.question for l in card.loops if l.close is None]

    # pausa antes da punchline = fim da fala anterior → início da punchline
    talks = sorted((s["talk0"], s["talk1"]) for s in segments if "talk0" in s)
    prev_end = max((b for a, b in talks if a < card.punchline_at - 0.05), default=None)
    pause = None if prev_end is None else round(card.punchline_at - prev_end, 3)
    punch_end = next((b for a, b in talks if abs(a - card.punchline_at) < 0.1), card.punchline_at)

    an = StoryAnalysis(
        duration_s=duration_s, loop_coverage=covered / end if end > 0 else 0.0, uncovered_spans=uncovered,
        max_info_gap_s=round(max_gap, 3), max_info_gap_at_s=max_gap_at, info_events=info_s,
        first_loop_open_s=min(l.open for l in card.loops), main_loop_closes_at_punch=main_ok,
        long_secondary_loops=long_sec, unclosed_loops=unclosed, escalation_steps=len(card.escalation),
        punch_words=_words(card.punchline_text), punch_pause_s=pause,
        punch_to_cta_s=round(card.cta_start - card.punchline_at, 3),
        tail_after_punch_s=round(duration_s - punch_end, 3),
    )
    g = an.gates
    # Diretriz 18: veto se falhar Hook, Conflito, Curiosidade, Twist ou Final (+ duração, regra 4)
    def gate(cat: str, name: str, ok: bool, detail: str = "") -> None:
        g.append({"category": cat, "gate": name, "ok": bool(ok), "detail": detail})
    gate("Hook", "rosto no fotograma 0", card.face_frame0, "" if card.face_frame0 else "fotograma 0 sem personagem")
    gate("Hook", "legenda no fotograma 0", card.caption_frame0, "" if card.caption_frame0 else "sem som, o gancho não se percebe")
    gate("Conflito", "conflito até 1 s", an.first_loop_open_s <= 1.0 and bool(card.conflict.strip()),
         f"1.º loop aos {an.first_loop_open_s:.2f} s")
    gate("Curiosidade", "pergunta em aberto ≥ 60% do tempo", an.loop_coverage >= 0.60, f"{an.loop_coverage:.0%}")
    gate("Curiosidade", "payoff fecha o loop principal", main_ok, main.question if main else "sem loop principal")
    gate("Curiosidade", "nenhum loop por fechar", not unclosed, ", ".join(unclosed))
    gate("Twist", "existe twist", card.twist_type != "none", "" if card.twist_type != "none" else "história sem viragem")
    gate("Final", "payoff perto do fim", an.punch_to_cta_s <= 5.0, f"punchline {an.punch_to_cta_s:.1f} s antes da CTA")
    gate("Final", "sem cartão final parado", card.final_type != "static_end_card", card.final_type)
    gate("Duração", "duração 15–22 s", not rules.check_duration(duration_s), f"{duration_s:.2f} s")
    return an


class StoryDirector:
    """Director com contrato: escreve a pista `story` (papéis dos beats) e eventos de história."""
    spec = DirectorSpec("story", "1.0.0", reads=("dialogue",), writes=("story",),
                        emits=("beat_start", "loop_open", "loop_close", "punchline", "reveal"))

    def __init__(self, card: StoryCard, segments: list[dict], duration_s: float) -> None:
        self.card, self.segments, self.duration_s = card, segments, duration_s

    def run(self, ctx: EpisodeContext, tl: Timeline) -> TimelinePatch:
        tb = ctx.timebase
        an = analyze(self.card, self.segments, self.duration_s)
        last = tl.n_frames - 1
        fr = lambda s: min(last, max(0, tb.to_frame(s)))
        keys, evs = [], []
        for s in self.segments:
            role = self.card.beats.get(s["id"], "turn")
            f = fr(s["t0"])
            if not keys or keys[-1].frame != f:
                keys.append(Key(f, role))
            evs.append(ev.make(f, "beat_start", "story", role=role, segment=s["id"]))
        for l in self.card.loops:
            evs.append(ev.make(fr(l.open), "loop_open", "story", q=l.question, main=l.main))
            if l.close is not None:
                evs.append(ev.make(fr(l.close), "loop_close", "story", q=l.question, main=l.main))
        if self.card.twist_at is not None:
            evs.append(ev.make(fr(self.card.twist_at), "reveal", "story", type=self.card.twist_type))
        evs.append(ev.make(fr(self.card.punchline_at), "punchline", "story", text=self.card.punchline_text))
        for gate in an.gates:
            ctx.decide(self.spec.tag, None, ("OK " if gate["ok"] else "VETO ") + gate["gate"], gate["detail"])
        return TimelinePatch(self.spec.tag, {"story": Track("story", keys)}, tuple(evs),
                             {"story_analysis": an.to_json()})
