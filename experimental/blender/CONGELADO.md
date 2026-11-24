# ❄️ Congelado: experiências com Blender / 3D

**Decisão do João (24/11/2026):** "Congelar Blender como experimental."

O canal usa o **motor 2D original melhorado** (regra 26: `rig.py` + `rig_plus.py`, sem 3D). Desde a arquitetura v1.1, o parallax, o zoom ≤ 5% e o desfoque são feitos pelo **Palitoons Cinematic Engine** (`motor/pce/`), em Python.

Estes ficheiros ficam guardados aqui, **sem uso em produção**:

| Ficheiro | O que é |
|---|---|
| `blender_parallax.py` + `blender_parallax_LEIA-ME.md` + `cena_s07.json` | Parallax 2.5D no Blender (commit `313bb71`, 24/11) |
| `exportar_camadas_s07.py` | Exporta o S07 em camadas PNG para o Blender |
| `blender_piloto_gus.py`, `palitoons3d.py`, `palitoons3d_v2.py` | Pilotos 3D (rejeitados a 23/11) |

**Para voltar a usar:** precisa de um OK explícito do João. Se for aprovado, entra no PCE como `RenderBackend` alternativo (arquitetura, secção 21.5), sem duplicar o pipeline.

## Critérios de reavaliação (diretriz 14, 24/11/2026)
Só se reavalia quando as três condições se juntarem:
1. **Dados suficientes:** o WINNERS REPORT mostrar que o limite do canal é visual, e não de história.
2. **Necessidade real:** algo que o motor 2D não consiga fazer.
3. **Hardware:** um PC que o justifique (o atual tem uma Intel UHD integrada).
