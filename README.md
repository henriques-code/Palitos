# Palitos — motor de animação do canal Palitoons (@PalitoonsTV)

Repositório privado, só do projeto Palitos.

## Ramos
- `main`: scripts Python do motor antigo (`codigo/`).
- `pce-arquitetura`: **motor atual** (PCE v1.2 + v2.0-R).

## Estrutura do ramo `pce-arquitetura`
| Pasta | O que é |
|---|---|
| `motor/pce/` | PCE (Palitoons Cinematic Engine), em Python: diretores de história, emoção, vida, som, retenção e audiência; masterização −12 LUFS; scores. Testes em `motor/pce/tests/` |
| `remotion/` | Render em Remotion 4: 10 câmaras, 7 luzes, set 3D em CSS, episódio a partir de `episode.json` |
| `knowledge/` | Relatórios e aprendizagens |
| `episodes/` | Episódios de teste e E008 |
| `codigo/`, `sons/`, `docs/` | Scripts antigos, biblioteca de sons (licenças em CSV) e documentação |

## Fluxo
`pce produce` → `pce export` (gera `episode.json`) → `npx remotion render Episode` → `pce score-video`.

## Testes
`cd motor && pip install soundfile numpy scipy pytest && python -m pytest pce/tests`
(42 passam; 5 precisam dos áudios do T0002, do piloto S05 e do E008 e da biblioteca de sons.)

Nada é publicado sem OK do João, por vídeo e por plataforma.

## Motor antigo (`codigo/`)
Pipeline
1. `python3 anim2.py <ini> <fim>` → PNGs (SVG → rsvg-convert) em `frames2/`
2. `python3 sfx2.py` → `sfx2.wav`
3. `ffmpeg -framerate 30 -i frames2/f%04d.png -i sfx2.wav -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -af loudnorm=I=-14:TP=-1.5 -shortest out.mp4`

Vozes
`codigo/gerar_vozes.py` usa o Kokoro-82M (Apache 2.0) via `kokoro-onnx` e precisa de `kokoro-v1.0.onnx` e `voices-v1.0.bin` (releases de thewh1teagle/kokoro-onnx).

Nada é publicado sem o OK explícito do João, por vídeo e por plataforma.
