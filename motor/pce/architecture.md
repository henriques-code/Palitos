# PALITOONS CINEMATIC ENGINE (PCE) — Arquitetura v1.0

> Documento de arquitetura · 24/11/2026 · Estado: **v1.0 aprovada ("OK arquitetura") · v1.1 aprovada ("OK v1.1") · v1.2 = Story Director + Audience Director + 4 scores de narrativa + retenção acima do visual · v1.3 = diretrizes permanentes, duas frentes, Growth Director, aprendizagem contínua, Early Exit Detector · v1.4 = 3 indicadores, vida obrigatória, proteção contra cortes, Correlation Report, Universe Director planeado (24/11)**
> Inventário do motor atual: [`FASE0_inventario.md`](FASE0_inventario.md)
> Base: motor 2D atual (`rig.py` + `rig_plus.py`, "OK toque" de 23/11). **Sem 3D, sem Blender, sem Grease Pencil** (regra 26).
> Formato de saída: 1080×1920, **30 fps**, H.264, 15–22 s.

---

## 0. Resumo executivo

> **Diretrizes permanentes (24/11/2026) — ler primeiro: [`DIRETRIZES.md`](DIRETRIZES.md).** O motor existe para maximizar **retenção e crescimento**, não a qualidade técnica; a retenção vence qualquer conflito; o **Story Director manda sobre os departamentos visuais**; o motor evolui em **duas frentes paralelas (Aprendizagem + Produção)** e nenhuma fase pode atrasar a produção de episódios.

O PCE é um **estúdio de animação dentro de um programa**. Cada "departamento" de um estúdio profissional é um **Director**: um módulo Python independente que recebe o guião estruturado do episódio, toma decisões e escreve-as numa **linha temporal comum**. No fim, um único **Render Engine** desenha os fotogramas e um **Sound Director** monta o áudio sincronizado ao fotograma.

| Departamento de estúdio | Módulo PCE | O que decide |
|---|---|---|
| Realizador / produtor | `episode_builder.py` | Lê o guião e coordena todos os Directors pela ordem certa |
| Editor de guião (estrutura) | `story_director.py` | Papel de cada beat, loops abertos, punchlines, escalada, payoff (secção 28) |
| Espetador de teste | `audience_director.py` | Curva de atenção prevista, pontos de swipe, testes sem som/leitura/inglês simples (secção 29) |
| Diretor de fotografia (câmara) | `camera_director.py` | Planos, enquadramento, movimentos, parallax, Dutch, Orbit simulado |
| Diretor de fotografia (luz) | `lighting_director.py` | Ambiente de luz por cena (Comedy, Drama, Mystery, Night, Action) |
| Departamento de arte | `environment_director.py` | Cenário, camadas de parallax, adereços, dia/noite |
| Animador de personagens | `emotion_director.py` + `life_director.py` | Expressões (52), piscar de olhos, respiração, olhar, micro-movimentos |
| Efeitos visuais | `fx_director.py` | Poeira, fumo, chuva, partículas, luzes, impactos |
| Montador / analista de retenção | `retention_director.py` | Garante que nada fica parado mais de 2 s e que há sempre mudança visual |
| Sonoplasta | `sound_director.py` | Um SFX por ação, sincronizado ao fotograma, sem sobreposições |
| Supervisor de continuidade | `framing_guard.py` | Faz cumprir as regras: nada cortado, zoom ≤ 5%, corpo inteiro, zonas seguras |
| Pós-produção / QC | `render_engine.py` + `qc/` | Render, master, versão "envio", controlo de qualidade automático |

**O PCE é um motor de RETENÇÃO, não só de animação.** Cada decisão de cada departamento é avaliada por uma pergunta: *"isto mantém o espetador a ver?"*. A animação bonita que não segura o olhar é custo; a que segura é investimento.

**Ordem de prioridade nas decisões (quando dois objetivos chocam):**

| Prioridade | Critério | Exemplo de desempate |
|---|---|---|
| 0 · **Portões** (não negociáveis) | Regras do João + consistência das personagens (Bíblia, vozes, modelo) | Um plano mais "retentivo" que corta um boneco é rejeitado, sempre |
| 1 | **Retenção** (Hook, Curiosity, Retention, Payoff, Rewatch — secção 27) | Entre dois planos válidos, ganha o que sobe o PRI; uma melhoria visual que baixe a retenção é rejeitada |
| 2 | **Velocidade de produção** | Entre dois efeitos com retenção parecida, ganha o mais barato de renderizar |
| 3 | **Reutilização de assets** | Entre um cenário novo e um aprovado que serve, ganha o aprovado |
| 4 | **Consistência visual** (estilo, acabamento) | Polimento extra só se não atrasar nem baixar a retenção |

Cada Director regista **porque** tomou cada decisão (`decisions.jsonl`, secção 21.4), para que se possa auditar e melhorar.

**Princípios que mandam em tudo:**
1. **As regras do João são código, não conselhos.** Todas as regras fixas (duração, zoom, enquadramento, som, elenco) vivem num único ficheiro, `rules.py`. Nenhum Director as consegue ultrapassar.
2. **Reutilização total.** Personagens, cenários, expressões, sons e predefinições de luz e câmara são **assets com ID, versão e estado de aprovação**. Só entra num episódio o que estiver aprovado.
3. **Determinismo.** O mesmo guião com a mesma semente (`seed`) produz sempre o mesmo vídeo, fotograma a fotograma. Assim é possível corrigir um detalhe sem que o resto mude.
4. **Departamentos independentes e substituíveis.** Cada Director cumpre um contrato (entradas, saídas, versão) e só comunica pela linha temporal e pelo barramento de eventos. Trocar um Director é mudar uma linha de configuração (secção 21).
5. **Medir tudo, com a retenção primeiro.** Nota principal: **PCE Retention Index (PRI)** = Hook + Curiosity + Retention + Payoff + Rewatch. A Quality é só portão e a Emotion apoia (secções 22, 23, 27 e 30).
6. **Feito para 1000+ episódios** e para **agentes** (Story, Thumbnail, Voice, Scene Director, Publishing) que se ligam pelos mesmos contratos (secções 24–25).

---

## 1. Contexto e restrições

### 1.1 Regras do canal que o motor tem de impor (fonte: handoff #10)

| # regra | Regra | Como o PCE a impõe |
|---|---|---|
| 2, 3 | Personagens e vozes iguais à Bíblia v1 | `rig_adapter` só carrega rigs aprovados e a voz fica fixa por personagem (o mapa Kokoro é só de leitura) |
| 4 | Duração 15–22 s | O `episode_builder` recusa a montagem e o QC falha fora deste intervalo |
| 5 | Gancho no 1.º segundo e remate forte | `retention_director`: o fotograma 0 tem de mostrar um rosto e um conflito, e o *payoff* fica nos últimos 3 s |
| 7 | CTA no final | Beat `cta` obrigatório no guião |
| 14, 20 | Só vozes gratuitas e SFX em código ou CC0 com licença registada | O `sound_director` só aceita sons presentes em `sons_licencas.csv` |
| 22 | Sem personagens novas | O elenco fica limitado aos 7 IDs aprovados |
| 25 | Corpo inteiro (~25–30% da altura), nada cortado, zoom ≤ 5% | `framing_guard` (secção 6) |
| 26 | 2D original melhorado, sem 3D | O motor é 100% 2D (numpy/Pillow) |
| 30 | Várias poses, movimento, cenários aprovados reutilizáveis | `life_director`, `environment_director` e o registo de assets |
| 31 | Um som por ação e música opcional baixa | `sound_director` (secção 13) |
| Decisão | Zonas seguras x > 940 e y > 1600 livres | `framing_guard` (UI das plataformas) |

### 1.2 Restrições técnicas
- **Sem GPU dedicada** (Intel UHD). O motor corre **só em CPU**: Python 3, numpy, Pillow e ffmpeg. Não usa OpenGL nem CUDA.
- Corre de igual forma no **workspace cloud** (onde já estão o Kokoro e o Rhubarb) e no **PC Windows** (pasta `C:\Users\Joaop\PALITOS`).
- **30 fps** por omissão, porque é o padrão atual e o QC do S06 foi feito a 30. O motor aceita 60 fps por configuração, mas isso **duplica o tempo de render** e não é recomendado.

### 1.3 O que a Fase 0 confirmou (detalhe em `FASE0_inventario.md`)
- **Desenho:** o rig gera **SVG** (strings) e o render é `rsvg-convert` fotograma a fotograma (~250 ms/fotograma, 1 processo, sem cache).
- **Rig:** 7 personagens, **21 expressões**, 22 braços, 6 pernas + ciclo de andar, vista de frente no `rig`/`rig_plus` (o `rig2.py` tem lado e costas, ainda por integrar), piscar com período fixo, lip sync Rhubarb copiado em cada episódio.
- **Estado global partilhado:** `rig_plus` e os episódios alteram o `rig` em tempo de execução → o `rig_adapter` tem de isolar isto.
- **Cenários:** 6 em `cenarios.py` (com dia/noite e parallax) + 3 desenhados dentro de episódios.
- **Episódios = scripts Python monolíticos** (~530 linhas cada, copiados do anterior) → **não escala** para 1000 episódios. O PCE passa a episódios só em YAML.
- **Loudness contraditória** no repositório (−12 vs −14 LUFS) → fonte única no `rules.py`: **−12 LUFS / ≤ −1,0 dBTP** (doc 06).
- **Blender 2.5D** entrou no repositório hoje (commit `313bb71`) → decisão pendente (secção 19).

---

## 2. Visão geral do pipeline

```mermaid
flowchart TD
    A[Guião do episódio<br/>episodes/SNN.yaml] --> B[episode_builder]
    B --> C0[0 Story Director<br/>beats · loops · punchlines]
    C0 --> C1[1 Environment Director]
    C1 --> C2[2 Blocking<br/>posições e marcas]
    C2 --> C3[3 Vozes Kokoro + Lip sync Rhubarb<br/>define a duração real]
    C3 --> C4[4 Emotion Director]
    C4 --> C5[5 Life Director<br/>piscar · respirar · olhar · micro]
    C5 --> C6[6 Camera Director]
    C6 --> G{Framing Guard}
    G -- viola --> C6
    G -- ok --> C7[7 Lighting Director]
    C7 --> C8[8 FX Director]
    C8 --> R{9 Retention Director<br/>auditoria}
    R -- buracos > 2 s --> C4
    R -- ok --> AU[9b Audience Director<br/>curva de atenção prevista]
    AU -- risco de swipe --> R
    AU -- ok --> S[10 Sound Director]
    S --> RE[11 Render Engine<br/>compositor + cache]
    RE --> M[12 Master<br/>masterizar.py]
    M --> SC[13 Métricas + Scores<br/>Quality · Retention · Emotion]
    SC --> Q{14 QC automático + portões}
    Q -- falha --> X[Relatório de erros]
    Q -- passa --> P[Porta P3<br/>aprovação do João]
```

**Ordem fixa dos passes, e porquê:**
1. **Environment** primeiro, porque tudo depende do chão, das portas e dos limites do cenário.
2. **Blocking**: onde está cada boneco em cada beat.
3. **Vozes + lip sync**: a duração real das falas define o tempo de tudo o resto.
4. **Emotion**: a expressão de cada beat.
5. **Life**: a camada automática de vida, por cima da emoção.
6. **Camera**: escolhe os planos já com as posições e emoções conhecidas.
7. **Framing Guard**: valida cada fotograma de câmara. Se houver violação, a câmara recalcula (até 3 tentativas). Se não conseguir, o episódio falha com um erro claro.
8. **Lighting** e **FX**.
9. **Retention**: audita e, se houver buracos, injeta mudanças e volta aos passes 4–8 (no máximo 2 iterações).
10. **Sound**: corre no fim, porque recolhe todos os eventos produzidos pelos outros Directors.
11–13. **Render**, **master** e **QC**.

---

## 3. Modelo de dados central

### 3.1 Unidades e coordenadas
- **Tempo:** sempre em **fotogramas inteiros** (`frame`). Os segundos só existem na entrada (guião) e na saída (relatórios). A conversão faz-se num único sítio, `core/timebase.py`: `frame = round(t * fps)`.
- **Espaço:** píxeis do **mundo**. A tela do mundo tem **1296×2304** (o fotograma 1080×1920 × 1,2). As margens extra (*bleed*) permitem zoom, Dutch angle, tremor e parallax **sem mostrar bordas vazias e sem cortar nada importante**.
  - Cálculo: Dutch 3° com zoom 1,05 precisa de (1080·cos3° + 1920·sin3°) × 1,05 ≈ **1238 px** de largura e (1920·cos3° + 1080·sin3°) × 1,05 ≈ **2073 px** de altura. Os 1296×2304 cobrem isto e ainda o parallax máximo (secção 5.3).
- **Origem:** canto superior esquerdo do mundo. Y cresce para baixo, igual ao Pillow.
- **Profundidade:** cada camada tem um `depth_factor` de parallax (secção 7).

### 3.2 A linha temporal (`core/timeline.py`)
A linha temporal é o único sítio onde os Directors escrevem. Tem **pistas** (*tracks*), cada uma com uma lista de **chaves** (*keys*) ou **clipes** com início e fim em fotogramas.

