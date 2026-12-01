# PCE — Fase 0: inventário do motor 2D atual

> 24/11/2026 · Lido: GitHub `henriques-code/Palitos` @ `313bb71` (clone cloud)
> Ficheiros lidos: `rig.py`, `rig_plus.py`, `premium.py`, `cenarios.py`, `short06_views.py`, `short07_laugh.py` (início), `short05_v3.py` (estrutura), `masterizar.py`, `gerar_vozes.py`, `transcrever.py`, `blender_parallax_LEIA-ME.md`, `cena_s07.json`, `exportar_camadas_s07.py` (início), `docs/06_Regras_Realizacao_Enquadramento.md`, `sons/LEIA-ME.md`, `sons/sons_licencas.csv`.
> Medições feitas no workspace cloud (2 núcleos de CPU).

---

## 1. Como o motor funciona hoje (resumo)

```
episódio = 1 script Python monolítico (short06_views.py ≈ 530 linhas)
  ├─ SEGS: falas e pausas (texto EN/PT, duração)
  ├─ so_audio: Kokoro → MP3 por fala → Rhubarb (visemas) → timeline.json
  │            SFX colocados à mão por segmento → mix.wav
  ├─ agenda(): expressão + braços por personagem ao longo do tempo (escrito à mão)
  ├─ cenário desenhado DENTRO do script (studio_bg, classroom_bg, room_bg…)
  ├─ frame(f): constrói um SVG inteiro (cenário + 3 bonecos + legendas + etiquetas)
  │            câmara = recorte por viewBox (zoom 1,00–1,05, tremor)
  ├─ render: 1 SVG → rsvg-convert → 1 PNG, fotograma a fotograma, num só processo
  └─ final: ffmpeg (cadeia de áudio própria) → MP4 + legendas .srt
```

**O que funciona muito bem e TEM de ser preservado:**
- O **desenho** das 7 personagens (rig + "toque"): traço variável, luz e sombra, mãos com dedos e cores aprovadas. É vetorial (SVG), por isso fica nítido em qualquer escala.
- O lip sync com Rhubarb + 9 bocas de visemas (A–H, X).
- A regra de zoom ≤ 5% já está no código (`camera()` corta o zoom a 1,05).
- A biblioteca de sons com licenças registadas (419 linhas no CSV).
- Os modos `still`, `storyboard`, `animatic`, `frames` e `final`, que já correspondem às portas P1–P3.

---

## 2. Capacidades medidas

| Área | O que existe (contado no código) |
|---|---|
| **Personagens** | 7 (`matchy`, `olive`, `grandpa`, `gus`, `stickbot`, `lagzilla`, `lexi`) |
| **Expressões** | **21**: `neutral, happy, laugh, angry, sad, surprised, scared, embarrassed, suspicious, sick` (rig) + `fakecalm, pop, deadpan, smug, crying, sleepy, determined, disgusted, love, shocked, pout` (rig_plus) |
| **Parâmetros de rosto** | abertura do olho, pálpebra, posição e escala da pupila, sobrancelhas (interior/exterior), assimetria, olhos fechados "felizes", ~16 bocas, acentos (`blush`, `blush_big`, `sweat`, `tear`, `tears_joy`, `vein`, `green`, `hearts`, `shake`) |
| **Braços** | 22 posições (`down, hip, hips, front, belly, selfie, cane, talk, wave, point, shrug, facepalm, fist_up, cross, write, clench, nose, think, both_up, run_f, run_b, hold`) + mistura entre posições (`arms_mix`) |
| **Pernas** | `stand, stand_k, jump, sit_front, crouch, kick` + ciclo de andar (`walk_legs`) |
| **Vistas** | `rig.py`/`rig_plus.py`: só de frente. **Correção (Fase 1): o `rig2.py` (usado no S03) já tem vistas de lado e de costas**, deitado, sentado de lado, a andar e a correr, mas não está integrado com o `rig_plus` |
| **Piscar de olhos** | Existe (`blink=True`), mas com período fixo de 3,6 s por personagem |
| **Respiração** | Um *bob* vertical de ±3 px em seno (`actor3`) |
| **Eye tracking** | A pupila tem deslocação (`pup`), mas é fixa por expressão. Não há alvo de olhar |
| **Cenários** | `cenarios.py`: 6 (`supermercado, cozinha, sala, escola, escritorio, rua`) com dia/noite e parallax por `dx` (fatores 0,3 / 1,0 / 1,3). Os episódios S05, S06 e S07 desenham **cenários próprios dentro do script** (`classroom_bg`, `studio_bg`, `room_bg`) |
| **Câmara** | Recorte por `viewBox`: zoom 1,00–1,05 + tremor. Sem rotação. Sem parallax nos cenários próprios dos episódios |
| **Render** | ~**250 ms por fotograma** só no `rsvg-convert` (cenário + 3 bonecos, 1080×1920). 20 s = 600 fotogramas ≈ **2,5 min** de rasterização num só processo, sem cache |
| **Áudio** | SFX colocados à mão com tempos em segundos por episódio; ruído de sala; master feito por uma cadeia de filtros dentro do script |

