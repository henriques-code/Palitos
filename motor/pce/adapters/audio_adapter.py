"""Vozes (Kokoro, vozes fixas por personagem), lip sync (Rhubarb) e master (−12 LUFS).

Usa o código aprovado (`gerar_vozes.falar`, `masterizar.masterizar`) através do isolamento,
sem o copiar. As vozes ficam presas ao elenco em rules.VOICE_FILE_ID (regras 3 e 14).
"""
from __future__ import annotations

import json
import os
import subprocess
from typing import Optional

import numpy as np

from .. import rules
from .isolation import chdir, fresh_modules

RHUBARB = os.environ.get("RHUBARB", "/home/claude/rhubarb_dl/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb")
MODELS_DIR = os.environ.get("KOKORO_DIR", "/home/claude/models")
SONS = os.environ.get("SONS", os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "sons")))
SR = 44100


class Voices:
    def __init__(self, models_dir: str = MODELS_DIR) -> None:
        if not os.path.exists(os.path.join(models_dir, "kokoro-v1.0.onnx")):
            raise FileNotFoundError(f"modelos Kokoro não encontrados em {models_dir} (KOKORO_DIR)")
        self.models_dir = models_dir
        with fresh_modules(), chdir(models_dir):        # fresh_modules muda para uma pasta temporária; chdir depois
            import gerar_vozes
        self._gv = gerar_vozes

    def speak(self, char: str, text: str, out_mp3: str) -> None:
        if char not in rules.VOICE_FILE_ID:
            raise ValueError(f"personagem sem voz aprovada: {char}")
        with chdir(self.models_dir):
            self._gv.falar(rules.VOICE_FILE_ID[char], text, os.path.abspath(out_mp3))


def load_audio(path: str, sr: int = SR) -> np.ndarray:
    a = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(a, np.float32).copy()


def lipsync(mp3: str, text: str, fps: int) -> list[list]:
    """Visemas Rhubarb [[t0, t1, 'A'..'X'], …], com cues < 2 fotogramas fundidos (igual ao S06)."""
    wav, txt = mp3[:-4] + "_rh.wav", mp3[:-4] + "_rh.txt"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp3, "-ar", "16000", "-ac", "1", wav], check=True)
    with open(txt, "w", encoding="utf-8") as f:
        f.write(text)
    r = subprocess.run([RHUBARB, "-f", "json", "-d", txt, "--extendedShapes", "GHX", "-q", wav],
                       capture_output=True, text=True, check=True)
    out: list[list] = []
    for c in json.loads(r.stdout)["mouthCues"]:
        c = [c["start"], c["end"], c["value"]]
        if out and (c[1] - c[0]) < 2 / fps:
            out[-1][1] = c[1]
        else:
            out.append(c)
    return out


def load_sfx(rel: str, sr: int = SR, sons_dir: Optional[str] = None) -> np.ndarray:
    import soundfile as sf
    path = os.path.join(sons_dir or SONS, rel)
    x, s = sf.read(path, dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    if s != sr:
        x = np.interp(np.arange(0, len(x), s / sr), np.arange(len(x)), x).astype(np.float32)
    return x


def master(wav_in: str, wav_out: str) -> tuple[float, float]:
    """−12 LUFS / ≤ −1 dBTP com o masterizar.py aprovado. Devolve (LUFS, dBTP) medidos."""
    with fresh_modules():
        import masterizar
    I, TP = masterizar.masterizar(wav_in, wav_out, alvo=rules.LOUDNESS_LUFS)
    # Nota v1.1: com SFX de pico alto, a cadeia aprovada (limitador a 0,8) pode ficar até ~0,9 LU abaixo
    # do alvo (T0002: −12,86). Não se mexe na cadeia aprovada sem OK; o QC assinala o desvio.
    return I, TP
