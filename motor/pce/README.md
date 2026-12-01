# Palitoons Cinematic Engine (PCE)

Motor de Shorts orientado para a **retenção**, construído sobre o motor 2D aprovado (`codigo/rig.py` + `codigo/rig_plus.py`).

- **Diretrizes permanentes: [`DIRETRIZES.md`](DIRETRIZES.md)** (ler primeiro)
- Arquitetura: [`architecture.md`](architecture.md)
- Versões: [`versoes/`](versoes/) (apresentação antes de cada versão)
- Roadmap: [`ROADMAP.md`](ROADMAP.md)
- Fase 0: [`FASE0_inventario.md`](FASE0_inventario.md)
- Fase 1: [`RELATORIO_S03_S05_S06.md`](RELATORIO_S03_S05_S06.md) (benchmark S06 + padrões de retenção)

## Requisitos
Python 3.11+, `numpy`, `Pillow`, `soundfile`, `rsvg-convert` (librsvg), `ffmpeg`, fontes Poppins / Archivo Black / DejaVu Sans Mono.
Para gerar vozes (modo `so_audio` dos scripts): `kokoro-onnx` + `kokoro-v1.0.onnx` + `voices-v1.0.bin` e o Rhubarb 1.14.0.

## Comandos (correr dentro de `PALITOS/motor`)
```bash
# 1) vozes + timeline de um episódio antigo (na pasta com os modelos Kokoro)
python3 ../codigo/short06_views.py /caminho/S06 so_audio

# 2) render com o PCE (paralelo) → PNGs e/ou MP4
python -m pce legacy-render short06_views.py /caminho/S06 --png /caminho/S06_pce --workers 2
python -m pce legacy-render short06_views.py /caminho/S06 --mp4 S06.mp4 --audio /caminho/S06/master.wav

# 3) teste golden (fotograma a fotograma)
python -m pce golden /caminho/S06/frames /caminho/S06_pce

# 4) métricas de retenção (lógicas + píxeis)
python -m pce analyze short06_views.py /caminho/S06 --png /caminho/S06_pce --json S06_metricas.json

# episódio novo em YAML (áudio + MP4 + métricas + notas num só comando)
# ordem: áudio → veto do Story Director → Retention Director → Framing Guard → render → métricas → notas
python -m pce produce ../episodes/T0001_teste_motor.yaml --out out/T0001
#   --no-retention   desliga o Retention Director (só para comparações A/B)
#   correções decididas ficam em out/T0001/retention.json

# aprendizagem contínua: notas + Audience + Early Exit → base de conhecimento; relatório dos vencedores
python -m pce learn S0003 S0005 S0006
python -m pce winners          # → knowledge/WINNERS_REPORT.md

# dados REAIS das plataformas (o que não se sabe, não se põe) + Correlation Report
python -m pce platform S0006 youtube --date 2026-11-24 --views 1234 --pct-viewed 71 --likes 40 --comments 5
python -m pce correlation      # → knowledge/CORRELATION_REPORT.md

# testes
python -m pytest -q pce/tests
```

## Regras
Todas as regras do canal estão em `rules.py`. Nenhum módulo escreve limites próprios.
Nada no PCE publica vídeos: a publicação continua a exigir o OK do João, por vídeo e por plataforma.
