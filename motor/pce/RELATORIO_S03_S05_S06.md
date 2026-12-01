# PCE — Fase 1: benchmark S06 + relatório S03 · S05 · S06 (padrões de retenção)

> 24/11/2026 · Motor: PCE 0.1.0 (Fase 1) · Medições no workspace cloud (2 núcleos de CPU)
> Dados em `relatorios/` (`S0x_metricas.json`, `S06_golden.json`, folhas de contacto `S0x_folha.png`).

---

## 1. Benchmark: reproduzir o S06

| Medida | Motor atual (`short06_views.py`) | PCE (Fase 1) |
|---|---|---|
| Fotogramas | 551 (18,375 s · 30 fps) | 551 |
| **Fotogramas idênticos ao original** | — | **551 / 551 (100%, diferença de píxeis = 0)** |
| Render dos fotogramas | 142,4 s (258 ms/fotograma, 1 processo) | **74,0 s** (134 ms/fotograma, 2 processos) → **1,9× mais rápido** |
| Render + MP4 | 151,1 s (142,4 render + 8,7 codificação) | **86,3 s** (pipe direto para o ffmpeg, sem PNGs) → **1,75×** |
| MP4 final | — | 1080×1920, H.264, 30 fps, 551 fotogramas, AAC |

**O que se aprendeu no benchmark:**
- **1.ª tentativa: 51 fotogramas diferentes** (zonas de ~60×80 px nas mãos do StickBot e da Olive). Causa: o script antigo tem **estado que depende da ordem dos fotogramas** (`arms_mix` decide, na 1.ª vez que vê uma mistura de braços, se o braço fica à frente ou atrás do corpo). Com 2 processos a ordem muda e o resultado também. É a lacuna **G4** da Fase 0, confirmada na prática.
- **Correção:** o adaptador reproduz o histórico (constrói o SVG dos fotogramas anteriores, sem rasterizar, ~1–2 ms cada). **Resultado: 551/551 idênticos.**
- **Áudio:** os WAV da biblioteca `sons/` não estão no GitHub (só o CSV). O benchmark validou o **vídeo**; a mistura de som usou os 24 sons cartoon gerados por `sintetizar_cartoon.py` e silêncio no lugar dos restantes. A duração bateu certo (18,375 s, igual ao QC do S06 v2), porque depende só das vozes (Kokoro + Rhubarb reinstalados e com o SHA verificado).
- O ganho de velocidade vem só do **paralelismo** (o S06 mexe-se em todos os fotogramas, por isso a cache de repetidos teve 0 acertos). O ganho grande (cache das camadas do cenário) chega quando os episódios forem YAML no PCE (v1.0/v1.1).

---

## 2. Como se mediu
- **Os 3 episódios foram renderizados pelo PCE** a partir dos scripts originais (`short03_checkout.py` = versão publicada do S03, `short05_v3.py` gancho A, `short06_views.py` = S06 v2 publicado) e **medidos pelos módulos novos** `metrics/logical.py` (guião e tempos das falas) e `metrics/pixel.py` (o vídeo como o espetador o vê).
- Limiares de píxeis calibrados nestes 3 vídeos: piscar/respirar ≈ 0,001–0,004; gesto/expressão ≥ 0,006; **mudança de plano** = ≥ 30% dos píxeis mudam fora da faixa das legendas; **corte seco** ≥ 70%.
- Vi também as folhas de contacto (1 imagem por segmento) para confirmar o que os números dizem.

---

## 3. Comparação

### 3.1 Números medidos

