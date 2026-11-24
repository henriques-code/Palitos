"""Framing Guard (arq. 6, 37.2; diretriz 17): nada protegido fica cortado, em nenhum fotograma.

Protege: personagens (caixa real), contadores e temporizadores (widgets), objetos marcados no
YAML (`protect:`) e adereços-chave do cenário (biblioteca de cenários).

Porque aumenta a retenção: um boneco ou um contador cortado obriga o olho a "procurar" e
parece erro, e é exatamente o que as regras 25/30 do João proíbem. Aqui a câmara é corrigida
ANTES de desenhar (recentrar primeiro, reduzir o zoom depois), por isso o problema não chega
a existir.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .. import rules

Box = tuple[float, float, float, float]        # x0, y0, x1, y1 (mundo)


@dataclass
class GuardStats:
    frames: int = 0
    recentred: int = 0
    zoom_reduced: int = 0
    violations: list[dict] = field(default_factory=list)
    unregistered_scene_props: bool = False

    def to_json(self) -> dict:
        return {"frames": self.frames, "recentred": self.recentred, "zoom_reduced": self.zoom_reduced,
                "violations": self.violations[:50], "violation_frames": len(self.violations),
                "scene_props_registered": not self.unregistered_scene_props}


def union(boxes: list[Box]) -> Box:
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


def _axis(lo: float, hi: float, size: float, world: float, want: float, m: float):
    """Intervalo válido para o início da janela num eixo, e o valor escolhido (o mais perto do pedido)."""
    lo_m, hi_m = max(0.0, lo - m), min(world, hi + m)      # a margem nunca exige sair do mundo
    a = max(0.0, hi_m - size)
    b = min(world - size, lo_m)
    if a > b + 1e-6:
        return None
    return min(max(want, a), b)


def solve(fx: float, fy: float, z: float, protected: list[Box], stats: GuardStats | None = None,
          frame: int = 0, margin: float = rules.FRAME_MARGIN_PX) -> tuple[float, float, float, float]:
    """Devolve a janela de câmara (x0, y0, vw, vh) que respeita o pedido o mais possível sem cortar nada protegido."""
    W, H = float(rules.WIDTH), float(rules.HEIGHT)
    z = rules.clamp_zoom(z)
    inside = [b for b in protected if b[2] > 0 and b[0] < W and b[3] > 0 and b[1] < H]
    if stats is not None:
        stats.frames += 1
    if not inside:
        vw, vh = W / z, H / z
        return min(max(fx - vw / 2, 0), W - vw), min(max(fy - vh / 2, 0), H - vh), vw, vh
    out_of_world = [b for b in inside if b[0] < -2 or b[1] < -2 or b[2] > W + 2 or b[3] > H + 2]
    if out_of_world and stats is not None:
        stats.violations.append({"frame": frame, "boxes": [[round(v) for v in b] for b in out_of_world],
                                 "detail": "elemento protegido sai do ecrã (erro de blocking: mudar a posição no YAML)"})
    U = union([(max(0.0, b[0]), max(0.0, b[1]), min(W, b[2]), min(H, b[3])) for b in inside])
    zz = z
    while True:
        vw, vh = W / zz, H / zz
        want_x = min(max(fx - vw / 2, 0), W - vw)
        want_y = min(max(fy - vh / 2, 0), H - vh)
        x0 = _axis(U[0], U[2], vw, W, want_x, margin)
        y0 = _axis(U[1], U[3], vh, H, want_y, margin)
        if x0 is not None and y0 is not None:
            if stats is not None:
                if zz < z - 1e-9:
                    stats.zoom_reduced += 1
                elif abs(x0 - want_x) > 0.5 or abs(y0 - want_y) > 0.5:
                    stats.recentred += 1
            return x0, y0, vw, vh
        if zz <= 1.0 + 1e-9:
            # nem o plano completo chega: algo protegido sai do próprio ecrã (erro de blocking)
            if stats is not None:
                stats.violations.append({"frame": frame, "union": [round(v) for v in U],
                                         "detail": "elemento protegido fora do ecrã mesmo sem zoom"})
            return 0.0, 0.0, W, H
        zz = max(1.0, zz - 0.0025)
