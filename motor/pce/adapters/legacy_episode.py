"""Adaptador de episódios antigos (scripts shortNN_*.py).

Carrega um script de episódio como biblioteca, isolado (cópias próprias de `rig`,
`rig_plus`, …), sem correr o render nem o master do script. Expõe:

  ep.frame_svg(f)  → SVG do fotograma f (exatamente o que o script desenha)
  ep.n_frames, ep.fps, ep.duration_s, ep.segments (timeline.json do script)

Serve para: (1) o benchmark *golden* da Fase 1 (o PCE renderiza o S06 igual ao
original), (2) medir episódios antigos (S03, S05, S06) com as métricas do PCE.

Pré-requisito: o modo `so_audio` do script já correu em `out_dir` (timeline.json + mix.wav).
"""
from __future__ import annotations

import json
import os
import sys
import types
from dataclasses import dataclass, field

from .isolation import REPO_CODE_DIR, fresh_modules, patched_argv

_CUT_MARKER = "def render("   # tudo a partir daqui é render/master do script: não corre


def _voice_stub() -> types.ModuleType:
    m = types.ModuleType("gerar_vozes")

    def falar(*_a, **_k):
        raise RuntimeError("vozes indisponíveis no modo render: correr o so_audio do script primeiro")
    m.falar = falar
    return m


@dataclass(frozen=True)
class LegacySpec:
    """Receita picklable para construir o episódio dentro de cada processo de render."""
    script: str                      # nome do ficheiro em codigo/ (ex.: "short06_views.py") ou caminho
    out_dir: str                     # pasta onde o so_audio escreveu timeline.json
    env: tuple[tuple[str, str], ...] = field(default_factory=tuple)   # ex.: (("HOOK","A"),)

    def build(self) -> "LegacyEpisode":
        return LegacyEpisode(self)


class LegacyEpisode:
    def __init__(self, spec: LegacySpec) -> None:
        self.spec = spec
        path = spec.script if os.path.isabs(spec.script) else os.path.join(REPO_CODE_DIR, spec.script)
        if not os.path.exists(os.path.join(spec.out_dir, "timeline.json")):
            raise FileNotFoundError(f"falta {spec.out_dir}/timeline.json — correr primeiro: "
                                    f"python3 {os.path.basename(path)} {spec.out_dir} so_audio")
        with open(path, encoding="utf-8") as f:
            src = f.read()
        if _CUT_MARKER not in src:
            raise ValueError(f"{path}: não encontrei '{_CUT_MARKER}' — formato de episódio desconhecido")
        src = src[: src.index(_CUT_MARKER)]
        ns: dict = {"__file__": path, "__name__": f"pce_legacy_{os.path.basename(path)[:-3]}"}
        old_env = {k: os.environ.get(k) for k, _ in spec.env}
        os.environ.update(dict(spec.env))
        try:
            with fresh_modules(os.path.dirname(path)), patched_argv([path, spec.out_dir, "lib"]):
                # O render não precisa de vozes: alguns scripts importam gerar_vozes no topo, o que
                # carregaria o Kokoro (~330 MB) em cada processo. Fica um módulo vazio no lugar.
                sys.modules["gerar_vozes"] = _voice_stub()
                exec(compile(src, path, "exec"), ns)
        finally:
            for k, v in old_env.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
        for name in ("frame", "FPS", "DUR", "timeline"):
            if name not in ns:
                raise ValueError(f"{path}: o script não define {name!r}")
        self._ns = ns
        self.fps: int = int(ns["FPS"])
        self.duration_s: float = float(ns["DUR"])
        self.n_frames: int = int(self.duration_s * self.fps)     # igual ao NFR dos scripts
        self.segments: list[dict] = ns["timeline"]
        self.size: tuple[int, int] = (int(ns.get("W", 1080)), int(ns.get("H", 1920)))
        self._next = 0                                       # próximo fotograma ainda não construído

    def frame_svg(self, f: int) -> str:
        """SVG do fotograma f, com o mesmo resultado de um render sequencial.

        Os scripts antigos têm estado que depende da ORDEM dos fotogramas (lacuna G4):
        p. ex. `arms_mix` cria posições de braço na 1.ª vez que aparecem e decide aí se o
        braço fica à frente ou atrás do corpo. Para garantir o mesmo resultado em qualquer
        ordem/processo, o adaptador "reproduz o histórico": constrói (só o SVG, sem
        rasterizar, ~1–2 ms cada) todos os fotogramas anteriores que este processo ainda
        não construiu. Se pedirem um fotograma para trás, recarrega o episódio do zero.
        """
        if not 0 <= f < self.n_frames:
            raise IndexError(f"fotograma {f} fora de 0..{self.n_frames - 1}")
        if f < self._next:
            self.__init__(self.spec)                      # estado limpo, recomeça do fotograma 0
        frame = self._ns["frame"]
        for i in range(self._next, f):
            frame(i)
        self._next = f + 1
        return frame(f)

    def namespace_get(self, name: str, default=None):
        """Acesso só de leitura a símbolos do script (ex.: 'agenda', 'SEGS') para métricas."""
        return self._ns.get(name, default)


def load_timeline_json(out_dir: str) -> dict:
    with open(os.path.join(out_dir, "timeline.json"), encoding="utf-8") as f:
        return json.load(f)