---

## 3. Lacunas e problemas encontrados

| # | Lacuna | Gravidade | Impacto no PCE |
|---|---|---|---|
| **G1** | ~~Só existe vista de frente~~ → **corrigido na Fase 1:** o `rig2.py` tem vistas de lado e de costas, mas foi feito antes do "toque" (`rig_plus`) e não está integrado com ele | 🟠 Média | Integrar e testar `rig2` + `rig_plus` e mostrar uma folha de vistas → "OK vistas". Não é preciso desenhar do zero |
| **G2** | **21 expressões, não 52.** Mapeando as 52: **18 já existem**, **26 fazem-se só com parâmetros existentes** e **8 precisam de desenho pequeno novo** (olhos em estrela, olhos em espiral, piscar de **um** olho, boca de queixo caído, acentos "?", "!", estrelas de tontura, "mind blown") | 🟠 Média | A biblioteca de 52 sai em 2 fases: primeiro as de parâmetros, depois as 8 com folha de aprovação |
| **G3** | O lip sync (visemas) está **copiado dentro de cada episódio**, não no rig | 🟠 Média | Passa para o `lipsync_adapter`, com uma única versão |
| **G4** | **Estado global partilhado:** o `rig_plus` e cada episódio alteram o `rig` em tempo de execução (`rig.ARMS.update`, `rig._mouth = …`, `rig.LEGS["sit"]`). O `arms_mix` cria chaves novas no dicionário a cada mistura | 🔴 Alta | Impede usar vários processos de forma segura e torna os episódios dependentes uns dos outros. O `rig_adapter` tem de isolar isto |
| **G5** | **O cenário é redesenhado em cada fotograma**, e não há render paralelo | 🟠 Média | Cache das camadas estáticas + 2 processos ≈ **3–4× mais rápido** (estimativa a confirmar na Fase 1) |
| **G6** | A câmara é um recorte de `viewBox`: não roda, e nos cenários dos episódios não há parallax | 🟠 Média | O Dutch e o Orbit precisam do novo compositor por camadas |
| **G7** | **Cenários espalhados:** 6 em `cenarios.py` + 3 dentro de episódios. Há duas "escolas" diferentes (`cenarios.escola` e `short05_v3.classroom_bg`). Faltam **hospital, prisão, floresta e laboratório**. A "cidade" ≈ `rua` | 🟠 Média | Consolidar tudo em `library/environments/` com o estado de aprovação |
| **G8** | **Alvo de loudness contraditório:** −12 LUFS (`masterizar.py`, doc 06 §8) vs −14 LUFS (`README.md`, `sons/LEIA-ME.md`, `loudnorm` por voz em `gerar_vozes.py`). O S06 usou uma cadeia própria (−11,39 LUFS) | 🟠 Média | Fica uma única fonte: o `rules.py` com **−12 LUFS / ≤ −1,0 dBTP** (doc 06, regra em vigor). Os documentos com −14 ficam por corrigir |
| **G9** | SFX à mão, sem verificação de sobreposições nem do limite "1 efeito a cada ~2 s" (doc 06 §8) | 🟠 Média | Sound Director com eventos + auditoria |
| **G10** | **Lexi (óculos escuros) e StickBot (visor) não têm pupilas visíveis** | 🟡 Baixa | Eye tracking dessas duas = rodar a cabeça + mover os olhos do visor (StickBot). Precisa de um toque pequeno no visor |
| **G11** | Piscar de olhos com período fixo (mecânico) | 🟡 Baixa | Life Director com intervalos aleatórios com semente |
| **G12** | Dependência de fontes (`Poppins`, `Archivo Black`, `DejaVu Sans Mono`) não documentada | 🟡 Baixa | Verificar no PC; o `pce check` confirma que estão instaladas |
| **G13** | **Commit de hoje (16:51 UTC) "Parallax 2.5D no Blender"** (`blender_parallax.py`, `exportar_camadas_s07.py`, `cena_s07.json`) | 🔴 Decisão | Contradiz a opção A ("motor 2D, sem Blender"). Ver secção 4 |
| **G14** | Zonas seguras com 2 definições: doc 06 (60 px nas laterais, nada abaixo de y ≈ 1600, nada por baixo da legenda) e o handoff (x > 940 e y > 1600 livres) | 🟡 Baixa | O `rules.py` junta as duas: margem de 60 px, faixa direita x > 940 sem rostos nem texto (botões da app), y > 1600 livre, zona da legenda reservada |
| **G15** | Legendas e etiquetas de nome são desenhadas **dentro** do fotograma, no topo (y ≈ 110–330) | 🟡 Baixa | O Framing Guard reserva essa zona para rostos e adereços-chave |
| **G16** | **S07 "If you laugh, Matchy explodes" já tem script** (`short07_laugh.py`, 550 linhas), sem metadados nem registo no handoff | ℹ️ Info | Confirmar o estado do S07 com o João |

