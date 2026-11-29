# Palitoons Cinematic Engine — Remotion (v2.0-R)

```bash
# 1) cérebro (Python): vozes, emoções, som, ritmo → episode.json + master.wav
cd motor && python -m pce export ../episodes/E008_gus_silent_anywhere.yaml --work out/E008
# 2) corpo (Remotion): pré-visualizar e fazer render
cd ../remotion && npm i && npx remotion studio            # pré-visualização (composição "Episode")
npx remotion render Episode out/E008.mp4 --props='{"id":"E008"}'
# 3) notas e regras no vídeo final
cd ../motor && python -m pce score-video ../episodes/E008_gus_silent_anywhere.yaml ../remotion/out/E008.mp4 --work out/E008
```
Pastas: `src/pce/camera.ts` (10 câmaras + guarda) · `lighting.ts` (7 luzes) · `Set3D.tsx` (set 3D, método do pintor) ·
`Characters.tsx` (personagens, sombras, acentos) · `scenes/` (cenários de 7 camadas) · `library/` (100 cenários, 158 poses).
