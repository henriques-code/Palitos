# Palitos — Palitoons

Código do canal **Palitoons** (@PalitoonsTV): Shorts de humor em inglês com bonecos de palitos, no estilo storytime.

- **Gestão:** Notion — "Gestão do universo"
- **Ficheiros (imagens, vídeos, vozes, docs):** Google Drive — "Base de conhecimento"
- **Código:** este repositório (privado)

## Pipeline
1. `python3 anim2.py <ini> <fim>` → PNGs (SVG → rsvg-convert) em `frames2/`
2. `python3 sfx2.py` → `sfx2.wav`
3. `ffmpeg -framerate 30 -i frames2/f%04d.png -i sfx2.wav -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -af loudnorm=I=-14:TP=-1.5 -shortest out.mp4`

## Vozes
`codigo/gerar_vozes.py` usa o Kokoro-82M (Apache 2.0) via `kokoro-onnx` e precisa de `kokoro-v1.0.onnx` e `voices-v1.0.bin` (releases de thewh1teagle/kokoro-onnx).

Nada é publicado sem o OK explícito do João, por vídeo e por plataforma.