| Pista | Escrita por | Conteúdo |
|---|---|---|
| `env` | Environment | ID do cenário, variante dia/noite, estado dos adereços (porta aberta/fechada, monitor ligado) |
| `blocking.<char>` | Blocking | Posição no mundo, orientação (frente, 3/4, lado, costas), pose de corpo |
| `dialogue` | Vozes | Fala, personagem, ficheiro WAV, início e fim |
| `visemes.<char>` | Lip sync | Visemas Rhubarb (A–H, X) por fotograma |
| `emotion.<char>` | Emotion | ID da expressão, intensidade 0–1, curva de transição |
| `life.<char>` | Life | Piscar, respiração, alvo do olhar, ruído de micro-movimento |
| `camera` | Camera | Tipo de plano, centro, zoom, rotação, offset, *shake* |
| `light` | Lighting | Predefinição, parâmetros, *flicker* |
| `fx` | FX | Emissores de partículas e efeitos com camada e duração |
| `events` | Todos | Barramento de eventos (secção 3.3) |
| `sfx` | Sound | Cues sonoros finais (ficheiro, fotograma, ganho) |
| `music` | Sound | Faixa opcional, ganho e *ducking* |
| `captions` | Builder | Legendas em inglês (sistema atual) |
| `overlay` | Builder | CTA, contadores, texto no ecrã (ex.: "BE VIEWER #2 · FOLLOW") |

Regras da linha temporal:
- **Imutável depois de cada passe.** Cada Director recebe uma cópia, devolve uma nova versão e o builder guarda o histórico (`timeline_v{n}.json`). Isto permite *debug* e voltar atrás.
- **Avaliação por fotograma:** `timeline.sample(track, frame)` devolve o valor interpolado com a curva de *easing* da chave.

### 3.3 Barramento de eventos (`core/events.py`)
Os Directors não se chamam uns aos outros. Publicam **eventos** e os outros reagem. É isto que torna o sistema modular.

```
Event(frame=212, type="land", source="blocking.matchy", pos=(640,1890), strength=0.8)
```

| Evento | Publicado por | Quem reage |
|---|---|---|
| `land`, `fall`, `step` | Blocking/Life | FX (poeira), Sound (baque/passo), Camera (micro-tremor se `strength` > 0,7) |
| `door_open`, `door_slam`, `enter`, `exit` | Blocking | Sound, Lighting (luz que entra pela porta), Retention (conta como mudança) |
| `expression_change` | Emotion | Retention, Sound (só nas expressões marcadas, ex.: `double_take` → *whoosh* curto) |
| `impact`, `explode` | Blocking/FX | FX (linhas de impacto, fumo), Camera (*shake*), Sound, Lighting (clarão limitado) |
| `screen_on`, `notification` | Environment/Builder | Sound (bip/notificação), FX (brilho do ecrã) |
| `cut`, `camera_move` | Camera | Retention |
| `line_start`, `line_end` | Vozes | Life (olhar para quem fala), Sound (*ducking*), Emotion |
| `beat_start` | Builder | Todos |

---

## 4. Estrutura de pastas e módulos

### 4.1 Árvore de ficheiros (proposta)
```
PALITOS\motor\pce\
├── architecture.md                 ← este documento
├── README.md                       ← como usar (comandos)
├── pce_config.yaml                 ← resolução, fps, bleed, caminhos, modo preview/final
├── rules.py                        ← TODAS as regras fixas do canal (fonte única)
├── episode_builder.py              ← orquestrador (CLI: python -m pce build S07)
│
├── core\
│   ├── timebase.py                 ← fps, conversões s↔frame
│   ├── timeline.py                 ← pistas, chaves, interpolação, histórico
│   ├── events.py                   ← barramento de eventos
│   ├── easing.py                   ← curvas (ease in/out, back, elastic, steps)
│   ├── noise.py                    ← ruído Perlin 1D determinístico (micro-movimentos)
│   ├── rng.py                      ← aleatório com semente por episódio/personagem
│   ├── geometry.py                 ← retângulos, transformações 2D, bounding boxes
│   └── registry.py                 ← registo de assets (ID, versão, aprovação, licença)
│
├── directors\
│   ├── camera_director.py
│   ├── lighting_director.py
│   ├── environment_director.py
│   ├── emotion_director.py
│   ├── life_director.py            ← piscar, respiração, eye tracking, micro-movimentos
│   ├── retention_director.py
│   ├── fx_director.py
│   └── sound_director.py
│
├── guards\
│   └── framing_guard.py            ← enquadramento, cortes, zoom, zonas seguras
│
├── render\
│   ├── layers.py                   ← definição das 6 camadas + FX
│   ├── compositor.py               ← junta as camadas por fotograma
│   ├── lighting_ops.py             ← operações de luz em numpy (grading, máscaras)
│   ├── particles.py                ← motor de partículas 2D (numpy)
│   ├── cache.py                    ← cache de camadas estáticas
│   └── render_engine.py            ← loop de fotogramas, multiprocessos, ffmpeg
│
├── adapters\                       ← ligam o PCE ao código atual SEM o alterar
│   ├── rig_adapter.py              ← rig.py + rig_plus.py
│   ├── scenery_adapter.py          ← cenarios.py + cenarios_aprovados\
│   ├── voice_adapter.py            ← gerar_vozes.falar (Kokoro)
│   ├── lipsync_adapter.py          ← Rhubarb 1.14.0
│   └── master_adapter.py           ← masterizar.py, capa.py, transcrever.py
│
├── library\                        ← assets reutilizáveis (dados, não código)
│   ├── cameras.yaml
│   ├── lighting.yaml
│   ├── expressions.yaml            ← 52 expressões
│   ├── fx.yaml
│   ├── sfx_map.yaml                ← evento → som
│   ├── face_profiles\              ← como cada personagem desenha as expressões
│   └── environments\               ← 1 pasta por cenário (ver secção 10)
│
├── contracts\                     ← interfaces estáveis (secção 21)
│   ├── director.py                 ← classe base + DirectorSpec
│   ├── schemas\                    ← JSON Schema de episode.yaml, timeline, events, scores, agent I/O
│   └── registry.py                 ← resolve "camera: pce.directors.camera_director:CameraDirector@1"
│
├── metrics\                       ← medição (secção 22)
│   ├── logical.py                  ← métricas a partir da linha temporal
│   ├── pixel.py                    ← métricas a partir dos fotogramas
│   └── scores.py                   ← Quality / Retention / Emotion Score
│
├── agents\                        ← pontos de ligação para agentes futuros (secção 24)
│   ├── README.md
│   └── io\                         ← exemplos de entradas/saídas por agente
│
├── catalog\                       ← escala 1000+ (secção 25)
│   ├── catalog.py                  ← SQLite: episódios, assets, notas, métricas das plataformas
│   └── novelty.py                  ← evita histórias repetidas e reutilização excessiva
│
├── library\widgets\              ← gags reutilizáveis (contador de views, telemóvel a cair, confettis…)
│
├── qc\
│   ├── qc_runner.py
│   ├── retention_audit.py
│   ├── framing_audit.py
│   └── audio_audit.py
│
├── episodes\
│   └── S07.yaml                    ← guião estruturado (secção 15)
│
└── tests\
    ├── test_rules.py
    ├── test_framing_guard.py
    ├── test_timeline.py
    └── golden\                     ← fotogramas de referência para regressão visual
```

### 4.2 Correspondência com o pedido original

| Pedido original | No PCE |
|---|---|
| `camera_engine.py` | `directors/camera_director.py` + `guards/framing_guard.py` |
| `lighting_engine.py` | `directors/lighting_director.py` + `render/lighting_ops.py` |
| `character_engine.py` | `adapters/rig_adapter.py` + `directors/emotion_director.py` + `directors/life_director.py` |
| `environment_engine.py` | `directors/environment_director.py` + `adapters/scenery_adapter.py` |
| `fx_engine.py` | `directors/fx_director.py` + `render/particles.py` |
| `render_engine.py` | `render/render_engine.py` + `render/compositor.py` + `render/cache.py` |
| `episode_builder.py` | `episode_builder.py` |

### 4.3 Adaptadores: porque não reescrever o motor atual
O motor atual já produziu o S06 (QC aprovado, Score 88) e tem o "OK toque". Reescrevê-lo era arriscar o estilo aprovado. Por isso:
- O `rig_adapter` expõe uma interface **estável** ao PCE (`draw(char_id, state, canvas)`) e, por dentro, chama o `rig.py`/`rig_plus.py` exatamente como o `short06_views.py` faz hoje.
- Se um parâmetro pedido pelo PCE não existir no rig (ex.: inclinação das sobrancelhas), o adaptador **regista a lacuna** em `adapters/GAPS.md` e ignora esse parâmetro. Nunca inventa desenho novo sem aprovação.
- Teste de não regressão: o PCE tem de conseguir **reproduzir um fotograma do S06 v2** com diferença visual ≈ 0 antes de qualquer melhoria (teste *golden*).

---

## 5. Camera Director (`camera_director.py`)

### 5.1 Responsabilidade
Escolher, para cada beat, **que plano usar** e **como a câmara se move**, sempre dentro dos limites do `framing_guard`. A câmara 2D é uma transformação afim aplicada a cada camada:

```
CameraState(
  center=(x, y),        # ponto do mundo no centro do ecrã
  zoom=1.00..1.05,      # LIMITE DURO 1.05 (regra 25)
  roll_deg=-3..+3,      # Dutch angle
  offset_px=(dx, dy),   # deslocação para parallax/orbit
  shake=(amp_px, freq_hz, decay)
)
```

A posição no ecrã de cada camada é calculada com o seu fator de profundidade *f*:
`screen = R(roll) · zoom · (world − center − offset · f) + frame_center`

### 5.2 Biblioteca de planos (`library/cameras.yaml`)
**Todos os planos mostram os bonecos de corpo inteiro.** O "grande plano" de cinema não existe no Palitoons, por causa da regra 25. A sensação de proximidade faz-se com zoom ≤ 5%, desfocagem do fundo e vinheta.

| ID | Nome | Como funciona em 2D | Zoom | Roll | Uso típico |
|---|---|---|---|---|---|
| `full_body` | **Full Body** (base) | Enquadra o grupo ativo, bonecos a ~25–30% da altura | 1,00 | 0° | Plano por omissão |
| `wide` | **Establishing** | Mostra o cenário inteiro, bonecos ligeiramente mais pequenos (≥ 22%) | 1,00 | 0° | Abertura de cena, entradas |
| `hero` | **Hero Shot** | "Contrapicado" simulado: o horizonte e as camadas de fundo descem 30–60 px, o chão sobe, a personagem fica centrada, *push-in* lento de 0→3% e luz de recorte (rim) do Lighting | 1,00→1,03 | 0° | Momento de triunfo ("I'M FAMOUS!") |
| `push_focus` | **Focus Push** (substitui o closeup) | *Push-in* de 0→5% para o rosto de quem fala, com âncora calculada para não cortar ninguém + vinheta + *blur* 2–4 px nas camadas de fundo | 1,00→1,05 | 0° | Reação, revelação |
| `pov` | **POV** | Ver 5.4 | 1,00–1,02 | ±0,5° oscilante | "O que a personagem vê" |
| `top_down` | **Top Down** | Ver 5.5 | 1,00 | 0° | Insert de objeto: telemóvel, teste, monitor |
| `dutch` | **Dutch Angle 2D** | Rotação da câmara inteira, ±2° a ±3° (máx. 3°), entrada em 6–8 fotogramas com *ease-out* | 1,00–1,02 | ±3° | Tensão, algo errado, "Analyzing..." |
| `orbit_sim` | **Orbit Simulado** | Ver 5.6 | 1,00–1,02 | 0° | Revelação, momento épico, dança |
| `two_shot` | **Two Shot** | Enquadra exatamente 2 personagens com margem igual | 1,00 | 0° | Diálogo |
| `reaction_snap` | **Reaction Snap** | Corte seco para o mesmo plano com +3% de zoom e personagem centrada (não é movimento, é corte) | 1,03 | 0° | Punchline, congelar |

**Movimentos disponíveis em qualquer plano:**
- `drift`: deslocação lentíssima (4–10 px/s) que nunca deixa a câmara 100% parada (Retention).
- `push` / `pull`: zoom gradual dentro do limite de 5%.
- `pan`: até ±40 px no mundo, sobretudo para acompanhar uma entrada.
- `shake`: tremor de impacto, amplitude ≤ 8 px, 6–10 fotogramas, decaimento exponencial.
- `cut`: corte seco entre planos (conta como mudança visual).

### 5.3 Limites (em `rules.py`, impostos pelo `framing_guard`)

| Limite | Valor | Origem |
|---|---|---|
| Zoom máximo | **1,05** | Regra 25 |
| Roll máximo | **±3°** | Decisão de arquitetura (com *bleed* de 1,2) |
| Pan máximo | **±40 px** | O foreground (f = 1,3) desloca no máximo 52 px, dentro do *bleed* |
| Shake máximo | **8 px** | Evita revelar a borda |
| Velocidade de zoom | ≤ 1% por 10 fotogramas, exceto `reaction_snap` (corte) | "Zooms pequenos" |
| Altura das personagens | 25–30% de 1920 = **480–576 px** (no `wide`, mínimo 22% ≈ 422 px) | Regra 25 |

