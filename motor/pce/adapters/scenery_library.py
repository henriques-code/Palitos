"""Biblioteca de cenários (arq. 10; diretriz 17): linha do chão + adereços-chave protegidos.

Cada cenário regista:
  - floor_y: onde assentam os pés;
  - key_props: caixas (x, y, largura, altura, mundo 1080×1920) dos elementos críticos que o
    Framing Guard nunca deixa cortar;
  - approved: estado de aprovação (regra 30). Só "approved" deve ir para episódios publicados.

Fontes: `codigo/cenarios.py` (6 cenários) e cenários antigos desenhados dentro de episódios,
extraídos sem os alterar (o estúdio da Lexi vem do S06 aprovado).
"""
from __future__ import annotations

import ast
import os
from dataclasses import dataclass, field

from .isolation import REPO_CODE_DIR, fresh_modules


@dataclass(frozen=True)
class SceneInfo:
    name: str
    source: str                                     # "cenarios" | "legacy:<script>"
    floor_y: float
    key_props: dict[str, tuple[float, float, float, float]] = field(default_factory=dict)
    approved: bool = False
    note: str = ""


LIBRARY: dict[str, SceneInfo] = {
    "escola": SceneInfo("escola", "cenarios", 1500.0,
                        {"quadro": (80, 330, 920, 560), "relogio": (930, 180, 140, 140)},
                        False, "cenarios.py; há outra escola no S05 (classroom_bg) — escolher uma com o João"),
    "estudio_lexi": SceneInfo("estudio_lexi", "legacy:short06_views.py", 1570.0,
                              {"porta": (58, 574, 252, 586), "monitor": (312, 544, 492, 362),
                               "movel": (318, 944, 480, 216), "cartaz": (850, 745, 190, 235),
                               "prateleira": (842, 600, 200, 122)},
                              True, "Aprovado no S06 v2 (23/11). Sem sofá (o sofá depende da escala do episódio)."),
    # Padrão "profundidade" (26/11/2026): sala em perspetiva + primeiro plano com parallax (adapters/depth_scenes.py)
    "estudio_tv": SceneInfo("estudio_tv", "depth", 1560.0,
                            {"ecra": (200, 444, 680, 412), "on_air": (250, 332, 300, 80), "studio_a": (600, 336, 260, 74)},
                            False, "Novo padrão com profundidade; espera 'OK cenário estudio_tv'"),
    "sala_exame": SceneInfo("sala_exame", "depth", 1560.0,
                            {"quadro": (228, 540, 624, 342), "temporizador": (400, 354, 280, 150)},
                            False, "Novo padrão com profundidade (piloto S05 v4); espera 'OK cenário sala_exame'"),
    "cozinha": SceneInfo("cozinha", "cenarios", 1500.0, {}, False, "adereços-chave por registar"),
    "sala": SceneInfo("sala", "cenarios", 1500.0, {}, False, "adereços-chave por registar"),
    "escritorio": SceneInfo("escritorio", "cenarios", 1500.0, {}, False, "adereços-chave por registar"),
    "rua": SceneInfo("rua", "cenarios", 1500.0, {}, False, "adereços-chave por registar"),
    "supermercado": SceneInfo("supermercado", "cenarios", 1500.0, {}, False, "adereços-chave por registar"),
}

MONITOR_SCREEN_LEXI = (328, 560, 460, 330)
SCREEN_ESTUDIO_TV = (222, 466, 636, 300)            # ecrã de emissão (widgets dentro)
TIMER_SALA_EXAME = (416, 370, 248, 118)             # painel do temporizador da sala de exame          # SCR do S06: onde um widget aparece "dentro" do monitor


def get(name: str) -> SceneInfo:
    try:
        return LIBRARY[name]
    except KeyError:
        raise ValueError(f"cenário desconhecido: {name} (biblioteca: {', '.join(sorted(LIBRARY))})") from None


def legacy_scene_svg(script: str, name: str) -> str:
    """Desenha um cenário antigo SEM correr o episódio: extrai só as funções do cenário do script."""
    path = os.path.join(REPO_CODE_DIR, script)
    src = open(path, encoding="utf-8").read()
    tree = ast.parse(src)
    keep_fn = {"fmt", "studio_bg", "floor_bg"}
    keep_const = {"W", "H", "SCR"}
    body = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in keep_fn:
            body.append(node)
        elif isinstance(node, ast.Assign):
            names = {t.id for t in node.targets if isinstance(t, ast.Name)}
            names |= {e.id for t in node.targets if isinstance(t, ast.Tuple) for e in t.elts if isinstance(e, ast.Name)}
            if names & keep_const:
                body.append(node)
    mod = ast.Module(body=body, type_ignores=[])
    with fresh_modules():
        import math
        import premium
        ns = {"math": math, "K": premium.K}
        exec(compile(mod, path, "exec"), ns)
    if name == "estudio_lexi":
        return ns["studio_bg"](0.0, "lib", {"svg": "", "bg": "#121826", "door": 0.0}) + ns["floor_bg"]("lib")
    raise ValueError(f"{name}: extração antiga não definida")
