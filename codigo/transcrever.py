# QC de legendas: transcreve o áudio de um vídeo com faster-whisper (modelo small.en, CPU).
# Uso: HF_HUB_DISABLE_XET=1 python3 transcrever.py video.mp4
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for s in WhisperModel("small.en",device="cpu",compute_type="int8").transcribe(a,language="en")[0]:
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text.strip()}")
