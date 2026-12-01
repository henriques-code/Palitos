# PCE — Roadmap até à v2.0

> 24/11/2026 · Base: `architecture.md` + `DIRETRIZES.md` (duas frentes paralelas: cada versão tem de ser **mais inteligente E mais rápida**)
> As escalas de impacto são **estimativas de engenharia**, não promessas de views. O impacto real na retenção mede-se com os Scores (secção 23 da arquitetura) e com os dados das plataformas.

**Legenda:**
- Impacto na retenção / velocidade: ★☆☆☆☆ (pouco) → ★★★★★ (muito)
- Dificuldade: Baixa · Média · Alta · Muito alta
- Prioridade: **P0** = sem isto nada funciona · **P1** = faz a diferença no canal · **P2** = escala e automação

---

## Visão geral

| Versão | Nome | Fases da arquitetura | Retenção | Velocidade | Dificuldade | Prioridade |
|---|---|---|---|---|---|---|
| **v1.0** ✅ | Aprender enquanto produz | 1 + 2 + YAML | ★★★☆☆ | ★★★★☆ | Alta | **P0** |
| **v1.1** ✅ | Vida, proteção e 3 indicadores | 3 + 4 (parcial) | ★★★☆☆ | ★★★☆☆ | Média-Alta | **P0** |
| **v1.2** ✅ | Emoção, som e retenção automática + piloto (Retention ✅, volume ✅, Emotion 44 ✅, Sound ✅, cenários com profundidade ✅, piloto S05 v4 ✅) | 5 (44 expr.) + 7 + 8 + 10 | ★★★★★ | ★★★★★ | Média | **P0** |
| **v1.5** | Look de estúdio e biblioteca completa | 6 + 9 + 5 (8 expr. novas) + calibração | ★★★★☆ | ★★★☆☆ | Alta | **P1** |
| **v2.0** | Estúdio com agentes e aprendizagem | 11 + catálogo completo | ★★★★☆ (longo prazo) | ★★★★★ | Muito alta | **P2** |

```
v1.0 ──► v1.1 ──► v1.2 ══► PILOTO S05 v4 (1.º episódio 100% PCE) ──► v1.5 ──► v2.0
 base     vida     emoção+som+retenção                                 look+      agentes+
 +notas   +câmara  automática                                          biblioteca aprendizagem
```

---

## v1.0 — "Aprender enquanto produz" ✅ (24/11/2026)

**Mudança de âmbito aprovada pelo João:** a v1.0 junta as duas frentes, ① **Aprendizagem** (base de conhecimento, Story/Audience/Growth Directors, Early Exit Detector, notas automáticas, WINNERS REPORT) e ② **Produção** (episódios em YAML, cenários em cache, compositor por camadas, render mais rápido). Detalhe e resultados em [`versoes/v1.0.md`](versoes/v1.0.md).

---

## v1.1 — "Vida, proteção e os 3 indicadores" ✅ (24/11/2026)
Vida obrigatória, Framing Guard (personagens, contadores, temporizadores, objetos, cenário), widgets, estúdio da Lexi na biblioteca, veto do Story Director antes do render, 3 indicadores, Correlation Report. Ganhos medidos e apresentação da v1.2 em [`versoes/v1.1.md`](versoes/v1.1.md).

---

## v1.2 — "Emoção, som e retenção automática" ✅ (24–26/11/2026)
**Feito:** volume aprovado, **Retention Director**, **Emotion Director** (44 expressões: 18 do rig + 26 por parâmetros), **Sound Director** automático, **cenários com profundidade** (estudio_tv, sala_exame) e **piloto S05 v4** 100% PCE. Espera: "OK MOTOR S05", "OK cenário" e "OK expressões". Detalhe em [`versoes/v1.2.md`](versoes/v1.2.md).

---

## v2.0-R — "Tudo no Remotion" ✅ (29/11/2026)
Decisão do João: o motor passa para o Remotion. Set 3D, 10 câmaras, 7 luzes, cenários de 7 camadas, ≥ 3 cenários por vídeo, nada igual > 2 s, Viral Director Mode, 100 cenários de Stickville, 158 poses. 1.º episódio: E008. Detalhe em [`versoes/v2.0-R.md`](versoes/v2.0-R.md).

---

## (plano original da v1.1, mantido para referência)


**Objetivo:** os bonecos nunca parecem parados e a câmara trabalha para a retenção, sempre dentro das regras.

