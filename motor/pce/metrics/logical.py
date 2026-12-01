"""Métricas lógicas (arq. 22): medidas a partir do guião/linha temporal, antes do render.

Para episódios antigos, lê o timeline.json do script (segmentos com t0/t1, talk0/talk1,
falas EN) e, quando existe, a agenda de expressões do script.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, asdict
from typing import Any, Callable, Optional

_WORD = re.compile(r"[A-Za-z0-9']+")


def words(text: Optional[str]) -> int:
    return len(_WORD.findall(text or ""))


@dataclass
class LogicalReport:
    duration_s: float
    segments: int
    lines: int
    speech_s: float
    speech_coverage: float          # % do tempo com fala
    words: int
    wps: float                      # palavras por segundo de fala
    first_speech_s: float
    longest_no_speech_s: float
    hook_words: int                 # palavras da 1.ª fala
    hook_text: str
    punchline_text: str             # última fala antes da reação/CTA
    punchline_words: int
    punchline_at_s: float
    time_after_punchline_s: float   # quanto dura o vídeo depois da punchline (reação + CTA)
    mean_segment_s: float
    expression_changes: int
    expression_changes_per_s: float
    expressions_used: int

    def to_json(self) -> dict:
        return {k: (round(v, 3) if isinstance(v, float) else v) for k, v in asdict(self).items()}


def analyze_segments(segments: list[dict], duration_s: float,
                     agenda: Optional[dict[str, list]] = None) -> LogicalReport:
    talk = [(s["talk0"], s["talk1"], s.get("en") or "") for s in segments if "talk0" in s]
    speech = sum(b - a for a, b, _ in talk)
    nwords = sum(words(t) for *_, t in talk)
    # maior intervalo sem fala (inclui início e fim)
    marks = [0.0] + [x for a, b, _ in talk for x in (a, b)] + [duration_s]
    gaps = [marks[i + 1] - marks[i] for i in range(0, len(marks) - 1, 2)]
    first = talk[0][0] if talk else float("nan")
    last = talk[-1] if talk else (float("nan"), float("nan"), "")
    exch, used = 0, set()
    if agenda:
        for _c, items in agenda.items():
            prev = None
            for it in items:
                if it[0] < 0:          # entrada sintética -99 dos scripts
                    continue
                used.add(it[1])
                if prev is not None and it[1] != prev:
                    exch += 1
                prev = it[1]
    return LogicalReport(
        duration_s=duration_s, segments=len(segments), lines=len(talk), speech_s=speech,
        speech_coverage=speech / duration_s if duration_s else 0.0, words=nwords,
        wps=nwords / speech if speech else 0.0, first_speech_s=first,
        longest_no_speech_s=max(gaps) if gaps else duration_s,
        hook_words=words(talk[0][2]) if talk else 0, hook_text=talk[0][2] if talk else "",
        punchline_text=last[2], punchline_words=words(last[2]), punchline_at_s=last[0],
        time_after_punchline_s=duration_s - last[1] if talk else float("nan"),
        mean_segment_s=duration_s / max(1, len(segments)),
        expression_changes=exch, expression_changes_per_s=exch / duration_s if duration_s else 0.0,
        expressions_used=len(used),
    )


def agenda_from_namespace(getter: Callable[[str, Any], Any]) -> Optional[dict]:
    """Os scripts S05–S07 constroem AG = agenda() no fim da secção de definições."""
    ag = getter("AG", None)
    return ag if isinstance(ag, dict) else None
