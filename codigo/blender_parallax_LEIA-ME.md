# Parallax 2.5D no Blender (Palitoons)

Os desenhos continuam 2D (rig.py + rig_plus.py, regra "sem 3D"). O Blender só coloca as camadas PNG em profundidade, move a câmara, faz o zoom e acrescenta desfoque e neblina.

## Ficheiros
- `blender_parallax.py`: importa as camadas PNG, cria o parallax, a câmara, o zoom e a profundidade, e renderiza em 1080x1920.
- `exportar_camadas_s07.py`: exemplo de como passar um episódio para camadas (parede, chão, personagens em sequência, frente).
- `cena_s07.json`: configuração de exemplo.

## Como usar no PC (Blender 5.3)
1. Exportar as camadas (na cloud ou no PC, com o rig): `python3 exportar_camadas_s07.py <pasta_s07> camadas 5.0 9.0`
2. Testar rápido, a 50% da resolução: `blender -b -P blender_parallax.py -- --config cena_s07.json --preview`
3. Render final, 1080x1920: `blender -b -P blender_parallax.py -- --config cena_s07.json`
4. Só gerar o `.blend` para abrir e mexer à mão: `... -- --config cena_s07.json --so-blend`

## Regras já incluídas
- **Zoom limitado a 5%.** Para passar o limite é preciso `--sem-limite`.
- **Avisos de cortes:**
  - Se o movimento da câmara deixar ver a borda de uma camada de fundo, o script avisa e estica a camada.
  - Se um desenho de uma camada da frente sair do quadro, o script avisa.
- **Cores iguais às do PNG:** usa a transformação de vista "Standard" e material de emissão, sem luzes.
- **O desfoque segue a câmara.** O foco fica sempre na camada indicada (normalmente "personagens").

## Profundidade (valor `prof`, em metros até à câmara)
Valores de exemplo:

| Camada | `prof` |
|---|---|
| parede | 9 |
| chão | 7,2 |
| personagens (foco) | 6 |
| frente | 3,6 |

Quanto maior a diferença entre camadas, mais forte fica o parallax.

## Motor
- **EEVEE** (por defeito): rápido na placa Intel UHD.
- **CYCLES**: CPU, mais lento.