### Funcionalidades
- **Life Director:** piscar aleatório (com duplo piscar), respiração por emoção, **eye tracking** (para quem fala, para objetos, para a câmara), micro-movimentos, troca de peso, antecipação e *follow-through*, modo `freeze`
- **Camera Director:** Full Body, Establishing, **Hero**, **Focus Push**, **POV** (3 variantes), **Top Down** (inserts de objetos), **Dutch 2D** (±3°), **Orbit simulado** (só parallax, até haver vistas laterais), Two Shot, Reaction Snap; escolha automática do plano; regra anti-repetição
- **Framing Guard** bloqueante, fotograma a fotograma
- **Parallax de 6 camadas** + desfoque de profundidade + tela com *bleed* de 1,2×

### Impacto na retenção ★★★★☆
Ataca o problema nº 1 dos Shorts de animação simples: **olho parado = swipe**. Câmara e vida automática garantem movimento subtil em todos os fotogramas e mudanças de plano regulares.

### Impacto na velocidade ★★★☆☆
Deixa de ser preciso escrever à mão o piscar, a respiração e os movimentos de câmara de cada segmento (como no `cams={…}` do S06).

### Dificuldade: Média-Alta
O Framing Guard com rotação, zoom e parallax tem de ser matematicamente certo.

### Prioridade: **P0**

### Critério de saída
- Clipe de 6 s com 2 personagens "paradas" que parecem vivas
- Clipe de demonstração com todos os planos, com 0 violações de enquadramento
- Retention Score do S06 refeito sobe em relação à v1.0

---

## v1.2 — Emoção, som e retenção automática (+ piloto)

**Objetivo:** o motor produz sozinho um episódio que cumpre o ritmo de retenção. **É a versão que deve produzir o próximo episódio publicado.**

### Funcionalidades
- **Emotion Director** com **44 expressões** (18 existentes + 26 de parâmetros), transições com antecipação e *overshoot*, visemas por família emocional, perfis de rosto por personagem (incluindo o visor do StickBot e os óculos da Lexi)
- **Sound Director:** eventos → SFX automáticos, sincronização ao fotograma (`contact` / `onset` / `anticipation`), 0 sobreposições, ≤ 1 SFX a cada 2 s, *ducking* da voz, música opcional baixa (máx. ~metade dos episódios), só sons com licença no CSV
- **Audience Director:** curva de atenção prevista, pontos de risco de swipe, testes sem som / leitura / inglês simples
- **Retention Director:** auditoria em janelas de 2 s + **injeção automática** (reação → micro push → pose → acento FX → corte) + `retention_map.png`
- **Widgets reutilizáveis:** contador de views, ecrã de telemóvel/monitor, telemóvel a cair, confettis, legendas, etiquetas de nome, CTA
- **Piloto:** **S05 v4 "The quietest exam ever"** 100% em YAML

### Impacto na retenção ★★★★★
Aqui juntam-se as três alavancas mais fortes de um Short: **reações exageradas, som a pontuar cada ação e nenhum tempo morto acima de 2 s.**

### Impacto na velocidade ★★★★★
Desaparece o trabalho manual mais lento: a agenda de expressões e os tempos de SFX colocados à mão (o bloco `for T in timeline: if i==…: add(...)` do S06).

### Dificuldade: Média
Assenta na v1.0 e na v1.1. O mais difícil é afinar a injeção automática para não ficar "nervosa".

### Prioridade: **P0**

### Critério de saída
- S05 v4 passa as portas P1–P3 e todos os portões
- Notas verdes em todas as cenas (QS ≥ 85, RS ≥ 75, ES ≥ 70) ou exceções justificadas
- Tempo de produção do S05 v4 registado e comparado com o do S06

---

## v1.5 — Look de estúdio e biblioteca completa

**Objetivo:** subir o acabamento visual e ter variedade suficiente para dezenas de episódios sem repetir.

### Funcionalidades
- **Lighting Director:** Comedy, Drama, Mystery, Night, Action; *Identity Lock* (as cores das personagens não mudam); transições de luz; limite fotossensível (≤ 3 clarões/s)
- **FX Director:** poeira, fumo, chuva (3 profundidades), partículas, luzes (glow, flicker, bokeh, emergência), impactos (linhas, estrela, shockwave, *shake*), acentos de expressão; orçamento de 600 partículas
- **Biblioteca de cenários:** cidade, escola, escritório (adaptados dos existentes) + **hospital, prisão, floresta, laboratório** (novos), todos com dia/noite → "OK cenário" um a um. Migração de cozinha, sala e supermercado
- **8 expressões com desenho novo** (estrela, espiral, piscar um olho, queixo caído, "?", "!", *mind blown*, *rage explode*) → **"OK expressões"**
- **Vistas 3/4, perfil e costas** para as 7 personagens → **"OK vistas"**. O Orbit simulado fica completo, com a rotação da personagem
- **Calibração do PRI e do Audience Director** com os dados reais dos episódios publicados (a partir de ~10 medidos)
- **Regra de variação** (`novelty.py`) contra conteúdo repetido
- **Produção em lote** para o domingo (`pce batch`)