### 5.4 POV (adaptado ao 2D)
Três variantes, todas sem cortar personagens:
1. **POV de personagem → personagem:** a câmara assume o lugar de quem olha. A personagem vista **olha diretamente para a câmara** (alvo `camera` no eye tracking), aparece de corpo inteiro e há uma oscilação "de mão" de ±0,5° e ±3 px a 0,3 Hz, mais uma vinheta.
2. **POV de ecrã:** vemos o que está no telemóvel ou monitor (contador de views, chat). É um *insert* sem personagens, com moldura do ecrã visível nas bordas.
3. **POV "fourth wall":** a personagem fala para o espetador. É o mais forte para a CTA.

### 5.5 Top Down (adaptado ao 2D) ⚠️
Um verdadeiro plano de cima com os bonecos exige **uma pose nova** (vista de topo), o que mexe no desenho das personagens. Proposta:
- **v1 (agora):** `top_down` só para ***inserts* de objetos** (folha de exame, telemóvel na mesa, teclado), desenhados como planos de topo dentro do cenário. Não toca nas personagens.
- **v2 (só com "OK pose topo"):** adicionar ao rig uma vista de topo por personagem (cabeça em círculo + ombros), mantendo cores e proporções da Bíblia.

### 5.6 Orbit simulado via parallax
É a ilusão de a câmara rodar à volta da personagem:
1. A câmara faz um `pan` de −40 → +40 px em 30–45 fotogramas, com *ease-in-out*.
2. Como cada camada tem um fator de profundidade diferente (secção 7), o fundo mexe-se pouco e o foreground mexe-se muito. Isso cria a sensação de profundidade e rotação.
3. Ao mesmo tempo, o `life_director` roda a personagem pelas poses aprovadas **frente → 3/4 → lado** (ou a ordem inversa), sincronizado com o *pan*. ⚠️ **Fase 0:** o rig só tem vista de frente. Até haver "OK vistas", o Orbit usa só o parallax (passos 1, 2 e 4).
4. Zoom opcional de +2%.

### 5.7 Algoritmo de escolha do plano
Para cada beat, o Camera Director:
1. Lê a **intenção** do beat no guião (`camera: hero` ou `camera: auto`).
2. Em `auto`, aplica a tabela de decisão:

| Situação do beat | Plano escolhido |
|---|---|
| 1.º beat (gancho) | `full_body` com `push_focus` rápido nos primeiros 15 fotogramas, ou `dutch` se o gancho for tensão |
| Entrada de personagem | `wide` → corte para `full_body` |
| Diálogo entre 2 | `two_shot` com `drift` |
| Reação forte (intensidade de emoção ≥ 0,8) | `reaction_snap` ou `push_focus` |
| Triunfo, orgulho | `hero` |
| Revelação, *twist* | `orbit_sim` ou `dutch` |
| Objeto importante | `top_down` (insert) ou `pov` de ecrã |
| CTA final | `pov` "fourth wall" |

3. Calcula o **ponto de âncora** do zoom: o centro dos rostos ativos, ajustado para que nenhum boneco fique cortado.
4. Envia cada fotograma ao `framing_guard`. Se rejeitar, reduz zoom → reduz roll → recentra → muda para `full_body` (por esta ordem).
5. Publica eventos `cut` e `camera_move`.

**Regra anti-repetição:** o mesmo plano não se repete em mais de 2 beats seguidos, e cada episódio usa pelo menos 3 tipos de plano diferentes.

---

## 6. Framing Guard (`guards/framing_guard.py`)

É o **supervisor de continuidade**. Corre sobre **cada fotograma** e é bloqueante: um episódio com uma violação não chega ao render final.

### 6.1 Verificações por fotograma

| Verificação | Critério | Ação se falhar |
|---|---|---|
| Personagem inteira | A bounding box de cada personagem visível fica dentro do ecrã com margem ≥ 24 px | A câmara recalcula |
| Altura da personagem | 480–576 px (≥ 422 px no `wide`) | Ajusta a escala do blocking ou o plano |
| Cenário dentro do mundo | O retângulo visível rodado e com zoom fica 100% dentro da tela de 1296×2304 | Reduz zoom/roll |
| Adereços-chave | Portas, monitor e móveis marcados `key: true` no cenário ficam inteiros no ecrã | Recentra |
| Zonas seguras | Nenhum rosto, adereço-chave ou texto importante em x > 940 ou y > 1600 | Recentra; se impossível, erro de blocking |
| Zoom/roll | Dentro dos limites da secção 5.3 | Corta o valor ao limite e regista um aviso |
| Foreground | Elementos de foreground não tapam o rosto nem o corpo de personagens (sobreposição < 5% da caixa) | O FX/Environment move o elemento |
| Sobreposição de personagens | Duas personagens não se tapam em mais de 15% da caixa (correção 33, S06 v1) | Erro de blocking |

### 6.2 Como calcula as caixas
O `rig_adapter` devolve, para cada personagem e fotograma, a bounding box no mundo já com pose, braços e acessórios. O guard transforma-a com a `CameraState` e compara-a com o retângulo do ecrã.

### 6.3 Relatório
`out/SNN/framing_report.json`: lista de fotogramas, verificação, valor e correção aplicada. Faz parte do QC (P3).

---

## 7. Sistema de parallax multicamada

### 7.1 As 6 camadas (+ FX)

| Ordem | Camada | `depth_factor` | Conteúdo | Cache |
|---|---|---|---|---|
| 0 | **Sky** | 0,05 | Céu, gradiente, nuvens lentas | Estática (as nuvens são deslocação) |
| 1 | **Background** | 0,20 | Prédios distantes, parede do fundo, árvores longe | Estática |
| 2 | **Midground** | 0,50 | Janelas, prateleiras, quadros, móveis encostados | Estática |
| 3 | **Props** | 0,90 | Mesas, sofá, porta, monitor (com estado: aberta/fechada, ligado/desligado) | Por estado |
| 4 | **Character** | 1,00 | Personagens (rig) | Por fotograma |
| 5 | **Foreground** | 1,30 | Plantas, cantos de móveis, estores, só nas **bordas** | Estática |
| FX-back | entre 1 e 2 | 0,30 | Chuva distante, poeira de fundo | Por fotograma |
| FX-front | entre 4 e 5 | 1,00–1,15 | Poeira dos pés, fumo, faíscas, linhas de impacto | Por fotograma |

### 7.2 Regras
- O `depth_factor` aplica-se ao `offset` e ao `center` da câmara; o zoom aplica-se a todas as camadas (opcionalmente com zoom diferencial: fundo × 0,6 do zoom da câmara, para profundidade extra).
- **Desfocagem de profundidade** opcional (`push_focus`, `hero`): *blur* gaussiano de 2–4 px no Sky, Background e Midground, calculado sobre a cache e não por fotograma.
- O foreground nunca ocupa a zona central do ecrã (x 200–880). Fica só nas bordas laterais e inferior, para dar profundidade sem tapar.

---

## 8. Lighting Director (`lighting_director.py` + `render/lighting_ops.py`)

### 8.1 Como funciona a "luz" em 2D
Não há luz física. A luz é feita com **operações de imagem por camada**, em numpy (float32, 0–1):
1. **Tinta ambiente:** multiplicação por uma cor (ex.: azul na noite).
2. **Luz principal (key):** máscara radial suave com centro, raio, cor e intensidade, somada em modo *screen* ou *soft-light*.
3. **Luz de recorte (rim):** contorno claro do lado da luz principal, nas personagens (deslocação da silhueta + máscara).
4. **Sombras de contacto:** elipse escura e suave debaixo de cada personagem, ligada à posição dos pés.
5. **Emissivos:** ecrãs, candeeiros e janelas com *bloom* (brilho) leve.
6. **Grading final:** contraste, saturação, curva de tons e vinheta.

### 8.2 Bloqueio de identidade (Identity Lock)
**As personagens não podem mudar de cor.** A Olive tem de continuar a ser a Olive na noite e no mistério.
- A tinta ambiente nas camadas de personagem é limitada a **15% de mistura** (contra até 60% no cenário).
- O QC mede a cor média de cada personagem em relação à referência da Bíblia e avisa se a diferença for grande (ΔE > 12).

### 8.3 Biblioteca (`library/lighting.yaml`)

| Predefinição | Ambiente | Key | Tinta ambiente | Contraste / saturação | Vinheta | Especial |
|---|---|---|---|---|---|---|
| **Comedy** | Claro, quente, alegre | Alta, branco-quente, por cima | Neutra quente (+3% amarelo) | Contraste médio, saturação +10% | Nenhuma/leve 10% | Sombras suaves e curtas |
| **Drama** | Sério, emotivo | Lateral, mais dura | Ligeiramente fria | Contraste +20%, saturação −15% | 25% | Rim de um lado só |
| **Mystery** | Suspense, "algo não bate certo" | Baixa e pontual (candeeiro, ecrã) | Verde-azulada | Contraste alto, saturação −25% | 35% | *Flicker* lento opcional, partículas de pó na luz |
| **Night** | Noite real do cenário | Fontes práticas (candeeiros, ecrãs, lua) | Azul-noite 40–60% no cenário | Contraste médio, saturação −20% | 30% | Usa a **variante noite** do cenário (render noite aprovado) e os emissivos ligados |
| **Action** | Energia, impacto | Forte, branca, com recorte duplo | Neutra | Contraste +25%, saturação +15% | 15% | Clarões de impacto (limitados, ver 8.4), rim duplo |

**Transições:** mudar de predefinição dentro de um episódio faz uma interpolação de 8–15 fotogramas. Isso conta como **mudança visual** para o Retention.

### 8.4 Segurança fotossensível
Clarões (impacto, explosão, notificação) ficam **no máximo 3 por segundo**, sem alternância de ecrã inteiro claro/escuro, e com luminância limitada. Evita riscos de epilepsia fotossensível e penalizações das plataformas.

---

## 9. Character Life + Emotion

### 9.1 Camadas de animação de personagem (por ordem de composição)
```
pose do blocking  (andar, sentar, lado, costas — rig_plus)
  + expressão     (Emotion Director: rosto + modificador de corpo)
  + vida          (Life Director: respirar, piscar, olhar, micro)
  + lip sync      (visemas Rhubarb — prioridade máxima na boca durante a fala)
  = estado final enviado ao rig_adapter
```

### 9.2 Life Director (`life_director.py`): vida automática
Tudo corre **sem nada escrito no guião**. A semente é por personagem, para que cada uma tenha o seu ritmo.

| Sistema | Parâmetros por omissão (a 30 fps) | Variações |
|---|---|---|
| **Piscar de olhos** | Intervalo aleatório de 2,5–5,0 s; duração de 4 fotogramas (fechar 1, fechado 1, abrir 2) | 15% de duplo piscar; pisca sempre numa viragem de cabeça e logo depois de um corte; não pisca em expressões de olhos arregalados (`shocked`) nem durante um olhar fixo dramático |
| **Respiração** | Seno a 0,25 Hz; peito/ombros +1,2% na escala Y; cabeça ±2 px | Medo/cansaço: 0,6 Hz e +2%; calma/tédio: 0,18 Hz; sustém a respiração em `gasp` |
| **Eye tracking** | Alvo por ordem de prioridade: alvo do guião → quem está a falar → objeto com evento recente → câmara (POV/CTA) → olhar livre | Sacada de 2–3 fotogramas; os olhos chegam ao alvo 3 fotogramas **antes** da cabeça; pupila limitada ao contorno do olho; pequenas microssacadas a cada 1–2 s |
| **Micro-movimentos** | Ruído Perlin: inclinação da cabeça ±1,5°, deslocação do corpo ±3 px, mãos ±2 px | Troca de peso a cada 3–6 s; amplitude × 1,5 quando nervoso, × 0,5 quando congelado |
| **Antecipação / follow-through** | Antes de um movimento grande, 3–4 fotogramas no sentido contrário; no fim, 2–4 fotogramas de *overshoot* | Aplicado a saltos, viragens e entradas |

**"Congelar" (ex.: a Lexi congela no S06):** o Life Director tem um modo `freeze` que para tudo exceto **um** sinal mínimo (ex.: só um piscar lento ou só um tremor de 1 px). Assim o plano parece congelado de propósito e não "avariado", e cumpre a regra do Retention.

### 9.3 Emotion Director (`emotion_director.py`)
**Expressão = conjunto de parâmetros, não um desenho novo.** Cada expressão define:
- **Rosto:** sobrancelhas (ângulo, altura), olhos (abertura 0–1,3, tamanho da pupila, forma: normal / feliz `^^` / fechados / arregalados / semicerrados / espiral / X), boca base (sorriso, neutra, triste, aberta, onda, "o"), rubor.
- **Corpo:** ombros (subir/descer), inclinação do tronco, pose de braços (por omissão, mãos na cintura, braços no ar, mão no queixo, braços cruzados, mãos na cara), escala de salto.
- **Acento** opcional: elemento gráfico pequeno (gota de suor, veia de raiva, "?", "!", linhas de choque, estrelas de tontura, nuvem negra). Os acentos são desenhados pelo FX Director e cumprem o Framing Guard.
- **Hooks:** SFX sugerido (só para algumas) e plano de câmara sugerido.

**Transição entre expressões:** antecipação de 2 fotogramas → *overshoot* de 3 fotogramas (110% da intensidade) → assentar em 4 fotogramas. Cumpre a regra "Reações exageradas" sem saltos bruscos.