| Métrica | S03 "Unexpected Item" | S05 v3 "Quietest exam" | S06 "1M views" |
|---|---|---|---|
| Estado | Publicado 22/11 | Não publicado | Publicado 23/11 |
| **Duração** | **28,7 s ❌** (regra 15–22 s) | 18,5 s ✅ | 18,4 s ✅ |
| Rosto + personagem no fotograma 0 | **Não ❌** (só a máquina) | Sim ✅ | Sim ✅ |
| 1.ª fala | 0,05 s | 0,03 s | 0,03 s |
| Palavras da 1.ª fala | 5 | 6 | 5 |
| Movimento no 1.º segundo (píxeis) | **0,035** | 0,0075 | 0,0072 |
| Falas / palavras totais | 8 / **45** | 7 / 21 | 6 / 19 |
| Palavras por segundo de fala | 2,37 | 1,83 | 1,83 |
| Fala ocupa | 66% | 62% | 57% |
| Maior intervalo sem fala | 4,7 s | 2,5 s | 3,5 s (dança do contador) |
| Mudanças de plano / 10 s | 5,6 | 7,0 | 5,4 |
| **Cortes secos** (grande plano, ecrã dividido, cartão) | **12** | 0 | 0 |
| Duração média de um plano | 1,7 s | 1,3 s | 1,7 s |
| Maior tempo sem mudança significativa | 1,0 s | 1,5 s | **1,8 s** (aos 2,6 s, "Command accepted") |
| Janelas de 2 s sem mudança | 0 | 0 | 0 |
| % de fotogramas com algum movimento | 91% | 81% | **66%** |
| Mudanças de expressão / s | — (formato antigo, não medível) | 1,9 | 1,5 |
| Punchline | "Unexpected FIRE in bagging area." (5) aos 23,7 s | "Sound detected. EVERYONE fails." aos 13,2 s + "Wow." | **"It was ME." (3) aos 14,2 s** |
| Do início da punchline ao fim | 5,1 s (acaba num cartão parado de 1,4 s) | 5,3 s | 4,2 s |
| Dispositivo de "o que vem a seguir" no ecrã | Fraco (relógio "1 HOURS LATER") | **Temporizador 0:20 → 0:00** | **Contador de views 3 → 1.000.000** |
| Final | Cartão de recibo em ecrã inteiro | **Loop: o temporizador volta a 0:20** + pergunta "Could you hold it?" | CTA dentro do monitor "BE VIEWER #2" |

### 3.2 Notas de narrativa (estimativa manual, rubrica da secção 30)
⚠️ O motor ainda não calcula estas notas (Fase 2, com o Story Director). **Apliquei à mão** os critérios da secção 30 para fazer a primeira calibração.

| Nota | S03 | S05 | S06 |
|---|---|---|---|
| Hook | 60 | 90 | 95 |
| Curiosity | 60 | 85 | 85 |
| Retention (mudança/movimento) | 70 | 80 | 75 |
| Payoff | 65 | 75 | 90 |
| Rewatch | 30 | 75 | 80 |
| **PRI** | **≈ 59** | **≈ 82** | **≈ 86** |

✅ **Primeira calibração passa:** S06 > S03, como diz a arquitetura (23.6). O S05 fica perto do S06.

### 3.3 Dados reais das plataformas ⚠️
| | YouTube | Instagram | TikTok | Facebook |
|---|---|---|---|---|
| S03 (leitura de 23/11) | 219 | 504 | 124 | sem dado |
| S06 | sem dado | sem dado | 32 (1.ª leitura, poucas horas) | sem dado |
| S05 | não publicado | — | — | — |

**Não há dados suficientes para provar padrões com números reais:** só 2 episódios publicados, sem curvas de retenção, e as métricas de 24 h do S06 ainda não foram lidas. Não gastei os 10 créditos vidIQ que restam (cada leitura custa 5, e o Viral Radar diário precisa deles). Os padrões da secção 4 são **hipóteses fortes, baseadas na medição dos vídeos**. Vão ser confirmadas ou corrigidas com dados reais.

---

## 4. Padrões de retenção identificados