---

## 4. Decisão pendente: o Blender 2.5D (G13)

Hoje às 16:51 UTC entrou no repositório um pipeline de parallax 2.5D no Blender. Faz parte do que o PCE vai fazer (parallax, zoom ≤ 5%, desfoque), mas:
- **contradiz a opção A** que escolheste hoje (motor 2D atual, sem Blender);
- obriga a passar o episódio para PNGs e a renderizar no Blender (mais um programa, Eevee na Intel UHD);
- duplica o trabalho: o compositor do PCE faz o mesmo parallax em Python, no mesmo pipeline.

**Conselho:** congelar o pipeline Blender como **experimental** (não apagar). O PCE fica 100% Python. Se no futuro o compositor 2D não chegar, o Blender pode entrar como um "Render Engine alternativo" que se pluga no mesmo contrato (secção 21 da arquitetura). → Precisa do teu OK.

---

## 5. Consequências para a arquitetura (aplicadas na v1.1)

1. **O render continua a ser SVG + rsvg-convert.** É o que dá o traço aprovado. Não se reescreve o desenho em numpy ou Pillow. O compositor passa a ser **híbrido**:
   - **camadas estáticas** (céu, fundo, meio, adereços por estado, frente) → SVG rasterizado **uma vez** a 1,1× (sobreamostragem para o zoom de 5% não perder nitidez) → cache PNG → transformação de câmara em numpy/Pillow (parallax, zoom, rotação);
   - **camada de personagens** → SVG por fotograma, já com a transformação de câmara aplicada **no próprio SVG** (fica vetorial e nítida) → rsvg;
   - FX, luz e grading → numpy por cima.
2. **O `rig_adapter` isola o estado global** (G4): carrega `rig` + `rig_plus` uma vez por processo, regista as poses extra dos episódios num espaço próprio e nunca altera `rig.*` durante o render.
3. **Episódios deixam de ser scripts Python.** O S08 em diante é **só YAML**. O que hoje é código à medida (contador de views no monitor, telemóvel a cair, confettis) passa a ser **widgets e gags reutilizáveis** (`library/widgets/`).
4. **Expressões:** a biblioteca nasce com **44 das 52** (18 existentes + 26 de parâmetros) e chega às 52 quando forem aprovadas as 8 com desenho novo.
5. **Vistas 3/4, perfil e costas** ficam como um "toque" com folha de aprovação ("OK vistas"). Até lá, o Orbit simulado usa só o parallax, sem rodar a personagem.
6. **Loudness única:** −12 LUFS / ≤ −1,0 dBTP no `rules.py`.

---

## 6. Expressões: mapa das 52 contra o rig atual

| Estado | Expressões |
|---|---|
| ✅ **Já existem (18)** | `happy`, `laughing` (=`laugh`), `smug`, `sad`, `crying`, `sulking` (=`pout`), `angry`, `surprised`, `shocked`, `scared`, `cringe` (≈`disgusted`/`grimace`), `disgusted`, `deadpan`, `suspicious`, `embarrassed`, `sleepy`, `determined`, `awkward_smile` (=`fakecalm`) |
| 🔧 **Só parâmetros (26)** | `joyful`, `giggle`, `proud`, `excited`, `sobbing`, `disappointed`, `defeated`, `annoyed`, `furious`, `grumpy`, `frustrated`, `gasp`, `double_take` (tempo), `terrified`, `nervous`, `panicked`, `unimpressed`, `eye_roll`, `side_eye`, `thinking`, `scheming`, `curious`, `blushing`, `guilty`, `innocent`, `bored` |
| 🎨 **Desenho novo + aprovação (8)** | `starstruck` (olhos em estrela), `dizzy` (espiral), `wink_smirk` (um olho fechado), `jaw_drop` (boca nova), `confused` (acento "?"), `realization` (acento "!"), `mind_blown` (FX), `rage_explode` (FX + chama no máximo no Matchy) |
| ➕ **Extras já aprovados** | `neutral`, `love`, `pop`, `sick` (ficam na biblioteca fora das 52) |

*Total: 18 + 26 + 8 = 52 IDs, mais 4 extras já aprovados. As 21 expressões do rig continuam todas disponíveis.*
