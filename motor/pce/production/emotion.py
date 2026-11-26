"""Emotion Director (v1.2, arq. 9.3–9.4): 44 expressões = 18 do rig + 26 só por parâmetros.

Uma emoção não é um desenho novo: é rosto (parâmetros do rig: olhos, pálpebra, pupila, sobrancelhas,
boca, extras) + corpo (braços, inclinação, salto) + acento (FX pequeno) + dicas de som e câmara +
tempo (antecipação 2 f → overshoot 3 f a 110% → assentar 4 f).

Regra 22 respeitada: os bonecos não mudam. As 26 novas usam só formas que o rig já desenha
(as mesmas bocas, olhos e extras), em combinações novas. As 8 que precisam de desenho novo
(starstruck, dizzy, wink_smirk, jaw_drop, confused, realization, mind_blown, rage_explode)
ficam para a v1.5, com folha de expressões e "OK expressões".

No YAML: `expr: {gus: nervous}` aceita qualquer emoção desta biblioteca OU qualquer expressão do rig.
Se o beat não der braços a essa personagem, entram os braços da emoção.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Emotion:
    id: str
    family: str
    base: str                                   # expressão do rig de partida
    face: dict = field(default_factory=dict)    # parâmetros que mudam em relação à base (vazio = existente)
    arms: tuple | None = None
    lean: float = 0.0                           # graus (+ = para a frente/descaído)
    hop: float = 0.0                            # salto de reação (fração de 90 px)
    accent: str | None = None                   # "!", "?", "sweat", "lines", "cloud", "sparkle"
    sfx: str | None = None                      # dica para o Sound Director (ficheiro da biblioteca de sons)
    camera: str | None = None                   # dica: "snap" | "push"
    timing: str = "standard"                    # standard | double_take | eye_roll
    status: str = "param"                       # "rig" (já existia) | "param" (nova, só parâmetros)


def _e(id, family, base, face=None, **kw):
    return Emotion(id, family, base, dict(face or {}), status="param" if face else "rig", **kw)


LIB: dict[str, Emotion] = {e.id: e for e in [
    # ---------------------------------------------------------------- Alegria (8)
    _e("happy", "alegria", "happy", arms=("belly", "down")),
    _e("joyful", "alegria", "happy", {"open": 1.05, "brow": (-14, -12), "mouth": "laugh", "fx": ["blush"]},
       arms=("both_up", "both_up"), hop=0.5, accent="sparkle", sfx="cartoon/brilho.wav"),
    _e("laughing", "alegria", "laugh", arms=("belly", "belly"), lean=-3),
    _e("giggle", "alegria", "laugh", {"brow": (-8, -6), "fx": ["blush"]}, arms=("front", "front"), lean=2),
    _e("proud", "alegria", "happy", {"open": 0.9, "lid": 0.25, "ps": 1.0, "brow": (-6, 8), "mouth": "smile", "fx": []},
       arms=("hips", "hips"), lean=-4),
    _e("smug", "alegria", "smug", arms=("hips", "hips")),
    _e("excited", "alegria", "surprised", {"open": 1.2, "ps": 1.1, "brow": (-24, -20), "mouth": "laugh", "fx": ["blush"]},
       arms=("fist_up", "fist_up"), hop=0.6, accent="!", sfx="cartoon/apito_sobe.wav"),
    _e("blushing", "alegria", "happy", {"open": 0.8, "lid": 0.2, "pup": (6, 4), "brow": (-10, -6), "mouth": "smile_s",
                                         "fx": ["blush_big"]}, arms=("front", "front"), lean=3),
    # ---------------------------------------------------------------- Tristeza (6)
    _e("sad", "tristeza", "sad", arms=("down", "down"), lean=3),
    _e("crying", "tristeza", "crying", arms=("facepalm", "down")),
    _e("sobbing", "tristeza", "crying", {"open": 0.3, "lid": 0.7, "fx": ["tears_joy", "tear", "shake"]},
       arms=("facepalm", "facepalm"), lean=5),
    _e("disappointed", "tristeza", "sad", {"open": 0.7, "lid": 0.45, "pup": (0, 8), "brow": (-10, 4), "mouth": "flat", "fx": []},
       arms=("down", "down"), lean=4, sfx="cartoon/apito_desce.wav"),
    _e("defeated", "tristeza", "sad", {"open": 0.45, "lid": 0.7, "pup": (0, 10), "brow": (-14, 10), "mouth": "frown", "fx": []},
       arms=("down", "down"), lean=7, accent="cloud", sfx="cartoon/apito_desce.wav"),
    _e("sulking", "tristeza", "pout", arms=("cross", "cross")),
    # ---------------------------------------------------------------- Raiva (6)
    _e("annoyed", "raiva", "angry", {"open": 0.7, "lid": 0.45, "brow": (12, -4), "mouth": "flat", "fx": []}, arms=("cross", "cross")),
    _e("angry", "raiva", "angry", arms=("fist_up", "hips")),
    _e("furious", "raiva", "angry", {"open": 1.0, "lid": 0.2, "ps": 0.7, "brow": (28, -14), "mouth": "scream", "fx": ["vein", "shake"]},
       arms=("fist_up", "fist_up"), hop=0.3, accent="!", camera="snap"),
    _e("grumpy", "raiva", "angry", {"open": 0.6, "lid": 0.5, "pup": (0, 4), "brow": (16, 0), "mouth": "frown", "fx": []},
       arms=("cross", "cross"), lean=2),
    _e("frustrated", "raiva", "angry", {"open": 0.8, "lid": 0.3, "brow": (18, -8), "mouth": "grit", "fx": ["vein", "sweat"]},
       arms=("facepalm", "down")),
    _e("determined", "raiva", "determined", arms=("fist_up", "hips")),
    # ---------------------------------------------------------------- Surpresa (4 + 2 abaixo)
    _e("surprised", "surpresa", "surprised", arms=("both_up", "both_up")),
    _e("shocked", "surpresa", "shocked", arms=("both_up", "both_up"), accent="lines", camera="snap"),
    _e("gasp", "surpresa", "surprised", {"open": 1.3, "ps": 0.5, "brow": (-28, -26), "mouth": "o", "fx": []},
       arms=("front", "front"), lean=-3, sfx="cartoon/surpresa.wav", camera="snap"),
    _e("double_take", "surpresa", "surprised", {"open": 1.25, "ps": 0.6, "brow": (-26, -24)},
       arms=("both_up", "both_up"), accent="lines", sfx="cartoon/whoosh_rapido.wav", camera="snap", timing="double_take"),
    # ---------------------------------------------------------------- Medo (5)
    _e("scared", "medo", "scared", arms=("both_up", "both_up")),
    _e("terrified", "medo", "scared", {"open": 1.4, "ps": 0.35, "brow": (-30, 0), "mouth": "scream", "fx": ["sweat", "shake"]},
       arms=("both_up", "both_up"), lean=-5, accent="sweat", sfx="cartoon/surpresa.wav"),
    _e("nervous", "medo", "fakecalm", {"open": 1.0, "ps": 0.6, "brow": (-14, 4), "mouth": "wavy", "fx": ["sweat"]},
       arms=("clench", "clench"), accent="sweat", sfx="cartoon/gulp.wav"),
    _e("panicked", "medo", "scared", {"open": 1.3, "ps": 0.45, "pup": (0, 0), "brow": (-28, 4), "mouth": "scream", "fx": ["sweat", "shake"]},
       arms=("both_up", "both_up"), hop=0.3, accent="!", camera="snap"),
    _e("cringe", "medo", "disgusted", arms=("front", "front"), lean=-4),
    # ---------------------------------------------------------------- Desdém (5)
    _e("disgusted", "desdem", "disgusted", arms=("front", "down"), lean=-3),
    _e("unimpressed", "desdem", "deadpan", {"open": 0.55, "lid": 0.55, "brow": (4, 4)}, arms=("cross", "cross")),
    _e("eye_roll", "desdem", "deadpan", {"open": 0.7, "lid": 0.3, "pup": (4, -12), "ps": 0.9, "brow": (-6, 2)},
       arms=("cross", "cross"), lean=-2, timing="eye_roll"),
    _e("side_eye", "desdem", "deadpan", {"open": 0.55, "lid": 0.45, "pup": (12, 0), "brow": (8, -2), "asym": True},
       arms=("cross", "cross")),
    _e("deadpan", "desdem", "deadpan", arms=("cross", "cross")),
    # ---------------------------------------------------------------- Pensamento (4 + suspicious)
    _e("thinking", "pensamento", "neutral", {"open": 0.9, "lid": 0.1, "pup": (8, -8), "brow": (-4, 10), "mouth": "flat"},
       arms=("think", "down"), accent="?"),
    _e("suspicious", "pensamento", "suspicious", arms=("cross", "cross")),
    _e("scheming", "pensamento", "smug", {"open": 0.55, "lid": 0.55, "pup": (6, 2), "brow": (22, -6)}, arms=("front", "front"), lean=3),
    _e("curious", "pensamento", "neutral", {"open": 1.12, "ps": 0.9, "pup": (6, -4), "brow": (-18, -4), "mouth": "o"},
       arms=("think", "down"), lean=4, accent="?"),
    # ---------------------------------------------------------------- Social / comédia (7)
    _e("embarrassed", "social", "embarrassed", arms=("facepalm", "down")),
    _e("awkward_smile", "social", "fakecalm", arms=("front", "front")),
    _e("guilty", "social", "embarrassed", {"open": 0.7, "lid": 0.35, "pup": (10, 6), "brow": (-14, 8), "mouth": "wavy", "fx": ["sweat"]},
       arms=("down", "down"), lean=3, accent="sweat"),
    _e("innocent", "social", "happy", {"open": 1.15, "ps": 1.15, "pup": (0, -6), "brow": (-16, -16), "mouth": "smile_s", "fx": ["blush"]},
       arms=("front", "front"), sfx="cartoon/brilho.wav"),
    _e("sleepy", "social", "sleepy", arms=("down", "down"), lean=4),
    _e("bored", "social", "sleepy", {"open": 0.5, "lid": 0.6, "pup": (0, 0), "brow": (0, 4), "mouth": "flat"}, arms=("down", "down"), lean=4),
]}

EXTRAS = ("neutral", "love", "pop", "sick", "laugh", "pout", "fakecalm")      # nomes do rig que continuam válidos
TRANSITION = {"antic": 2, "overshoot": 3, "settle": 4}                          # fotogramas (arq. 9.3)


class EmotionDirector:
    version = "1.2.0"

    def __init__(self, rig_adapter) -> None:
        self.rig = rig_adapter
        E = rig_adapter.rig.E
        pts = getattr(rig_adapter.rig, "EXPR_PT", None)
        for em in LIB.values():
            key = self.rig_key(em.id)
            if key not in E:
                E[key] = {**E[em.base], **em.face}
                if pts is not None and em.base in pts:
                    pts[key] = pts[em.base]
            ov = key + "@ov"                                                    # overshoot a 110%
            if ov not in E:
                p = dict(E[key])
                p["open"] = round(p.get("open", 1.0) * 1.1, 3)
                bi, bo = p.get("brow", (0, 0))
                p["brow"] = (bi * 1.1 + (-3 if bi <= 0 else 3), bo * 1.1)
                E[ov] = p
                if pts is not None and em.base in pts:
                    pts[ov] = pts[em.base]

    @staticmethod
    def rig_key(name: str) -> str:
        em = LIB.get(name)
        if em is None:
            return name
        return em.base if em.status == "rig" else f"emo_{em.id}"

    @staticmethod
    def get(name: str) -> Emotion | None:
        return LIB.get(name)

    def valid(self, name: str) -> bool:
        return name in LIB or name in self.rig.rig.E

    def transition(self, frames_since: int) -> tuple[str, tuple[float, float]]:
        """(fase, squash) para os fotogramas logo a seguir à troca de expressão."""
        a, o, s = TRANSITION["antic"], TRANSITION["overshoot"], TRANSITION["settle"]
        if frames_since < a:
            return "antic", (1.03, 0.96)
        if frames_since < a + o:
            return "overshoot", (0.98, 1.05)
        if frames_since < a + o + s:
            k = (frames_since - a - o) / s
            return "settle", (1.0 - 0.01 * (1 - k), 1.0 + 0.02 * (1 - k))
        return "hold", (1.0, 1.0)


def counts() -> dict:
    return {"total": len(LIB), "rig": sum(e.status == "rig" for e in LIB.values()),
            "param": sum(e.status == "param" for e in LIB.values())}
