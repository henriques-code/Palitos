"""Widgets de curiosidade: contadores e temporizadores (v1.1).

Porque aumenta a retenção: no WINNERS REPORT, os dois episódios mais fortes têm um
"dispositivo de progresso" visível (contador de views no S06, temporizador no S05) e o mais
fraco não tem (hipótese H8). Um número a mudar no ecrã cria a pergunta "como é que isto acaba?".

Os widgets vivem no mundo (mexem-se com a câmara), têm uma caixa e são PROTEGIDOS pelo
Framing Guard (diretriz 17).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional

K = "#1E1A18"


@dataclass(frozen=True)
class Widget:
    id: str
    type: str                                  # "counter" | "timer"
    box: tuple[float, float, float, float]     # x, y, largura, altura (mundo)
    keys: tuple[tuple[float, float], ...]      # (t_s, valor)
    label: str = ""
    curve: str = "linear"                      # counter: "linear" | "exp" (crescimento explosivo, tipo views)
    panel: bool = True                         # False = desenha só o conteúdo (ex.: dentro do monitor do cenário)

    def value(self, t: float) -> float:
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1]
        for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
            if t0 <= t < t1:
                p = (t - t0) / max(1e-6, t1 - t0)
                if self.curve == "exp" and v0 > 0 and v1 > 0:
                    return v0 * (v1 / v0) ** (p ** 1.35)
                return v0 + (v1 - v0) * p
        return ks[-1][1]

    def active(self, t: float) -> bool:
        """Está a mudar neste instante (para métricas de curiosidade)."""
        return any(t0 <= t < t1 and v0 != v1 for (t0, v0), (t1, v1) in zip(self.keys, self.keys[1:]))

    def svg(self, t: float) -> str:
        x, y, w, h = self.box
        v = self.value(t)
        cx = x + w / 2
        o = []
        if self.panel:
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w, h) * 0.12:.0f}" fill="#14202E" stroke="{K}" stroke-width="8"/>')
        if self.type == "timer":
            secs = max(0, int(math.ceil(v - 1e-9)))
            txt = f"{secs // 60}:{secs % 60:02d}"
            col = "#FF4F5E" if secs <= 5 else "#4CD964"
            pulse = 1 + (0.06 * math.sin(t * 12) if self.active(t) and secs <= 5 else 0.0)
            fs = h * 0.62
            o.append(f'<g transform="translate({cx:.1f},{y + h * 0.5:.1f}) scale({pulse:.3f})"><text x="0" y="{fs * 0.35:.1f}" text-anchor="middle" '
                     f'font-family="DejaVu Sans Mono" font-weight="bold" font-size="{fs:.0f}" fill="{col}">{txt}</text></g>')
        else:
            n = int(round(v))
            txt = f"{n:,}"
            col = "#FF4F5E" if n < 1000 else ("#FFE04A" if n < 1_000_000 else "#4CD964")
            fs = min(h * 0.42, w * 1.6 / max(4, len(txt)))
            pulse = 1 + (0.05 * math.sin(t * 14) if self.active(t) else 0.0)
            ty = y + h * (0.5 if not self.label else 0.45)
            o.append(f'<g transform="translate({cx:.1f},{ty:.1f}) scale({pulse:.3f})"><text x="0" y="{fs * 0.35:.1f}" text-anchor="middle" '
                     f'font-family="DejaVu Sans Mono" font-weight="bold" font-size="{fs:.0f}" fill="{col}">{txt}</text></g>')
            if self.label:
                o.append(f'<text x="{cx:.1f}" y="{y + h * 0.82:.1f}" text-anchor="middle" font-family="Archivo Black" '
                         f'font-size="{h * 0.14:.0f}" fill="#FFFFFF">{self.label}</text>')
        return "".join(o)


def parse(items: list[dict], resolve_time) -> list[Widget]:
    """`resolve_time` converte "b3", "b3+0.5" ou números em segundos (depois de haver timeline)."""
    out = []
    for d in items or []:
        if d["type"] not in ("counter", "timer"):
            raise ValueError(f"widget {d.get('id')}: tipo {d['type']!r} (permitidos: counter, timer)")
        box = tuple(float(v) for v in d["box"])
        if d["type"] == "timer" and "keys" not in d:
            keys = ((resolve_time(d["start"]), float(d["from"])), (resolve_time(d["end"]), float(d["to"])))
        else:
            keys = tuple((resolve_time(t), float(v)) for t, v in d["keys"])
        out.append(Widget(str(d["id"]), d["type"], box, tuple(sorted(keys)), str(d.get("label", "")),
                          str(d.get("curve", "linear")), bool(d.get("panel", True))))
    return out