| # | Padrão | Evidência | Regra para o motor |
|---|---|---|---|
| **P1** | **O fotograma 0 tem de mostrar quem está em conflito com quem**, e isso tem de perceber-se sem som | O S03 abre com a máquina sozinha: sem som, a piada não existe. S05 e S06 abrem com rostos + conflito + legenda | Hook Score: portão "rosto no fotograma 0" (já em `rules.py` e na secção 30.1) |
| **P2** | **Curto vence:** 18 s, não 29 s | O S03 tem 28,7 s (10 s acima do S05/S06) e acaba num cartão parado de ecrã inteiro (1,4 s) | Portão 15–22 s (já existe) + Rewatch premia 15–18 s |
| **P3** | **Um contador ou temporizador visível segura o "o que vem a seguir"** | S05 (0:20 → 0:00) e S06 (3 → 1.000.000) têm um loop aberto visível em todos os fotogramas; o S03 não tem | Novo widget-padrão "progress device" na biblioteca; o Curiosity Score dá pontos por ele |
| **P4** | **Um twist que obriga a rever o início** | S06: "Viewers: ONE… It was ME." transforma o contador do início numa piada nova → razão para rever | Rewatch Score: componente "twist que muda o início" (25%) |
| **P5** | **Final em loop, sem cartão parado** | S05: o temporizador volta a 0:20 e liga ao início. S03: recibo em ecrã inteiro (mata o loop) | Rewatch: CTA por cima da ação, ≤ 2 s; proibir cartão final de ecrã inteiro |
| **P6** | **Menos palavras, mais ação** | S03: 45 palavras; S05/S06: ~20 palavras com 1,8 palavras/s e pausas para reações | **Rever a banda de ritmo de fala:** de 2,3–3,5 para **1,6–2,6 palavras/s** (as pausas cómicas são intencionais) → precisa de OK |
| **P7** | **Punchline curta + reação + som** | "It was ME." (3 palavras) → congelar + disco a riscar + telemóvel a cair | Payoff Score: ≤ 5 palavras, reação ≥ 0,8, SFX no fotograma do golpe |
| **P8** | **Muitos cortes secos ≠ retenção** | O S03 tem 12 cortes secos e mais movimento do que os outros, mas é o mais fraco. O ritmo vem da história, não da montagem | A retenção mede-se por loops e payoff (nível 1), não por cortes (nível 2). Confirma a secção 27 |
| **P9** | **O 1.º segundo de S05 e S06 está quase parado** | Movimento no 1.º s: 0,007 (S05/S06) vs 0,035 (S03). O gancho depende só do texto e da voz | Camera Director: *push-in* rápido ou tremor de impacto nos primeiros 15 fotogramas (já previsto em 5.7) |
| **P10** | **O S06 tem 34% de fotogramas quase parados** e chega a 1,8 s sem mudança (perto do limite de 2 s) | "Command accepted" aos 2,6 s: só a boca do StickBot mexe | É o que o **Life Director** (piscar, respirar, olhar, micro-movimentos) resolve na v1.1 |

### Receita que sai dos 3 episódios (para o Story Agent e o Story Director)
```
0,0 s  Rosto + conflito + legenda curta (≤ 8 palavras) + movimento de câmara
0–2 s  Ligar um "progress device" visível (contador, temporizador, medidor)
2–12 s Escalada em 2–3 degraus, uma reação a cada ≤ 1,5 s, poucas palavras
12–16 s Twist que reinterpreta o início → punchline ≤ 5 palavras + congelar + SFX
16–18 s CTA dentro da cena, ≤ 2 s, a ligar de volta ao fotograma 0 (loop)
```

---

## 5. Correção à Fase 0
**G1 estava errado.** Escrevi "só existe vista de frente". Existe o **`rig2.py`** (usado no S03) com vistas **de lado e de costas**, deitado, sentado de lado, a andar e a correr. O que falta não é desenhar do zero: é **testar e integrar o `rig2` com o "toque" (`rig_plus`)** e mostrar ao João uma folha de vistas para aprovar. O `FASE0_inventario.md` foi corrigido.

---

## 6. O que fica feito na Fase 1 (código em `motor/pce/`)
| Módulo | Estado |
|---|---|
| `rules.py`: regras do canal numa fonte única (−12 LUFS, 15–22 s, zoom ≤ 5%, elenco e vozes só de leitura, pesos do PRI) | ✅ |
| `core/`: base de tempo, curvas, aleatório com semente independente da ordem, linha temporal imutável e com histórico, barramento de eventos | ✅ |
| `contracts/`: contrato dos Directors (verifica pistas e eventos declarados), registo por configuração | ✅ |
| `adapters/`: isolamento do rig (cópias independentes por episódio/processo), adaptador de episódios antigos com reprodução do histórico, voz desligada no render | ✅ |
| `render/`: render paralelo, cache de repetidos, pipe para o ffmpeg | ✅ |
| `metrics/`: métricas lógicas, de píxeis, teste golden | ✅ |
| CLI: `python -m pce legacy-render · golden · analyze` | ✅ |
| Testes automáticos | ✅ (ver commit) |
| Compositor por camadas + cache de cenário, Story Director, notas automáticas, episódios em YAML | ⏭️ Fase 1b/2 (v1.0) |