**Lip sync vs expressão:** durante a fala, a boca usa os **visemas** do Rhubarb, mas o Emotion escolhe a **família** dos visemas (feliz, neutra, zangada), para a personagem falar a sorrir ou a rosnar.

**Face profiles (`library/face_profiles/`):** cada personagem desenha o rosto à sua maneira. O perfil traduz os parâmetros genéricos para o desenho daquela personagem, sem mudar a Bíblia:

| Personagem | ID | Voz (fixa) | Nota do perfil |
|---|---|---|---|
| Matchy | `matchy` | am_fenrir | A chama da cabeça reage à emoção (intensidade da chama) se o rig já tiver chama |
| Olive | `olive` | bf_isabella | Perfil padrão |
| Grandpa Stick | `grandpa` | bm_lewis | Abertura dos olhos limitada (olhar cansado), sobrancelhas grossas se o rig as tiver |
| Gassy Gus | `gus` | am_eric | Expressões de alívio/vergonha prioritárias |
| StickBot | `stickbot` | am_echo | Rosto "digital": as expressões são mapeadas para o tipo de olhos/ecrã que a Bíblia define |
| Lagzilla | `lagzilla` | am_puck | Perfil padrão + `rage-explode` frequente |
| Lexi Likes | `lexi` | af_nova | Perfil padrão + `starstruck`, `smug` |

> ⚠️ Quaisquer parâmetros que o rig atual não suporte ficam em `GAPS.md`. Ativá-los é um "toque" nas personagens existentes e exige uma **folha de expressões** aprovada por personagem ("OK expressões <nome>"), conforme a regra 22.

### 9.4 Biblioteca de 52 expressões (`library/expressions.yaml`)

| Família | IDs (52 no total) — estado na Fase 0: 18 ✅ existem · 26 🔧 parâmetros · 8 🎨 desenho novo (ver `FASE0_inventario.md` §6) |
|---|---|
| **Alegria (8)** | `happy`, `joyful`, `laughing`, `giggle`, `proud`, `smug`, `excited`, `starstruck` |
| **Tristeza (6)** | `sad`, `crying`, `sobbing`, `disappointed`, `sulking`, `defeated` |
| **Raiva (6)** | `annoyed`, `angry`, `furious`, `grumpy`, `frustrated`, `rage_explode` |
| **Surpresa (6)** | `surprised`, `shocked`, `jaw_drop`, `gasp`, `double_take`, `mind_blown` |
| **Medo (5)** | `scared`, `terrified`, `nervous`, `panicked`, `cringe` |
| **Desdém (5)** | `disgusted`, `unimpressed`, `eye_roll`, `side_eye`, `deadpan` |
| **Pensamento (6)** | `thinking`, `confused`, `suspicious`, `scheming`, `realization`, `curious` |
| **Social / comédia (10)** | `embarrassed`, `blushing`, `awkward_smile`, `guilty`, `innocent`, `sleepy`, `bored`, `dizzy`, `determined`, `wink_smirk` |

Exemplo de definição:
```yaml
double_take:
  family: surpresa
  face: {brows: {angle: 15, height: 0.8}, eyes: {open: 1.25, pupil: 0.6, shape: wide}, mouth: o_small}
  body: {shoulders: up, lean: back_8deg, arms: default}
  timing: {pattern: [look_away 6f, look_back 4f, hold 10f]}
  accent: shock_lines
  sfx_hint: whoosh_short
  camera_hint: reaction_snap
  intensity_default: 0.9
```

---

## 10. Environment Director (`environment_director.py`)

### 10.1 Estrutura de um cenário (`library/environments/<id>/`)
```
<id>/
├── ficha.md               ← descrição, aprovação, data, onde foi usado
├── env.yaml               ← definição: camadas, adereços, âncoras, luz por omissão
├── layers/
│   ├── sky.png | sky.py   ← PNG renderizado OU função de desenho em código (cenarios.py)
│   ├── background.*
│   ├── midground.*
│   ├── props/<prop>_<estado>.*
│   └── foreground.*
├── variants/
│   ├── day/
│   └── night/
├── referencia_dia.png     ← render de aprovação
└── referencia_noite.png
```

`env.yaml` define as **âncoras**, que tornam o cenário reutilizável por qualquer episódio:
- `floor_y`: linha do chão onde assentam os pés (ex.: 1570 no S06, `FLOOR`).
- `marks`: posições nomeadas (`center`, `left_spot`, `right_spot`, `desk`, `sofa`).
- `entries`: portas e entradas com lado e direção.
- `key_props`: adereços protegidos pelo Framing Guard (porta com tamanho normal e monitor em cima de móvel, correção 34).
- `lighting_default`: predefinição de luz.
- `ambience_sfx`: som ambiente opcional (CC0 ou sintetizado).

### 10.2 Biblioteca pedida (7 ambientes)

| ID | Ambiente | Camadas principais | Adereços-chave | Luz por omissão | Estado |
|---|---|---|---|---|---|
| `cidade` | Rua de Stickville | Céu → prédios longe → montras → candeeiro/banco → passeio → poste em foreground | Banco, candeeiro, passadeira | Comedy (dia) / Night | 🔶 já existe `rua` em `cenarios.py` → adaptar ao formato de camadas e aprovar |
| `escola` | Sala de aula | Parede → quadro + janelas → secretárias → foreground: canto de mochila | Quadro, secretária do professor, relógio | Comedy | 🔶 existem **duas** (`cenarios.escola` e `classroom_bg` do S05) → escolher uma com o João |
| `escritorio` | Escritório | Parede → janela com cidade → secretárias com monitores → planta em foreground | Monitor em móvel, cadeira, bebedouro | Comedy / Drama | 🔶 já existe em `cenarios.py` → adaptar e aprovar |
| `hospital` | Quarto de hospital | Parede → janela → cama + monitor cardíaco → cortina em foreground | Cama, monitor, porta | Drama / Comedy | 🆕 (humor ligeiro, sem nada gráfico) |
| `prisao` | Cela | Parede de tijolo → janela gradeada → beliche + sanita → grades em foreground (**só nas bordas**) | Grades, porta da cela, beliche | Mystery / Night | 🆕 |
| `floresta` | Floresta | Céu → montanhas → árvores longe → árvores médias → arbustos → ramos em foreground | Tronco caído, fogueira | Comedy / Mystery / Night | 🆕 |
| `laboratorio` | Laboratório | Parede → prateleiras com frascos → bancada com tubos de ensaio → máquinas → foreground: frasco | Bancada, máquina com ecrã, porta | Mystery / Action | 🆕 (casa natural do StickBot) |
| `estudio_lexi` | Estúdio da Lexi (existente) | Já usado no S06 | Porta 220×570, monitor, sofá turquesa, cartaz #CONTENT | Comedy | ✅ aprovado; faltam render noite e registo |

**Cenários já existentes que também migram para a biblioteca (Fase 0):** `cozinha`, `sala`, `supermercado` (de `cenarios.py`) e `room_bg` do S07. Ficam disponíveis assim que forem convertidos para camadas e confirmados.

**Regra de aprovação (regra 30):** cada cenário novo passa por **render dia + render noite + teste com os bonecos de corpo inteiro** e só entra na biblioteca com "OK cenário <id>". Depois é reutilizado sem alterações.

### 10.3 Estado dos adereços
Os adereços têm estados (`door: closed|open|slammed`, `monitor: off|on|counter`), mudados por eventos na linha temporal. O render de cada estado é feito uma vez e guardado em cache.

---

## 11. Retention Director (`retention_director.py`)

### 11.1 Objetivo
Garantir a retenção máxima num Short: **o olho nunca tem tempo para fazer *swipe***.

### 11.2 Regras (em `rules.py`)

| Regra | Valor |
|---|---|
| Nenhum intervalo sem mudança visual significativa | **> 2,0 s proibido** (alvo: ≤ 1,5 s) |
| Movimento subtil permanente | Em **todos** os fotogramas há pelo menos um de: respiração, *drift* de câmara, micro-movimento, partículas |
| Gancho | Fotograma 0: pelo menos 1 rosto visível + sinal de conflito (expressão forte, fala no 1.º segundo ou ação) |
| Primeira fala ou ação | Começa antes de 0,5 s |
| Payoff | O melhor momento fica nos últimos 3 s, antes da CTA |
| CTA | Últimos 1,0–2,0 s |
| Duração | 15–22 s |

### 11.3 O que conta como "mudança visual significativa"
Cada evento tem um peso. Uma janela de 2 s precisa de somar **≥ 1,0**:

| Evento | Peso |
|---|---|
| Corte de plano | 1,0 |
| Entrada/saída de personagem | 1,0 |
| Mudança de expressão com intensidade ≥ 0,6 | 0,7 |
| Mudança de pose (virar, saltar, sentar) | 0,7 |
| Efeito FX (impacto, fumo, clarão) | 0,6 |
| Texto/overlay no ecrã a aparecer | 0,6 |
| Movimento de câmara (push, pan, dutch, orbit) | 0,5 |
| Mudança de luz | 0,5 |
| Mudança de estado de adereço (porta, monitor) | 0,5 |
| Respiração, piscar, *drift* | 0 (é o "subtil permanente", não conta como mudança) |

### 11.4 Algoritmo
1. **Auditoria lógica:** percorre a linha temporal em janelas deslizantes de 2 s (passo de 5 fotogramas) e soma os pesos.
2. **Injeção automática** onde a soma for < 1,0, por esta ordem de preferência (a primeira que encaixar sem violar regras):
   1. reação da personagem que está a ouvir (mudança de expressão);
   2. micro *push* da câmara (+2%) ou mudança para `two_shot`/`reaction_snap`;
   3. mudança de pose (troca de peso exagerada, virar a cabeça para o outro);
   4. acento FX pequeno (gota de suor, "?");
   5. só em último caso, corte para outro plano do mesmo momento.
3. Volta aos passes 4–8 para integrar as injeções (máx. 2 iterações).
4. **Auditoria de píxeis no render** (QC): calcula a diferença média absoluta entre fotogramas numa janela de 2 s. Se uma janela ficar abaixo do limiar, o QC avisa com o tempo exato.
5. Gera o **mapa de retenção** (`retention_map.png`): uma barra temporal com as mudanças marcadas, para o João ver na porta P2.

### 11.5 Curva de ritmo de referência (15–22 s)
```
0,0–1,0 s   GANCHO       conflito imediato, rosto, fala ou ação forte
1,0–4,0 s   SETUP        o pedido, a situação (ex.: "One million views. NOW!")
4,0–12 s    ESCALADA     2–3 escalões de exagero, 1 mudança a cada ≤ 1,5 s
12–17 s     TWIST/PAYOFF a revelação ("Viewers: ONE." · "It was ME.")
17–20 s     REAÇÃO+CTA   congelar/reação + CTA no ecrã/POV
```

---

## 12. FX Director (`fx_director.py` + `render/particles.py`)

### 12.1 Motor de partículas 2D
- Implementado em numpy (posição, velocidade, vida, tamanho, cor e alfa em arrays). Não há uma classe por partícula, por isso é rápido em CPU.
- Determinístico (semente por emissor).
- Desenho: pontos/círculos suaves com *sprites* pré-renderizados (cache) e mistura alfa.
- **Orçamento:** no máximo **600 partículas ativas por fotograma** no total, para manter o render rápido no portátil.
- Cada efeito escolhe a camada (FX-back ou FX-front) e respeita o Framing Guard (não tapa rostos).

### 12.2 Biblioteca (`library/fx.yaml`)

| Família | Efeitos | Gatilho típico (evento) |
|---|---|---|
| **Poeira** | `dust_step` (pequena, nos pés), `dust_land` (anel de poeira ao aterrar), `dust_fall` (nuvem ao cair), `dust_air` (pó a flutuar na luz, ambiente) | `step`, `land`, `fall`, luz Mystery |
| **Fumo** | `smoke_puff` (sopro de saída/entrada rápida), `smoke_trail` (rasto de quem foge), `smoke_burn` (fumo depois de explosão do Matchy), `smoke_comic` (nuvem de "lutas") | `exit_fast`, `explode`, `fight` |
| **Chuva** | `rain` em 3 profundidades (FX-back fina, FX-front grossa) + `splash` na linha `floor_y` + escurecimento da luz | Cena com `weather: rain` |
| **Partículas** | `sparkles` (brilhos), `confetti`, `hearts`, `stars_dizzy`, `sweat_drops`, `bubbles` | Triunfo, amor, tontura, nervosismo |
| **Luzes** | `glow` (brilho de ecrã/objeto), `flicker` (lâmpada a falhar), `bokeh` (círculos desfocados no fundo), `emergency` (luz vermelha rotativa suave) | `screen_on`, Mystery, alarme no laboratório |
| **Impactos** | `impact_lines` (linhas de velocidade/impacto), `impact_star` (estrela cómica), `impact_frame` (1–2 fotogramas de contraste alto, ≤ 3/s), `shockwave` (anel), `screen_shake` (pedido à câmara) | `impact`, `explode`, punchline |
| **Acentos de expressão** | `sweat_drop`, `anger_vein`, `question`, `exclaim`, `shock_lines`, `dark_cloud`, `blush` | Pedidos pelo Emotion Director |

