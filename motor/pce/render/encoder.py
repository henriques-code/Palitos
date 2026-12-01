"""Codificação de vídeo: fotogramas RGB → ffmpeg por pipe (sem gravar PNGs em disco)."""
from __future__ import annotations

import shutil
import subprocess
from typing import Optional

import numpy as np

FFMPEG = shutil.which("ffmpeg") or "ffmpeg"


class FFmpegPipe:
    """Mesmos parâmetros de vídeo do S06 final: libx264, preset medium, CRF 20, yuv420p, +faststart."""

    def __init__(self, path: str, fps: int, size: tuple[int, int], audio: Optional[str] = None,
                 crf: int = 20, preset: str = "medium", audio_bitrate: str = "192k") -> None:
        w, h = size
        cmd = [FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{w}x{h}", "-framerate", str(fps), "-i", "-"]
        if audio:
            cmd += ["-i", audio]
        cmd += ["-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p", "-r", str(fps)]
        if audio:
            cmd += ["-c:a", "aac", "-b:a", audio_bitrate, "-shortest"]
        cmd += ["-movflags", "+faststart", path]
        self.size = size
        self.frames = 0
        self._p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)

    def write(self, rgb: np.ndarray) -> None:
        h, w = rgb.shape[:2]
        if (w, h) != self.size or rgb.dtype != np.uint8 or rgb.shape[2] != 3:
            raise ValueError(f"fotograma {rgb.shape} {rgb.dtype}; esperado {self.size[1]}x{self.size[0]}x3 uint8")
        assert self._p.stdin is not None
        self._p.stdin.write(np.ascontiguousarray(rgb).tobytes())
        self.frames += 1

    def close(self) -> None:
        assert self._p.stdin is not None
        self._p.stdin.close()
        err = self._p.stderr.read().decode(errors="replace") if self._p.stderr else ""
        if self._p.wait() != 0:
            raise RuntimeError(f"ffmpeg falhou: {err[:600]}")

    def __enter__(self) -> "FFmpegPipe":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        if exc_type is None:
            self.close()
        else:
            self._p.kill()
