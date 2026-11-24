"""Early Exit Detector (arq. 33.2; diretriz 13): momentos onde o espetador pode abandonar.

Cada risco traz tempo, gravidade, razão e correção sugerida, para o Retention Director
(e o João) saberem exatamente o que mudar.
"""
from __future__ import annotations

import numpy as np

from .. import rules
from ..metrics import pixel as px
from ..story.card import StoryCard


def _risk(t: float, sev: str, kind: str, why: str, fix: str) -> dict:
    return {"t_s": round(t, 2), "severity": sev, "kind": kind, "why": why, "fix": fix}


def detect(card: StoryCard, story: dict, segments: list[dict], motion: np.ndarray, fps: int,
           duration: float, logical: dict, pixel: dict) -> list[dict]:
    r: list[dict] = []
    if not card.face_frame0:
        r.append(_risk(0, "alta", "sem rosto no fotograma 0",
                       "O espetador não vê quem está em conflito; sem som, a piada não existe",
                       "Abrir com a personagem principal e a expressão do conflito no fotograma 0"))
    if story["first_loop_open_s"] > 1.0:
        r.append(_risk(story["first_loop_open_s"], "alta", "conflito tardio",
                       f"A primeira pergunta só abre aos {story['first_loop_open_s']:.1f} s",
                       "Pôr a pergunta/ameaça na 1.ª fala ou num texto no 1.º segundo"))
    if pixel["motion_first_1s"] < 0.01:
        r.append(_risk(0, "média", "1.º segundo parado",
                       f"Movimento médio no 1.º s = {pixel['motion_first_1s']:.4f} (o gancho depende só de texto e voz)",
                       "Push-in rápido, tremor de impacto ou gesto exagerado nos primeiros 15 fotogramas"))
    # imagem parada > 1,5 s (fora da CTA)
    m = np.asarray(motion, dtype=float)
    run, start = 0, 0
    for i in range(1, len(m) + 1):
        if i < len(m) and m[i] < px.SIGNIFICANT:
            if run == 0:
                start = i
            run += 1
            continue
        if run / fps > rules.TARGET_STATIC_S and start / fps < card.cta_start:
            sev = "alta" if run / fps >= rules.MAX_STATIC_S else "média"
            r.append(_risk(start / fps, sev, "imagem parada",
                           f"{run / fps:.1f} s sem mudança significativa",
                           "Reação de quem ouve, micro push de câmara ou mudança de pose (Life/Retention Director)"))
        run = 0
    for a, b in story["uncovered_spans"]:
        if b - a > 2.0:
            r.append(_risk(a, "média", "sem pergunta em aberto",
                           f"{b - a:.1f} s ({a:.1f}–{b:.1f} s) sem nenhum loop aberto nem dispositivo de progresso",
                           "Abrir a pergunta seguinte antes de fechar a anterior (ex.: a porta abre enquanto ela festeja)"))
    # silêncio sem ação
    talks = sorted((s["talk0"], s["talk1"]) for s in segments if "talk0" in s)
    marks = [0.0] + [x for p in talks for x in p] + [card.cta_start]
    for i in range(0, len(marks) - 1, 2):
        a, b = marks[i], marks[i + 1]
        if b - a > 2.5:
            seg = m[int(a * fps): int(b * fps)]
            if len(seg) and float((seg >= px.SIGNIFICANT).mean()) < 0.5:
                r.append(_risk(a, "média", "silêncio sem ação",
                               f"{b - a:.1f} s sem fala e com pouca ação visível",
                               "Encurtar, ou meter um som + reação a meio"))
    if story["max_info_gap_s"] > 3.5:
        r.append(_risk(story["max_info_gap_at_s"], "média", "informação parada",
                       f"{story['max_info_gap_s']:.1f} s sem informação nova",
                       "Acrescentar um degrau de escalada ou uma revelação no meio"))
    if story["punch_to_cta_s"] > rules.PAYOFF_WINDOW_S:
        r.append(_risk(card.punchline_at, "baixa", "payoff cedo",
                       f"Punchline {story['punch_to_cta_s']:.1f} s antes da CTA (alvo ≤ {rules.PAYOFF_WINDOW_S:.0f} s)",
                       "Encurtar a reação depois da punchline"))
    if story["tail_after_punch_s"] > 3.0:
        r.append(_risk(duration - story["tail_after_punch_s"], "média", "cauda longa",
                       f"{story['tail_after_punch_s']:.1f} s depois da punchline",
                       "Reação ≤ 1,5 s + CTA ≤ 2 s por cima da ação"))
    if card.final_type == "static_end_card":
        r.append(_risk(card.cta_start, "alta", "cartão final parado",
                       "Ecrã inteiro parado no fim: quebra o loop e convida ao swipe",
                       "CTA dentro da cena (monitor, cartaz) ou final em loop"))
    for v in rules.check_duration(duration):
        r.append(_risk(rules.MAX_DURATION_S if duration > rules.MAX_DURATION_S else 0, "alta", "duração", v.detail,
                       "Cortar escalada repetida; alvo 15–19 s"))
    order = {"alta": 0, "média": 1, "baixa": 2}
    return sorted(r, key=lambda x: (order[x["severity"]], x["t_s"]))