### Impacto na retenção ★★★★☆
A luz e os FX dão o salto "parece um estúdio". A variedade de cenários e de vistas evita que o espetador sinta "já vi isto".

### Impacto na velocidade ★★★☆☆
No arranque é mais lento, por causa do trabalho de arte e das aprovações. Depois é muito rápido: a biblioteca cobre a maioria dos guiões sem desenhar nada novo. O lote de domingo prepara a semana.

### Dificuldade: Alta
Muito desenho novo, que tem de respeitar a Bíblia e o "toque", com várias rondas de aprovação.

### Prioridade: **P1**

### Critério de saída
- 7 ambientes aprovados (dia + noite)
- Vistas e 8 expressões aprovadas
- Pesos dos Scores recalibrados com dados reais (sem números inventados)

---

## v2.0 — Estúdio com agentes e aprendizagem

**Objetivo:** da ideia ao preview com o mínimo de trabalho manual, e um canal que **aprende** com cada vídeo publicado.

### Funcionalidades
- **Story Agent:** Viral Radar + Bíblia + catálogo → guião YAML + 3 títulos + teste de novidade (termina na P1)
- **Scene Director Agent:** escreve as intenções de cena e afina-as em ciclo fechado com as notas do preview (máx. 3 voltas)
- **Voice Agent:** escolhe o melhor take por fala (vozes fixas; só velocidade ±10%, pausas e ênfase)
- **Thumbnail Agent:** 3 capas a partir dos fotogramas com melhor Emotion Score e densidade visual
- **Publishing Agent:** metadados, horas fixas, etiqueta IA, verificação de duplicados. **Só publica depois de "OK SNN plataformas" no chat.** Nunca em tarefas agendadas
- **Máquina de estados do episódio** (`status.json`) com trincos e idempotência, para não repetir o erro dos duplicados do S06
- **Ciclo de aprendizagem:** métricas reais às 24 h e 7 dias → catálogo → propostas de novos pesos e de novos padrões de guião, sempre aprovadas pelo João
- **Testes A/B de departamentos** (ex.: uma câmara v2 só em alguns episódios)
- **Escala comprovada:** catálogo completo, cache partilhada, testes *golden* em cada versão, organização para 1000+ episódios

### Impacto na retenção ★★★★☆ (longo prazo)
O ganho não vem de um efeito novo, vem de **aprender com os números reais** e ajustar guiões, ritmo e planos episódio a episódio.

### Impacto na velocidade ★★★★★
O João passa a fazer o que só ele pode fazer: aprovar a ideia, o preview, o master e a publicação.

### Dificuldade: Muito alta
Exige coordenação, idempotência, segurança na publicação e dados suficientes para aprender.

### Prioridade: **P2**
Só faz sentido depois de a v1.2 provar que o motor faz bons episódios e de haver dados reais de pelo menos ~10 episódios.

### Critério de saída
- Um episódio completo, da ideia à P3, produzido pelos agentes, com todas as aprovações do João
- 0 publicações duplicadas
- Primeira recalibração feita com dados reais

---

## Aprovações do João necessárias ao longo do caminho

| Versão | Aprovação |
|---|---|
| v1.0 | "OK v1.1" (arquitetura) · decisão Blender (congelar como experimental?) |
| v1.2 | "OK MOTOR S05" para o piloto · P1–P3 |
| v1.5 | "OK cenário <id>" × 7 · "OK expressões <nome>" · "OK vistas" · novos pesos dos Scores |
| v2.0 | Ativação de cada agente · "OK SNN plataformas" continua obrigatório em cada publicação |

---

## Conselho de produção

**Não pares o canal enquanto o motor é construído.** A v1.0 e a v1.1 não melhoram os vídeos publicados. Proposta:
1. Enquanto se constroem a v1.0 e a v1.1, continua-se a publicar com o motor atual (S07 ou S05 v4 no formato antigo), já com os portões da v1.0 assim que existirem.
2. A partir da **v1.2**, todos os episódios novos saem do PCE.
3. A v1.5 e a v2.0 avançam em paralelo com a produção semanal, nunca no lugar dela.
