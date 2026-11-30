"""Palitoons Cinematic Engine — regras fixas do canal (fonte única).

Nenhum Director escreve limites no próprio código: lê-os daqui. Alterar um valor
aqui é alterar uma regra do canal e exige OK do João.

Fontes: handoff #10 (regras 1–33), docs/06_Regras_Realizacao_Enquadramento.md,
architecture.md v1.2 (secções 5.3, 11.2, 13.1, 27).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType

# ------------------------------------------------------------------ formato
FPS = 30                      # padrão do canal (60 fps só por configuração explícita)
WIDTH, HEIGHT = 1080, 1920
BLEED = 1.2                   # tela do mundo = 1296×2304 (zoom, Dutch e parallax sem bordas)
WORLD_W, WORLD_H = round(WIDTH * BLEED), round(HEIGHT * BLEED)

# ------------------------------------------------------------------ duração (regra 4)
MIN_DURATION_S = 15.0
MAX_DURATION_S = 22.0

# ------------------------------------------------------------------ câmara (regra 25, arq. 5.3)
MAX_ZOOM = 1.05
MAX_ROLL_DEG = 3.0
MAX_PAN_PX = 40.0
MAX_SHAKE_PX = 8.0

# ------------------------------------------------------------------ enquadramento (regra 25, doc 06 §1)
CHAR_HEIGHT_MIN_FRAC = 0.25   # 480 px
CHAR_HEIGHT_MAX_FRAC = 0.30   # 576 px
CHAR_HEIGHT_WIDE_MIN_FRAC = 0.22
FRAME_MARGIN_PX = 24          # caixa da personagem dentro do ecrã com esta margem
SIDE_MARGIN_PX = 60           # doc 06 §1
UI_RIGHT_X = 940              # faixa direita: botões das apps (sem rostos nem texto importante)
UI_BOTTOM_Y = 1600            # nada importante abaixo (doc 06 §1)
MAX_CHAR_OVERLAP_FRAC = 0.15  # correção 33

# ------------------------------------------------------------------ retenção (arq. 11.2, 27, 30)
MAX_STATIC_S = 2.0            # nenhuma janela de 2 s sem mudança significativa
TARGET_STATIC_S = 1.5
HOOK_FIRST_ACTION_S = 0.5
PAYOFF_WINDOW_S = 3.0
CTA_MIN_S, CTA_MAX_S = 1.0, 2.0
WPS_BAND = (1.6, 2.6)         # palavras por segundo de fala (OK do João 24/11: pausas cómicas são intencionais)

# ------------------------------------------------------------------ som (regras 14, 20, 31; doc 06 §8)
LOUDNESS_LUFS = -12.0         # fonte única (o −14 do README/LEIA-ME está desatualizado)
LOUDNESS_TOL_LU = 0.5
TRUE_PEAK_MAX_DBTP = -1.0
MAX_SILENCE_S = 0.7
SFX_MIN_GAP_S = 2.0           # ≤ 1 SFX a cada ~2 s (exceto comic_burst)
SFX_COLLISION_S = 0.120
MUSIC_DB_BELOW_DIALOGUE = (-25.0, -20.0)
MUSIC_MAX_EPISODE_SHARE = 0.5

# ------------------------------------------------------------------ fotossensibilidade (arq. 8.4)
MAX_FLASHES_PER_S = 3

# ------------------------------------------------------------------ elenco e vozes (regras 2, 3, 14, 22)
CAST = MappingProxyType({
    "matchy":   "am_fenrir",
    "olive":    "bf_isabella",
    "grandpa":  "bm_lewis",
    "gus":      "am_eric",
    "stickbot": "am_echo",
    "lagzilla": "am_puck",
    "lexi":     "af_nova",
})
VOICE_FILE_ID = MappingProxyType({   # ids usados por gerar_vozes.falar()
    "matchy": "01_Fosforo", "olive": "02_Azeitona", "grandpa": "03_Avo", "gus": "04_Bufas",
    "stickbot": "05_Palito_IA", "lagzilla": "06_Gamer", "lexi": "07_Influencer",
})

# ------------------------------------------------------------------ Audience Director (diretriz 12)
AUDIENCE_WINDOWS = (("0-2s", 0.0, 2.0), ("2-5s", 2.0, 5.0), ("5-10s", 5.0, 10.0))   # + "recompensa final"

# ------------------------------------------------------------------ notas (arq. 23.5, 27.3)
PRI_WEIGHTS = MappingProxyType({"hook": 0.25, "curiosity": 0.20, "retention": 0.20,
                                "payoff": 0.20, "rewatch": 0.15})
QUALITY_GATE = 70.0           # portão por cena (nível 3: só portão, não otimiza)


@dataclass(frozen=True)
class Violation:
    rule: str
    detail: str
    frame: int | None = None


def check_duration(seconds: float) -> list[Violation]:
    if seconds < MIN_DURATION_S or seconds > MAX_DURATION_S:
        return [Violation("duration", f"{seconds:.2f} s fora de {MIN_DURATION_S:.0f}–{MAX_DURATION_S:.0f} s")]
    return []


def check_cast(characters) -> list[Violation]:
    return [Violation("cast", f"personagem não aprovada: {c}") for c in characters if c not in CAST]


def clamp_zoom(z: float) -> float:
    return max(1.0, min(MAX_ZOOM, z))


def clamp_roll(deg: float) -> float:
    return max(-MAX_ROLL_DEG, min(MAX_ROLL_DEG, deg))


def check_pri_weights() -> None:
    total = sum(PRI_WEIGHTS.values())
    if abs(total - 1.0) > 1e-9:
        raise ValueError(f"pesos do PRI somam {total}, devem somar 1.0")


check_pri_weights()


# --- v2.0-R (29/11/2026, Remotion) -------------------------------------------------
MIN_SCENES = 1                 # OK regras 29/11/2026: 1–2 cenários por episódio; a variedade vem de câmaras e cortes
MAX_SCENES = 2
MIN_SCENE_LAYERS = 4           # nenhum cenário com menos de 4 camadas
IDEAL_SCENE_LAYERS = 6
MAX_VISUAL_STILL_S = 2.0       # nenhum momento visualmente igual durante mais de 2 s

# "OK cortes" (29/11/2026): cortes secos ENTRE PLANOS passam a ser permitidos (Viral Director Mode:
# ângulo novo a cada 1–2 s). Substitui a regra antiga do doc 06 ("sem cortes secos").
HARD_CUTS_ALLOWED = True
SHOT_CHANGES_PER_10S = (4.0, 10.0)   # ritmo de planos desejado (antes 3–6)
