"""Base de tempo: o PCE trabalha sempre em fotogramas inteiros.

Os segundos só existem na entrada (guião) e na saída (relatórios). Esta é a
única conversão do motor.
"""
from __future__ import annotations

from dataclasses import dataclass

from .. import rules


@dataclass(frozen=True)
class Timebase:
    fps: int = rules.FPS

    def __post_init__(self) -> None:
        if self.fps <= 0:
            raise ValueError("fps tem de ser positivo")

    def to_frame(self, seconds: float) -> int:
        """Segundos → fotograma (arredondado ao mais próximo)."""
        return int(round(seconds * self.fps))

    def to_seconds(self, frame: int) -> float:
        return frame / self.fps

    def frame_count(self, duration_s: float) -> int:
        """Nº de fotogramas de um vídeo com esta duração (igual ao int(DUR*FPS) dos scripts atuais)."""
        return int(duration_s * self.fps)

    def to_samples(self, frame: int, sample_rate: int) -> int:
        """Início de um fotograma em amostras de áudio (sincronização ao sample)."""
        return int(round(frame * sample_rate / self.fps))


DEFAULT = Timebase()