### 12.3 Ligação aos outros Directors
- Cada FX publica `fx_start` para o **Retention** (conta como mudança).
- O **Sound** recebe o mesmo evento e escolhe o SFX, se houver.
- O **Lighting** recebe `impact_frame`/`explode` para o clarão limitado.

---

## 13. Sound Director (`sound_director.py`)

### 13.1 Regras impostas (regras 14, 20 e 31)
1. **Um som por ação.** Cada evento sonoro tem no máximo um SFX.
2. **Sem sobreposição de SFX:** nunca 2 SFX a tocar ao mesmo tempo. Se dois eventos caírem a menos de 120 ms um do outro, fica o de maior prioridade e o outro é eliminado ou atrasado para depois do fim do primeiro (se continuar a fazer sentido, até 4 fotogramas).
3. **A voz manda:** um SFX durante uma fala leva *ducking* de −6 dB ou passa para a pausa mais próxima.
4. **Música opcional:** desligada por omissão. Quando ligada fica entre −20 e −25 dB sob a voz, com *ducking*, e no máximo em ~metade dos episódios. O builder conta e avisa. Só música em código ou CC0.
5. **Origem dos sons:** só ficheiros listados em `sons\sons_licencas.csv` (CC0 ou sintetizados). Nunca sons em tendência do TikTok.
6. **Loudness e picos:** **−12 LUFS integrados e pico ≤ −1,0 dBTP** (doc 06 §8, `masterizar.py`). Valor único no `rules.py`; os documentos que dizem −14 ficam corrigidos.
7. **Espaçamento:** no máximo 1 efeito a cada ~2 s, exceto em sequências cómicas marcadas `comic_burst: true` (doc 06 §8).

### 13.2 Sincronização automática
- O Sound Director recolhe **todos os eventos** da linha temporal.
- Converte o evento em som através de `library/sfx_map.yaml`:
```yaml
land:          {sfx: thud_soft,  priority: 6, gain_db: -8,  sync: contact}
door_slam:     {sfx: door_slam,  priority: 8, gain_db: -6,  sync: contact}
notification:  {sfx: notif_ping, priority: 7, gain_db: -10, sync: onset}
double_take:   {sfx: whoosh_short, priority: 4, gain_db: -14, sync: anticipation, offset_frames: -2}
explode:       {sfx: boom_small, priority: 9, gain_db: -5,  sync: contact}
counter_tick:  {sfx: tick,       priority: 5, gain_db: -14, sync: onset, repeat: per_change}
```
- **Tipos de sincronização:**
  - `contact`: o pico do som coincide com o fotograma do contacto (o motor deteta o pico do WAV e desloca o início).
  - `onset`: o início do som coincide com o fotograma do evento.
  - `anticipation`: começa *N* fotogramas antes (whooshes).
- **Precisão:** ao *sample* (48 kHz). O início = `frame / fps × 48000 − peak_offset`.
- **Variação:** para sons repetidos (passos), alterna entre variantes do mesmo som e ±1 dB, para não soar a máquina.
- Saídas: `sfx_cues.json` (lista auditável) e `stems/` (voz, sfx e música separados) para o master.

### 13.3 Auditoria de áudio (QC)
- Contagem de sobreposições SFX–SFX = 0.
- Nenhum silêncio > 0,7 s (critério atual).
- Transcrição Whisper = guião (critério atual, ex.: 6/6 no S06).
- Cada SFX usado tem licença registada.

---

## 14. Render Engine (`render/`)

### 14.1 Compositor híbrido (decisão da Fase 0)
O traço aprovado vem do **SVG + rsvg-convert**. O PCE não redesenha nada em numpy; usa cada tecnologia onde é melhor:

| Camada | Como é produzida | Câmara aplicada em |
|---|---|---|
| Sky, Background, Midground, Props (por estado), Foreground | SVG do cenário → rsvg **uma vez** a **1,1×** (sobreamostragem para o zoom de 5% continuar nítido) → cache PNG RGBA | numpy/Pillow: parallax, zoom, rotação (bicúbico) |
| Personagens (+ acentos de expressão) | SVG **por fotograma**, com a transformação de câmara já dentro do SVG (`<g transform=…>`) → rsvg | No próprio SVG (fica vetorial e nítido) |
| FX (partículas, chuva, poeira) | numpy (sprites em cache) | numpy, com o `depth_factor` da camada |
| Luz e grading | numpy (máscaras e curvas, secção 8) | — |
| Legendas, etiquetas, CTA, widgets | SVG por fotograma (só quando muda; em cache entre mudanças) | Fixos no ecrã (não se mexem com a câmara) |

```
para cada fotograma f (em paralelo, blocos por núcleo):
    cam = timeline.sample("camera", f); luz = timeline.sample("light", f)
    frame = vazio
    para cada camada estática/FX por ordem de profundidade:
        img = cache.layer(camada, estado, luz)           # luz estática pré-aplicada
        frame = composite(frame, transformar(img, cam, depth_factor))
    chars = rsvg(svg_personagens(f, cam))                # vetorial, já transformado
    frame = composite(frame, lighting_ops.char_light(chars, luz))   # identity lock
    frame = lighting_ops.grading(frame, luz)             # contraste, vinheta, bloom
    frame = composite(frame, overlays(f))                # legendas, CTA, widgets
    ffmpeg_pipe.write(frame)
```

### 14.2 Desempenho (medido na Fase 0, sem GPU)
**Linha de base:** ~250 ms/fotograma só no `rsvg-convert` com cenário + 3 bonecos (2 núcleos de CPU) → 600 fotogramas ≈ 2,5 min de rasterização, sem cache nem paralelismo.

| Técnica | Ganho esperado (a confirmar no benchmark da Fase 1) |
|---|---|
| **Cache das camadas estáticas** | O rsvg por fotograma só desenha personagens + overlays (o cenário é a maior parte do SVG) |
| **Cache de luz estática** | Máscaras calculadas uma vez por predefinição |
| **Multiprocessos** (1 processo por núcleo, cada um com o seu `rig_adapter` isolado) | ~× nº de núcleos |
| **Cache por conteúdo** (hash do estado da personagem) | Fotogramas com o mesmo estado (ex.: `freeze`) não são redesenhados |
| **Modo preview** 540×960, 15 fps, sem *blur*/*bloom* | ≈ 8× menos píxeis por segundo de vídeo |
| **Pipe direto para o ffmpeg** | Sem gravar 600 PNGs em disco |

**Metas** (a medir na Fase 1, sem promessas): **preview ≤ 2 min** e **final ≤ 10 min** para um Short de 20 s, no workspace cloud e no portátil.

### 14.3 Saídas
```
out/SNN/
├── preview_SNN.mp4                ← animatic/preview (P2)
├── master/Palitoons_SNN_<titulo>.mp4   ← 1080×1920, 30 fps, H.264 alta qualidade
├── envio/envio_SNN.mp4            ← 2-pass 1250k, < 3,8 MB (limite do Chrome file_upload)
├── capa_A.png / capa_B.png        ← via capa.py
├── legendas_SNN.srt
├── stems/ (voz, sfx, musica)
├── timeline_v{n}.json
├── framing_report.json
├── retention_map.png
├── sfx_cues.json
└── qc_report.md                   ← relatório final para a porta P3
```

---

## 15. Episode Builder e formato do guião

### 15.1 Comandos
```
python -m pce new S07 --from-radar virais-2026-11-24.md#1   ← cria o esqueleto do guião
python -m pce check S07          ← valida o guião (elenco, duração estimada, assets aprovados)
python -m pce preview S07        ← porta P2: storyboard + animatic + retention_map
python -m pce build S07          ← porta P3: master + envio + capa + QC
python -m pce qc S07             ← só o QC
```
**Bloqueios:** `build` exige o ficheiro `episodes/S07.approval` com "OK MOTOR S07" (regra 23). Nenhum comando publica nada (regra 10).

### 15.2 Formato do guião (`episodes/SNN.yaml`)
```yaml
id: S06
title_options: ["StickBot got me 1M views 📈", "...", "..."]
seed: 606
fps: 30
environment: estudio_lexi
variant: day
lighting: comedy
music: none
cast: [lexi, stickbot, olive]

beats:
  - id: hook
    camera: auto
    actions:
      - {char: lexi, at: center, pose: front, emotion: excited, intensity: 0.9}
      - {char: stickbot, at: desk, pose: three_quarter, emotion: neutral}
    lines:
      - {char: lexi, text: "StickBot! One million views. NOW!"}

  - id: setup
    lines:
      - {char: stickbot, text: "Command accepted.", emotion: deadpan}
    events:
      - {type: screen_on, prop: monitor}
      - {type: counter, prop: monitor, from: 3, to: 1000000, duration: 1.2s}

  - id: triumph
    camera: hero
    lighting: action
    lines:
      - {char: lexi, text: "I'M FAMOUS!", emotion: starstruck}
    fx: [confetti]

  - id: twist
    actions:
      - {char: olive, enter: door, emotion: unimpressed}
    lines:
      - {char: olive, text: "Cool. Who watched it?"}
      - {char: stickbot, text: "Analyzing... Viewers: ONE.", camera: dutch}
      - {char: stickbot, text: "It was ME."}

  - id: payoff
    actions:
      - {char: lexi, emotion: shocked, mode: freeze}
    camera: reaction_snap

  - id: cta
    overlay: {text: "BE VIEWER #2 · FOLLOW", on: monitor}
```
O builder converte segundos em fotogramas, obtém as durações reais das vozes, chama os Directors pela ordem da secção 2 e escreve todas as saídas.

---

## 16. Qualidade: QC automático e portas de aprovação

### 16.1 Portas (skill `palitoons-producao`)
| Porta | O que o PCE entrega | O que o João aprova |
|---|---|---|
| **P1 Guião** | `SNN.yaml` legível + 3 títulos + estimativa de duração | Guião → "OK MOTOR SNN" |
| **P2 Storyboard/Animatic** | `preview_SNN.mp4` + `retention_map.png` + fotogramas-chave por beat | Ritmo, planos, cenário |
| **P3 Master** | Master + envio + capas + `qc_report.md` | Vídeo final → publicar só com "OK SNN <plataformas>" |

### 16.2 Lista do QC automático (`qc_report.md`)
| Verificação | Critério |
|---|---|
| Formato | 1080×1920, 30 fps, H.264 |
| Duração | 15–22 s |
| Loudness / pico | −12 LUFS ± 0,5 · pico ≤ −1,0 dBTP |
| Silêncios | Nenhum > 0,7 s |
| Transcrição | Whisper = guião (todas as falas) |
| Framing | 0 violações (`framing_report.json`) |
| Retenção | Nenhuma janela de 2 s sem mudança (lógica + píxeis) |
| Gancho | Fotograma 0 com rosto + conflito |
| CTA | Presente no fim |
| Som | 0 sobreposições SFX–SFX, licenças 100% registadas |
| Música | Desligada ou entre −20 e −25 dB; contador de uso ≤ ~50% |
| Identidade | Cor das personagens dentro da tolerância |
| Fotossensibilidade | ≤ 3 clarões/s |
| Envio | < 3,8 MB |

---

## 17. Registo de assets e reutilização (`core/registry.py`)

`library/registry.json`: uma entrada por asset.
```json
{"id": "env/estudio_lexi", "version": 2, "status": "approved", "approved_on": "2026-11-23",
 "approval": "OK S06", "used_in": ["S06"], "files": ["library/environments/estudio_lexi/..."]}
{"id": "sfx/door_slam", "version": 1, "status": "approved", "license": "CC0",
 "source_csv_row": 37}
```
- **Estados:** `draft` → `review` → `approved` → `retired`. O builder só aceita `approved` no modo final. No modo preview aceita `review`, com uma marca de água "PREVIEW".
- **Versões:** um asset aprovado nunca é alterado. Uma mudança cria `version + 1` e precisa de nova aprovação. Os episódios antigos continuam a reproduzir-se iguais.
- **Sincronização** (regra 9): o registo e a biblioteca ficam em `PALITOS\motor\pce\` (PC + Drive sincronizado) e no GitHub `henriques-code/Palitos`. O Notion "Gestão do universo" recebe só o resumo.

---

## 18. Plano de implementação (fases)

Cada fase termina com um **teste de aceitação** e um vídeo curto para o João ver no telemóvel.

| Fase | Entrega | Teste de aceitação |
|---|---|---|
| **0 Inventário** ✅ | `FASE0_inventario.md` (feito a 24/11) | Lista do que o rig suporta e do que falta |
| **1 Núcleo + contratos** | `core/*`, `rules.py`, `contracts/*` (secção 21), `rig_adapter` (isolado), `scenery_adapter`, `lipsync_adapter`, compositor híbrido, cache, `render_engine`, `catalog` | Reproduzir o S06 v2 (*golden*, diferença ≈ 0) + benchmark |
| **2 Métricas + Scores** | `metrics/*`, Quality/Retention/Emotion Score (secções 22–23) | Calibração: **S06 > S03** nas três notas e o relatório explica porquê |
| **3 Vida** | `life_director` (piscar, respirar, olhar, micro, freeze) | Clipe de 6 s com 2 personagens paradas que "parecem vivas"; Retention Score sobe |
| **4 Câmara** | `camera_director` + `framing_guard` + parallax | Clipe com os planos; 0 violações |
| **5 Emoção** | `emotion_director` + 44 expressões; folha das 8 novas → "OK expressões" | Folhas por personagem aprovadas |
| **6 Luz + FX** | `lighting_director`, `lighting_ops`, `fx_director`, `particles` | Mesmo plano nas 5 luzes + montra de FX |
| **7 Som** | `sound_director` + `sfx_map.yaml` | 0 sobreposições, sincronização ao fotograma, ≤ 1 SFX/2 s |
| **8 Retenção + QC** | `retention_director` (injeção automática), `qc/*` | O S06 passa, o S03 falha pelos motivos certos |
| **9 Cenários + vistas** | 7 ambientes (dia + noite); vistas 3/4, perfil e costas → "OK vistas" | "OK cenário" um a um |
| **10 Piloto** | **S05 v4 "The quietest exam ever"** 100% em YAML no PCE | Portas P1–P3 completas |
| **11 Agentes** | Contratos dos agentes ligados (secção 24), começando pelo Scene Director | Um episódio produzido com o agente a escrever as intenções de cena |

**Porque as métricas vêm na Fase 2 (antes da animação nova):** um motor orientado para a retenção mede primeiro. Assim cada fase seguinte prova, com números, que melhorou o vídeo.

---

## 19. Riscos e decisões pendentes

| Risco / decisão | Impacto | Proposta |
|---|---|---|
| O rig atual pode não ter parâmetros para todas as 52 expressões | Expressões limitadas | Fase 0 mede; as que faltarem são um "toque" com folha aprovada |
| Top Down com personagens exige pose nova | Mexe no desenho | v1 só *inserts*; v2 com "OK pose topo" |
| 7 cenários novos | Tempo de arte + aprovação | Criar 2 por vez, começando por `escola` (S05 v4) e `laboratorio` (StickBot) |
| 60 fps | Render 2× mais lento, sem ganho visível no telemóvel | Manter 30 fps |
| Demasiado movimento automático pode cansar | Vídeo "nervoso" | Os limites estão no `rules.py` e o Retention prefere reações a cortes |
| Complexidade do motor | Mais tempo antes do 1.º episódio | As fases entregam valor isoladamente; o S05 v4 é o piloto |
| **Vistas laterais (G1, corrigido)** | O `rig2.py` tem lado e costas, mas não está integrado com o `rig_plus` | Integrar + folha de vistas → "OK vistas"; até lá o Orbit é só parallax |
| **Pipeline Blender 2.5D no repositório (G13)** | Dois caminhos de render para manter | Congelar como experimental; se um dia for preciso, entra como Render Engine alternativo pelo contrato (secção 21) → **precisa de OK** |
| **Conteúdo repetido (YouTube "reused content")** | Risco de desmonetização com 1000 episódios a reutilizar assets | Regra de variação obrigatória (secção 25.4) |
| **Notas a otimizar a nota e não o vídeo** | Vídeos "certos" no papel mas fracos | Recalibrar os pesos com dados reais das plataformas (secção 23.6); nunca inventar números |

---

## 21. Contratos: departamentos independentes e substituíveis

### 21.1 O contrato de um Director
Todos os departamentos cumprem a mesma interface (`contracts/director.py`):

```python
@dataclass(frozen=True)
class DirectorSpec:
    name: str                 # "camera"
    version: str              # "1.2.0" (semver)
    reads: list[str]          # pistas que lê:   ["env", "blocking.*", "emotion.*"]
    writes: list[str]         # pistas que escreve: ["camera"]
    consumes: list[str]       # eventos que ouve:  ["impact", "line_start"]
    emits: list[str]          # eventos que publica: ["cut", "camera_move"]

class Director(Protocol):
    spec: DirectorSpec
    def run(self, ctx: EpisodeContext, tl: Timeline) -> TimelinePatch: ...
```

**Regras do contrato** (verificadas automaticamente pelo builder e pelos testes):
1. **Só escreve as pistas que declara.** Um patch que toque noutra pista é rejeitado.
2. **Sem estado global.** Não altera módulos, variáveis globais nem ficheiros. Tudo o que produz sai no `TimelinePatch` ou em `ctx.artifacts`.
3. **Determinístico.** O aleatório vem só de `ctx.rng(<nome>)`, com a semente do episódio.
4. **Respeita o `rules.py`.** Os limites são lidos de lá, nunca escritos no próprio Director.
5. **Explica-se.** Cada decisão relevante vai para o `decisions.jsonl` (21.4).
6. **Tem testes de contrato** (`tests/contracts/test_<director>.py`) que qualquer substituto tem de passar.

### 21.2 Trocar um departamento = mudar uma linha
```yaml
# pce_config.yaml
directors:
  environment: pce.directors.environment_director:EnvironmentDirector@1
  emotion:     pce.directors.emotion_director:EmotionDirector@1
  life:        pce.directors.life_director:LifeDirector@1
  camera:      pce.directors.camera_director:CameraDirector@1
  lighting:    pce.directors.lighting_director:LightingDirector@1
  fx:          pce.directors.fx_director:FXDirector@1
  retention:   pce.directors.retention_director:RetentionDirector@1
  sound:       pce.directors.sound_director:SoundDirector@1
backends:
  character_renderer: pce.adapters.rig_adapter:RigSVG@1      # pode vir a ser rig v2
  render:             pce.render.render_engine:SvgRsvgEngine@1 # alternativo: Blender (experimental)
```
Um episódio pode sobrepor um departamento (ex.: testar `camera: …CameraDirectorV2@2` só no S12) para **testes A/B** sem afetar os outros episódios.

### 21.3 Versões e reprodutibilidade
- Cada Director, adaptador, biblioteca e predefinição tem **versão semver**.
- Cada episódio grava `engine_lock.json`: versões exatas de todos os Directors, assets e regras usados. Um episódio de 2026 volta a renderizar-se igual em 2028.
- Mudança que altera o resultado = nova versão *minor* ou *major* + testes *golden*.

### 21.4 Registo de decisões (`decisions.jsonl`)
```json
{"frame": 212, "scene": "S0006.b04", "director": "camera@1.0.0", "decision": "reaction_snap",
 "alternatives": ["push_focus", "two_shot"], "criteria": {"retention": 0.82, "speed": 1.0, "reuse": 1.0, "consistency": 1.0},
 "reason": "emotion_change intensity 0.9 em lexi; janela 2 s com soma 0.6"}
```
Serve para auditar ("porque é que a câmara fez isto?") e, no futuro, para os agentes aprenderem.

### 21.5 Adaptadores também são contratos
- `CharacterRenderer`: `draw(char_state, cam) -> svg` e `bbox(char_state) -> rect`. Hoje é o `rig_adapter` (rig + rig_plus, isolado). Amanhã pode ser um rig v2 com vistas laterais, sem mexer em nenhum Director.
- `RenderBackend`: `render(timeline, out) -> frames`. Hoje: SVG + rsvg + compositor. O pipeline Blender 2.5D (se for aprovado) encaixa aqui.
- `VoiceBackend`, `LipSyncBackend`, `MasterBackend`: Kokoro, Rhubarb e `masterizar.py`.

---

## 22. Métricas (o que o motor mede)

Medidas **por cena** (= beat do guião) e por **janelas de 1 s**, a partir de duas fontes: a **linha temporal** (lógica, antes do render, é rápida) e os **fotogramas** (píxeis, depois do render, confirma). Saída: `metrics.json` + `retention_map.png`.

| Métrica | Definição | Fonte | Banda-alvo inicial (a calibrar) |
|---|---|---|---|
| **Densidade visual** (VD) | Área ocupada por elementos de interesse (união das caixas de personagens, adereços-chave, FX e texto) ÷ área do ecrã; mais densidade de contornos (Sobel médio) | Lógica + píxeis | Ocupação **0,20–0,50** (abaixo = vazio; acima = confuso) |
| **Frequência de movimento** (MF) | Eventos de movimento por segundo (gesto, mudança de pose, deslocação, salto) + energia de movimento (diferença média entre fotogramas na área das personagens) | Lógica + píxeis | **0,8–2,0 eventos/s** |
| **Frequência de expressões** (EF) | Mudanças de expressão por personagem visível por segundo | Lógica | Quem fala **≥ 0,4/s**; quem ouve reage **≥ 1×** a cada fala do outro |
| **Frequência de mudança de plano** (SF) | (Cortes + movimentos de câmara) por 10 s | Lógica | **3–6 por 10 s** (um corte a cada ~2–3,5 s) |
| **Tempo morto** (DT) | Maior janela sem soma de mudança ≥ 1,0 (secção 11.3) | Lógica + píxeis | **≤ 1,5 s** (limite duro 2,0 s) |
| **Ritmo de fala** (WPS) | Palavras por segundo de fala | Lógica | **1,6–2,6** (OK do João, 24/11) |
| **Presença de rosto** | % de fotogramas com ≥ 1 rosto visível | Lógica | **≥ 95%** |
| **Gancho** | Rosto no fotograma 0; tempo até à 1.ª fala/ação; intensidade emocional em 0–1 s | Lógica | Rosto = sim; **≤ 0,5 s**; intensidade **≥ 0,7** |
| **Posição do payoff** | Tempo do pico emocional/cómico em relação ao fim | Lógica | Nos **últimos 3 s antes da CTA** |

---

## 23. Scores por cena: Quality, Retention, Emotion

### 23.1 Como se calcula uma nota
- Todas as notas vão de **0 a 100**, por cena.
- Cada componente é normalizado por uma **função de banda**: dentro da banda-alvo vale 1,0; fora dela cai linearmente até 0 a ±50% da largura da banda.
- **Nota do episódio** = média ponderada pela duração das cenas, com **peso 2× na cena do gancho** e **1,5× na do payoff**.
- Os **portões** (secção 16) ficam à parte: uma nota alta nunca compensa uma violação de regra.
- Pesos e bandas vivem em `scores.yaml` (com versão), não no código.

### 23.2 Quality Score (QS): está tecnicamente impecável?
| Componente | Peso | Mede |
|---|---|---|
| Enquadramento | 25 | Violações do Framing Guard (qualquer uma = componente 0 + portão) |
| Modelo e identidade | 15 | Só assets aprovados; cor das personagens dentro da tolerância (ΔE) |
| Fluidez da animação | 15 | Sem "saltos" (deslocação máxima de membros por fotograma); nenhuma personagem > 1 s sem *idle* |
| Lip sync | 10 | % de fotogramas de fala com visema; desfasamento ≤ 1 fotograma |
| Áudio | 15 | 0 sobreposições de SFX; −12 LUFS ± 0,5; sem silêncios > 0,7 s; ≤ 1 SFX/2 s |
| Legibilidade | 10 | Contraste e tamanho das legendas; texto fora das zonas da UI das apps |
| Render | 10 | Resolução, fps, 0 fotogramas em falta, sem artefactos de escala |

### 23.3 Retention Score (RS): segura o olhar?
| Componente | Peso | Mede |
|---|---|---|
| Densidade de mudança | 30 | Tempo morto (DT) e soma de mudanças por janela |
| Gancho (cena 1) **ou** progressão (restantes cenas) | 20 | Cena 1: métricas de gancho. Outras: a tensão/intensidade sobe em relação à cena anterior (escalada) ou há uma viragem |
| Movimento | 15 | MF dentro da banda |
| Mudança de plano | 15 | SF dentro da banda; sem repetir o mesmo plano mais de 2 vezes seguidas |
| Densidade visual | 10 | VD dentro da banda |
| Ritmo de fala | 10 | WPS dentro da banda; pausas ≤ 0,7 s |

### 23.4 Emotion Score (ES): faz sentir alguma coisa?
| Componente | Peso | Mede |
|---|---|---|
| Cobertura de reações | 25 | Quem ouve reage em ≤ 0,5 s depois de cada fala ou punchline |
| Intensidade | 25 | Picos de intensidade ≥ 0,7 ("reações exageradas") |
| Contraste | 20 | Mudança de valência dentro da cena ou em relação à anterior (a comédia vive de contrastes) |
| Coerência | 15 | A família da expressão bate com o tom da fala (`tone:` do guião) e com a personalidade da Bíblia (ex.: a Olive vive no `deadpan`/`unimpressed`) |
| Variedade | 15 | Expressões/famílias diferentes, sem repetir a mesma 3 vezes seguidas |

### 23.5 Limiares e ação automática
| Nota por cena | Verde | Amarelo (o Retention Director tenta corrigir) | Vermelho (bloqueia a P3 até ser revisto) |
|---|---|---|---|
| Quality | ≥ 85 | 70–84 | < 70 |
| Retention | ≥ 75 | 60–74 | < 60 |
| Emotion | ≥ 70 | 55–69 | < 55 |

O relatório de notas (`scores.json` + tabela no `qc_report.md`) mostra, por cena, as 3 notas, o componente mais fraco e a **sugestão concreta** (ex.: "b03: tempo morto 2,3 s em 7,1–9,4 s → inserir reação da Olive").

### 23.6 Calibração e aprendizagem (sem inventar dados)
1. **Primeira calibração (Fase 2):** o S06 (nota viral 9, Score 88) tem de ter notas superiores às do S03 (fraco: fotograma 0 sem personagem, 29 s). Se não tiver, os pesos estão errados.
2. **Ciclo de aprendizagem:** depois de cada publicação, a skill `palitoonstv-growth-intelligence` guarda no catálogo as métricas reais das plataformas (views, duração média vista, % visto, quando existirem). O que não existir fica "sem dado".
3. **Recalibração:** a partir de ~10 episódios medidos, calcula-se a correlação de cada componente com a retenção real e propõem-se novos pesos ao João (nova versão de `scores.yaml`). Nunca automático, nunca com números inventados.

---

## 24. Preparação para agentes futuros

### 24.1 Princípios
- **Os agentes são clientes do PCE, não fazem parte do render.** Leem e escrevem ficheiros versionados com JSON Schema (`contracts/schemas/`). Assim um agente pode ser uma sessão do Claude, uma skill ou código, e pode ser trocado.
- **Tudo o que um agente produz passa pelos mesmos portões** (regras, Framing Guard, QC, notas).
- **As aprovações do João não mudam:** P1 ("OK MOTOR SNN"), P2, P3 e "OK SNN <plataformas>" para publicar. Nenhum agente as substitui.
- **Idempotência e trincos** (lição da correção 36, duplicados do S06): cada ação tem uma chave única (`S0006:tiktok:publish`) e um ficheiro de trinco. Uma segunda execução vê que já foi feita e não repete.

### 24.2 Os 5 agentes

| Agente | Lê | Escreve | Limites |
|---|---|---|---|
| **Story Agent** | Viral Radar do dia, Bíblia v1, catálogo (histórias e aprendizagens), `rules.py` | `episode.yaml` (rascunho: beats, falas, `tone:`, 3 títulos ≤ 50 caracteres) + `story_card.json` (premissa, gancho, twist, payoff, teste de novidade) | Só as 7 personagens; nunca copia guiões alheios (regra 24); teste de novidade contra o catálogo (regra 29); termina na porta P1 |
| **Scene Director Agent** | `episode.yaml`, bibliotecas (planos, luzes, FX, expressões), notas do preview | Campos `intent:` por beat (plano, emoção, FX, luz) | As intenções são **sugestões**: os Directors e o Framing Guard têm a última palavra. Ciclo fechado: preview → notas → ajusta (máx. 3 voltas) |
| **Voice Agent** | Falas do guião | `voice_takes.json` (takes, escolha, tempos) | Voz fixa por personagem (regras 3 e 14); só pode afinar velocidade ±10%, pausas e ênfase pelo texto; escolhe o take pelo Whisper e pelo tempo |
| **Thumbnail Agent** | Fotogramas candidatos + notas (Emotion e densidade visual) + títulos | `covers/` (3 opções A/B/C via `capa.py`) + `cover_card.json` | Personagens inteiras, sem personagens novas; coerência título–capa |
| **Publishing Agent** | Master, envio, capas, títulos, legendas, calendário | `publish_plan.json` (metadados, horas fixas 21:00/22:00/23:00 Lisboa, etiqueta IA) + `publish_log.json` | **Só publica depois de "OK SNN <plataformas>" no chat** (regra 10); nunca em tarefas agendadas; verifica duplicados antes de enviar (regra 29) |

O agente de crescimento que já existe (`palitoonstv-growth-intelligence`) alimenta o catálogo com as métricas reais (secção 23.6).

### 24.3 Máquina de estados do episódio (`status.json`)
```
idea → script_draft → [P1: OK MOTOR] → produced_preview → [P2] → master → qc_passed → [P3]
     → approved → [OK SNN plataformas] → scheduled → published → measured_24h → measured_7d → learned
```
Cada transição diz **quem a pode fazer** (agente ou João). As transições entre parênteses retos são só do João.

---

## 25. Escala: preparado para 1000+ episódios

### 25.1 Identificadores
- Episódio: `S0006` internamente (4 dígitos, aguenta até 9999); nos títulos e conversas continua "S06".
- Cena: `S0006.b03`. Asset: `env/estudio_lexi@2`, `expr/double_take@1`, `sfx/door_slam@1`.

### 25.2 Organização (o Git fica leve)
```
episodes/S0006/
├── episode.yaml        status.json       approvals.json
├── engine_lock.json    decisions.jsonl   metrics.json    scores.json
└── out/  → fora do Git (PALITOS sincronizado com o Drive): MP4, WAV, PNG
```
O Git guarda só texto (guiões, decisões, notas, código). Os ficheiros pesados ficam na pasta PALITOS (Drive) e o catálogo guarda os caminhos.

### 25.3 Catálogo (`catalog.sqlite`)
Tabelas: `episodes`, `scenes`, `scores`, `assets`, `asset_usage`, `platform_metrics`, `learnings`. Permite perguntas como "que cenários usei nos últimos 30 episódios?" ou "a Retention Score prevê a retenção real?". Exporta para o Notion "Gestão do universo" só o resumo.

### 25.4 Regra de variação (proteção da monetização)
O YouTube pode desmonetizar canais com **conteúdo repetitivo/reutilizado**. Com 1000 episódios a reutilizar assets, o `novelty.py` verifica cada episódio novo contra os últimos 20:
- a mesma combinação cenário + elenco + gag não se repete mais do que um limite configurável;
- os cenários rodam variantes (hora do dia, adereços, enquadramento), como já diz o doc 06 §6;
- a premissa da história é comparada com o catálogo: se for parecida, aviso; **a mesma história nunca vai duas vezes à mesma plataforma** (regra 29).

### 25.5 Cache partilhada entre episódios
Cache endereçada por conteúdo (hash da versão do asset + parâmetros + resolução), com limite de tamanho (ex.: 5 GB, apaga primeiro o mais antigo). Fica fora do Git. Um cenário renderizado para o S10 serve o S11 sem custo.

### 25.6 Versões do motor
O PCE é um pacote com versão (semver). Cada release corre os **testes golden** (S06 + um episódio por cenário) para garantir que os episódios antigos continuam iguais.

### 25.7 Produção em lote
`python -m pce batch S0010..S0016` produz os previews de uma semana para o agendamento de domingo às 15:00 (regra 21). A publicação continua a exigir um OK por vídeo e por plataforma.

### 25.8 Governação da biblioteca
Os assets só entram por aprovação e nunca se apagam: passam a `retired`, para os episódios antigos continuarem a renderizar. O registo guarda quantas vezes cada asset foi usado (alimenta a regra de variação).

---

## 27. Hierarquia de métricas: a retenção manda

**Decisão do João (24/11/2026):** *"As métricas de retenção devem ter prioridade sobre métricas visuais. Objetivo: criar vídeos que maximizem retenção, não apenas qualidade gráfica."*

### 27.1 Três níveis
| Nível | Métricas/notas | Papel nas decisões |
|---|---|---|
| **1 · Decide** | **Hook**, **Curiosity**, **Retention**, **Payoff**, **Rewatch** (secções 23.3 e 30) | São estas que escolhem entre alternativas. Formam o **PCE Retention Index (PRI)** |
| **2 · Apoia** | **Emotion**, tempo morto, frequência de mudanças, ritmo de fala | Entram dentro das notas do nível 1 (ex.: a intensidade emocional pesa no Hook e no Payoff) |
| **3 · Só portão** | **Quality**, densidade visual, luz, FX, acabamento | **Não otimizam:** só têm de passar o mínimo (Quality ≥ 70 por cena, 0 violações de regras) |

### 27.2 Regras de desempate
1. Uma melhoria visual que **baixe qualquer nota do nível 1** é rejeitada.
2. Uma melhoria de retenção que baixe métricas visuais é **aceite**, desde que os portões passem.
3. Os Directors de luz e FX recebem um **orçamento**: só gastam tempo de render onde o Audience Director prevê risco de abandono (secção 29) ou no gancho e no payoff.

### 27.3 PCE Retention Index (PRI), a nota principal de cada episódio
```
PRI = 0,25 × Hook + 0,20 × Curiosity + 0,20 × Retention + 0,20 × Payoff + 0,15 × Rewatch
```
- 0–100. É esta a nota que aparece primeiro no relatório, nas portas P2/P3 e no catálogo.
- **Quality** e **Emotion** aparecem ao lado, mas não entram na conta: a Quality é portão e a Emotion já está dentro das outras.
- Pesos em `scores.yaml` (com versão), recalibrados com dados reais (secção 23.6).

---

## 28. Story Director (`directors/story_director.py`)

### 28.1 Papel
É o **editor de guião estrutural** do estúdio. Corre **primeiro**, antes de qualquer imagem. É diferente do **Story Agent** (secção 24): o agente *escreve* ideias e guiões (criativo); o Story Director *analisa, estrutura e anota* o guião de forma determinística e bloqueia o que não tem estrutura de retenção.

### 28.2 O que faz
1. **Classifica cada beat** pelo seu papel: `hook`, `setup`, `escalation`, `turn`, `twist`, `payoff`, `reaction`, `cta`.
2. **Mapeia os "loops abertos"** (perguntas na cabeça do espetador): onde cada pergunta abre e onde fecha. Ex. S06: *"Ela vai ter 1M?"* abre aos 0,0 s e fecha no contador; *"Quem viu?"* abre na fala da Olive e fecha em "It was ME."
3. **Marca as punchlines** e a pausa antes delas (alvo: 0,3–0,6 s de silêncio ou de reação antes do golpe).
4. **Verifica a estrutura mínima de retenção:**
   - gancho com conflito no 1.º segundo;
   - um loop aberto ativo em ≥ 80% do tempo;
   - informação nova a cada ≤ 3,5 s;
   - escalada (cada beat de `escalation` mais intenso do que o anterior);
   - payoff nos últimos 3 s antes da CTA;
   - punchline curta (≤ 5 palavras é o ideal: "It was ME.");
   - CTA ≤ 2 s e sem matar o loop (secção 30.4).
5. **Verifica a Bíblia:** cada personagem faz e diz o que a sua personalidade permite (regra 2).
6. **Escreve a pista `story`** na linha temporal: papéis dos beats, loops, punchlines e tom (`tone:`) por fala. Todos os outros Directors leem esta pista (ex.: a câmara usa `hero` no `payoff`; o Sound reforça a punchline).

### 28.3 Contrato
```
reads:  episode.yaml (falas, beats), dialogue
writes: story (beat_roles, open_loops, punchlines, tone, info_events)
emits:  loop_open, loop_close, punchline, reveal
```
Sem a pista `story` válida, o builder não avança da porta P1.

---

## 29. Audience Director (`directors/audience_director.py`)

### 29.1 Papel
É o **"espetador de teste"** do estúdio: um modelo do público-alvo (13–34 anos, global, inglês, telemóvel, muitas vezes **sem som**) que vê o episódio antes de ele existir e diz **onde vai fazer swipe**.

### 29.2 O que faz
1. **Curva de atenção prevista** (a cada 0,5 s), calculada a partir de:
   - decaimento base de um Short;
   - **+** gancho forte, loop aberto ativo, informação nova, mudança visual, punchline, reação forte;
   - **−** tempo morto, fala lenta, premissa confusa no 1.º segundo, texto demasiado longo para ler, repetição.
   Resultado: `attention_curve.json` + **pontos de risco de swipe** marcados no `retention_map.png`.
   ⚠️ É uma **estimativa do modelo**, não uma previsão de views. Nunca é apresentada como promessa.
2. **Testes do público-alvo:**
   | Teste | Critério |
   |---|---|
   | **Sem som** | A piada percebe-se só com imagem + legendas (as legendas cobrem 100% das falas) |
   | **Leitura** | Tempo de cada legenda ≥ nº de palavras ÷ 3 por segundo; tamanho ≥ 48 px |
   | **Inglês simples** | Vocabulário de nível B1; frases curtas; sem referências locais (o público é global) |
   | **Compreensão em 1 s** | Quem está em conflito com quem e porquê, logo no 1.º segundo |
   | **Ecrã pequeno** | Rostos e objetos-chave grandes o suficiente para ler a expressão no telemóvel |
3. **Depois de publicar:** recebe as curvas e métricas reais (quando as plataformas as dão) e compara-as com a curva prevista. A diferença calibra o modelo (secção 23.6). O que não existir fica "sem dado".

### 29.3 Contrato
```
reads:  story, timeline completa (pós-Retention), captions, metrics
writes: audience (attention_curve, swipe_risks, tests)
emits:  swipe_risk  → o Retention Director tenta corrigir esses pontos primeiro
```

---

## 30. Scores de narrativa: Hook, Curiosity, Payoff, Rewatch

Todos vão de 0 a 100 e usam a mesma função de banda (secção 23.1). Fonte principal: a pista `story` (Story Director) + métricas lógicas + Audience Director.

### 30.1 Hook Score (primeiros 3 s; o 1.º segundo pesa o dobro)
| Componente | Peso | Critério |
|---|---|---|
| Rosto + personagem no fotograma 0 | 20 | Sim/não (o S03 falhou aqui) |
| Conflito claro até 1,0 s | 20 | Loop principal aberto até 1,0 s |
| 1.ª fala ou ação até 0,5 s | 15 | Tempo medido |
| Intensidade emocional em 0–1 s | 15 | ≥ 0,7 |
| Mudança visual no 1.º segundo | 10 | Pelo menos 1 evento com peso ≥ 0,5 |
| Legenda visível no fotograma 0 | 10 | Funciona sem som |
| Premissa curta | 10 | 1.ª fala ≤ 8 palavras |

### 30.2 Curiosity Score (todo o episódio)
| Componente | Peso | Critério |
|---|---|---|
| Cobertura de loops | 30 | % do tempo com ≥ 1 pergunta em aberto (alvo ≥ 80%) |
| Ritmo de informação | 25 | Informação nova a cada ≤ 3,5 s |
| Duração dos loops | 15 | Nenhum loop secundário fica aberto > 8 s; o principal fecha no payoff |
| Sinais de "o que vem a seguir" | 15 | Contadores, temporizadores, portas a abrir, alguém a entrar |
| Escalada | 15 | Cada `escalation` mais intenso do que o anterior |

### 30.3 Payoff Score (o remate)
| Componente | Peso | Critério |
|---|---|---|
| Posição | 20 | Pico nos últimos 3 s antes da CTA |
| Força do contraste | 25 | Viragem de valência (ex.: euforia → choque) + intensidade da reação ≥ 0,8 |
| Fecha o loop principal | 20 | A pergunta do gancho é respondida |
| Punchline curta e clara | 15 | ≤ 5 palavras ideal; legenda em destaque |
| Timing | 10 | Pausa de 0,3–0,6 s antes do golpe |
| Pontuação audiovisual | 10 | SFX + câmara (`reaction_snap`/`hero`) no fotograma do golpe |

### 30.4 Rewatch Score (vale a pena ver outra vez?)
Nos Shorts, as revisualizações contam como views. Um episódio que se vê duas vezes vale o dobro.
| Componente | Peso | Critério |
|---|---|---|
| Final em loop | 25 | O último plano liga ao primeiro (mesmo enquadramento ou *callback* da fala) |
| Twist que muda o início | 25 | O payoff faz reinterpretar algo do início (ex.: S06: "Viewers: ONE" faz rever o contador) |
| Densidade de piadas | 15 | Piadas/gags por 10 s |
| Detalhes escondidos | 15 | *Easter eggs* no cenário ou no ecrã (ex.: "REPLAY ×…") |
| Duração curta | 10 | 15–18 s pontua mais do que 20–22 s |
| CTA que não mata o loop | 10 | CTA por cima da ação, ≤ 2 s, sem cartão final parado |

---

## 31. Duas frentes paralelas: Aprendizagem + Produção

| Frente | Objetivo | Entregas na v1.0 |
|---|---|---|
| **① Aprendizagem** | O motor fica **mais inteligente** a cada episódio | Base de conhecimento, Story Director, notas automáticas, Audience Director, Early Exit Detector, Growth Director, WINNERS REPORT |
| **② Produção** | O motor fica **mais rápido** a cada versão | Episódios em YAML, cache do cenário (desenhado 1 vez), compositor por camadas, render paralelo, vozes + lip sync automáticos |

**Regra:** nenhuma fase pode atrasar a capacidade de produzir episódios. Os scripts antigos continuam a funcionar (adaptador da Fase 1) até o YAML cobrir tudo o que eles fazem.

## 32. Prioridade do Story Director sobre o visual
- O Story Director corre primeiro e tem **direito de veto**: se a estrutura falhar um portão de história (gancho sem conflito até 1 s, sem loop aberto, payoff fora do fim, duração fora de 15–22 s), o builder **para antes do render**.
- Os departamentos visuais (câmara, luz, FX, ambiente) recebem a pista `story` e **servem-na**: o plano `hero` vai para o payoff, a câmara mexe-se no gancho, o FX reforça a punchline. Nunca o contrário.
- Em empate de decisões, uma alteração que melhore o visual e piore uma nota de história é rejeitada (secção 27.2).

## 33. Audience Director: 4 janelas + Early Exit Detector

### 33.1 As 4 janelas
| Janela | Pergunta do espetador | O que se mede |
|---|---|---|
| **0–2 s** | "Percebo o que se passa e quero saber mais?" | Rosto no fotograma 0, conflito/loop aberto, 1.ª fala, legenda, movimento visual |
| **2–5 s** | "Isto vai a algum lado?" | Informação nova, escalada, dispositivo de progresso, mudanças significativas |
| **5–10 s** | "Ainda vale a pena?" (zona de quebra a meio) | Tempo parado, intervalos sem fala, loops abertos, novas reações |
| **Recompensa final** | "Valeu a pena? Vejo outra vez?" | Payoff Score + Rewatch Score + cauda depois da punchline |

Cada janela recebe uma nota 0–100. Junta-se o **índice de atenção** (modelo, 0–100), que é uma curva prevista e não uma previsão de views.

### 33.2 Early Exit Detector (`audience/early_exit.py`)
Marca cada **momento de risco de abandono**, com tempo, gravidade (alta/média/baixa), razão e correção sugerida:

| Risco | Deteção |
|---|---|
| Sem rosto ou sem conflito no fotograma 0 | Cartão da história |
| 1.º segundo visualmente parado | Movimento médio em 0–1 s abaixo do limiar |
| Imagem parada | Janela sem mudança significativa > 1,5 s |
| Sem pergunta em aberto | Intervalo sem loop aberto nem dispositivo de progresso > 2 s antes do payoff |
| Silêncio sem ação | Intervalo sem fala > 2,5 s com pouco movimento |
| Informação parada | > 3,5 s sem informação nova |
| Payoff tardio | Punchline a mais de 3 s do início da CTA |
| Cauda longa | Mais de 3 s depois da punchline |
| Cartão final parado | Final do tipo `static_end_card` |
| Duração | Fora de 15–22 s |

## 34. Aprendizagem contínua e base de conhecimento

### 34.1 O que se guarda por episódio (`knowledge/episodes/<ID>/`)
| Ficheiro | Conteúdo |
|---|---|
| `card.yaml` | **Base de conhecimento:** Hook, Conflito, Curiosidade (loops e dispositivo de progresso), Escalada, Twist (tipo), Punchline, Final (tipo), elenco, cenário, beats com papéis e tempos |
| `metrics.json` | Métricas lógicas e de píxeis (secção 22) |
| `scores.json` | Hook, Curiosity, Retention, Payoff, Rewatch, Emotion, Quality, **PRI** + janelas do Audience Director + riscos do Early Exit |
| `platform.json` | Leituras reais das plataformas (data, plataforma, views, duração média, % visto…). O que não houver fica `null` ("sem dado") |

O Git guarda estes ficheiros (texto, leves). O catálogo SQLite (`knowledge/catalog.sqlite`) é **gerado** a partir deles (`pce catalog`) e não vai para o Git.

### 34.2 Taxonomias (para comparar episódios)
- **Gancho:** `demand_impossible`, `stakes_rule`, `conflict_object`, `question`, `cold_open_action`
- **Dispositivo de curiosidade:** `counter`, `timer`, `meter`, `none`
- **Twist:** `reveal_recontextualize`, `false_victory`, `reversal_third_party`, `callback_escalation`, `literal_ai`, `none`
- **Final:** `loop_reset`, `in_world_cta`, `freeze_reaction`, `question_cta`, `static_end_card`

Novos tipos acrescentam-se ao `knowledge/taxonomy.yaml`. O motor recusa tipos fora da lista, para que as comparações não se partam por erros de escrita.

### 34.3 Ciclo
```
produzir → pce learn <ID> (cartão + métricas + notas) → publicar (só com OK)
→ pce platform <ID> (leituras reais 24 h / 7 d) → pce winners (Growth Director)
→ hipóteses e testes para os próximos guiões (Story Agent / João)
```

## 35. Growth Director e WINNERS REPORT (`growth/`)
- **Ranking:** pelo PRI e, quando existirem, pelos dados reais (views, % visto). Nunca mistura plataformas nem inventa normalizações.
- **Elementos comuns:** para cada atributo (tipo de gancho, dispositivo, twist, final, duração, elenco, cenário…) compara a média das notas e dos dados reais por categoria, **com o n de cada uma**.
- **Tendências:** evolução do PRI e das janelas do Audience Director ao longo dos episódios.
- **Hipóteses e testes sugeridos:** cada hipótese tem um nível de confiança (`fraca` com n < 5 por categoria; `média` com 5–14; `forte` com ≥ 15 e consistência com os dados reais). Os testes propõem mudar **uma variável de cada vez**.
- **Saída:** `knowledge/WINNERS_REPORT.md`, regenerado em cada `pce winners`.

---

## 36. Os 3 indicadores do João (v1.1)

O João vê **só 3 números** (0–100). Tudo o resto fica interno.

| Indicador | Pergunta | Como se calcula (interno, versionado em `metrics/indicators.py`) |
|---|---|---|
| **Viral Potential** | "Este vídeo segura e faz rever?" | 0,30 Retention + 0,20 Rewatch + 0,25 média das janelas do Audience Director (0–2, 2–5, 5–10, payoff) + 0,25 Hook − penalização por riscos de abandono de gravidade alta (−5 cada, máx. −20) |
| **Story Strength** | "A história aguenta-se sozinha?" | 0,30 Hook + 0,25 Curiosity + 0,30 Payoff + 0,15 Emotion; −15 por cada portão de história falhado (máx. −45) |
| **Production Quality** | "Está bem feito e dentro das regras?" | 0,40 Quality + 0,30 proteção contra cortes (fotogramas sem violações) + 0,30 vida (cobertura de movimento subtil) |

Os pesos são **hipóteses iniciais**. O Correlation Report (secção 38) diz quais destas peças se correlacionam de facto com o desempenho real, e os pesos mudam com o OK do João.

## 37. Vida obrigatória e proteção contra cortes (v1.1)

### 37.1 Life Director (`production/life.py`)
Aplicado a **todas** as personagens, em **todos** os fotogramas, sem nada no YAML:
| Canal | Implementação |
|---|---|
| Piscar | Intervalos aleatórios de 2,5–5 s (com semente), 15% de duplo piscar; nunca em expressões de olhos arregalados |
| Respiração | Escala vertical a partir dos pés: ±1,2% a 0,25 Hz (mais rápida em medo/choque) |
| Micro-movimento | Ruído suave: deslocação ±3 px e inclinação ±1° a partir dos pés; troca de peso a cada 3–6 s |
| Direção do olhar | As pupilas olham para quem fala (ou para o alvo do beat, ou para a câmara na CTA). Lexi (óculos escuros) e StickBot (visor): o corpo inclina-se 1,5° para o alvo |

### 37.2 Framing Guard (`production/framing_guard.py`)
- **Protege:** personagens (caixa real, medida pelo desenho), **widgets** (contadores, temporizadores), objetos marcados no YAML e **adereços-chave do cenário** (registados na biblioteca de cenários).
- **Como:** antes de cada fotograma, a câmara pedida (foco + zoom ≤ 5%) é ajustada pelo guarda: primeiro recentra; se não chegar, reduz o zoom. Assim **nada fica cortado por construção**.
- **Relatório:** `framing_report.json` com as correções feitas (quantos fotogramas tiveram o zoom reduzido, porquê).

## 38. Correlation Report (`growth/correlation.py`)
- Entradas: notas do PCE (Hook, Curiosity, Payoff, Retention, PRI e os 3 indicadores) × métricas reais registadas com `pce platform` (retenção real = % visto ou duração média, likes, comentários, rewatch estimado = views ÷ espetadores únicos quando existir).
- Método: correlação de Spearman (ordens, robusta com poucos dados), por plataforma, **só com n ≥ 5 episódios com o mesmo dado**. Abaixo disso o relatório diz "insuficiente (n = X)" e não calcula nada.
- Saída: `knowledge/CORRELATION_REPORT.md`, que diz que notas preveem o desempenho e quais não servem.

## 39. Universe Director (planeado, versão futura)
Objetivo: transformar a PalitoonsTV num **universo reconhecível**, com personagens, piadas, cenários e objetos recorrentes.
- Usa a base de conhecimento para saber o que já apareceu e quantas vezes (ex.: o contador da Lexi, a chama do Matchy, o "Unexpected item").
- Propõe *callbacks* (piadas que regressam) e equilibra com a regra de variação (secção 25.4), para ser reconhecível sem ser repetido.
- Entra quando houver episódios suficientes na base para medir se os *callbacks* aumentam comentários e partilhas.

---

## 26. Glossário rápido
- **Beat:** momento curto do guião (gancho, setup, twist…).
- **Bleed:** margem extra de cenário fora do ecrã, para a câmara se mexer sem mostrar bordas.
- **Parallax:** camadas a mexer a velocidades diferentes para dar profundidade.
- **Visema:** forma da boca para um som da fala (Rhubarb A–H, X).
- **Ducking:** baixar automaticamente a música ou os SFX quando alguém fala.
- **Golden test:** comparar fotogramas com uma referência aprovada para detetar mudanças não desejadas.
- **Identity Lock:** limite que impede a luz de mudar as cores das personagens.
- **Contrato:** interface fixa (entradas, saídas, versão) que permite trocar um departamento sem mexer nos outros.
- **Portão (gate):** verificação que bloqueia o avanço, independentemente das notas.
- **Banda-alvo:** intervalo de valores bons para uma métrica (ex.: 1,6–2,6 palavras/s).
- **Loop aberto:** pergunta que o vídeo põe na cabeça do espetador e que ele quer ver respondida ("ela vai chegar a 1M?").
- **PRI (PCE Retention Index):** nota principal do episódio, só com métricas de retenção.
