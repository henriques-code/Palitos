# active-memory handoff: Palitoons — Episódio 6 (regras novas)

**Handoff #e6 (v3)** · 2026-11-30 · Lineage: handoff-palitoons.md (24/11, chat 5) e handoff #10 (24/11, chat 6): regras de produção e publicação; handoff-palitoons-e5.md (29/11, chat 1): S08 "Grandpa is NOT an NPC" v6, agora arquivado; #e6 (30/11, chat "Organização de chats do projeto"): regras novas de cenários (mínimo 3, profundidade), nomes repostos, numeração Episódio 1–5 confirmada no YouTube, guião do Episódio 6 e escolha do Trio A de cenários

## 0. Instructions for Claude (read first)

You are continuing work from a previous chat. That chat is gone; this file is the complete context and the source of truth.

1. Read this whole file before replying.
2. Follow sections 3 (Style), 4 (Hard rules) and 5 (Corrections) in every reply, for the rest of this chat. They override your defaults.
3. Use the values in section 8 exactly. Never round, re-estimate, or "correct" them.
4. Do not suggest anything listed in section 7 (Changed / rejected) again unless the user brings it up.
5. Code word: None active. If the user types /amcodeword, start every reply with the phrase they choose (default "Yes Boss!").
6. Your first reply: at most 5 lines covering the goal, the current state, and the next step (section 11). Mention any files from section 13 that were not attached. Ask the questions in section 12 if there are any. End with "Ready to continue with <next step>?" Then wait for the user's go.

## 1. Mission
- **Goal:** criar o **Episódio 6** do canal Palitoons (@PalitoonsTV), o primeiro feito só com as regras novas, para viralizar (alvo 9/10).
- **Done looks like:** guião aprovado → 3 cenários novos/aprovados no padrão de profundidade → vídeo final 15–22 s aprovado pelo João → publicado nas 4 plataformas com OK por plataforma.
- **Why it matters / context:** dos 5 episódios publicados, os curtos (17–20 s) com conflito simples e pergunta no fim são os que funcionam.

## 2. About the user (as relevant to this work)
- João Paulo de Jesus Henriques, Almada (Portugal), dono e decisor do canal Palitoons; marca Casa Criativa (projeto Palitos é separado dela).
- PC Windows com Claude desktop; pasta do projeto `C:\Users\Joaop\PALITOS` (nada no OneDrive).
- Vê os vídeos no telemóvel; quer resumos curtos para decidir depressa.

## 3. Style & communication
- **Language:** respostas em português europeu; todo o conteúdo dos vídeos (falas, títulos, legendas, CTA, descrições) em inglês.
- **Tone:** direto, opiniões francas e sem rodeios; dizer "a minha opinião" e os pontos fracos.
- **Reply length:** curto; tabelas para estado, comparações e guiões.
- **Formatting:** tabelas e listas curtas; emojis só nos títulos dos vídeos.
- **Working style:** propor opções com recomendação clara; pedir OK explícito antes de passos grandes; terminar com o OK que falta.
- **Avoid:** nomes em português para motor/indicadores (retirados); voltar a falar do BrandMark nos Episódios 1–5 ou se o CTA preto passa a padrão.

## 4. Hard rules (word for word)
1. **As regras completas estão no ANEXO A no fim deste ficheiro** (cópia integral de `claude/REGRAS_PALITOS.md`, 30/11/2026). São obrigatórias e valem sobre as instruções gerais em caso de conflito.
2. "os videos não podem ter menos de 3 cenários diferentes" (30/11/2026).
3. Imagem-modelo oficial: `PALITOS\docs\referencias\modelo_cenario_estudio_tv.png` ("inclui esta imagem nas regras como Ex: de modelo"). "Todos os cenários a partir de agora vão ser assim como na imagem com dimensão e profundidade Vira regra , seja Hospital , oficina o Evereste , quarto , supermercado, uma quinta , por do Sol" — padrão do Estúdio de TV (secção 5-A das regras): 4 camadas mínimo, ideal 6; perspetiva; foreground com parallax; letreiros legíveis; LIGHT_COMEDY com sombra de contacto; ≥1 elemento a mexer; estilo cartoon de traço grosso.
4. Numeração: "vamos a passar a chamar episodio 1 episódio 2,3.4,...." — Episódio 1, 2, 3… por ordem de publicação; "esquecer" os códigos S0x.
5. Nomes do motor e indicadores originais: PCE v1.0/v1.1/v1.2/v2.0-R, VP/SS/PQ, Story/Retention/Emotion/Sound/Life Director, Framing Guard, CAM_*, LIGHT_COMEDY ("quero que seja tudo reposto novamente aos originais").
6. Nada é publicado sem o OK do João no chat, por vídeo e por plataforma. Gastar dinheiro e ações irreversíveis também precisam de OK.
7. 15–22 s, frame 0 já em ação, loop obrigatório, pergunta no fim, CTA preto com letra amarela acima de y ≈ 1560, −12 LUFS, legendas grandes queimadas, logótipo PALITOONS no canto superior esquerdo (y < 110).
8. 7 personagens intocáveis (Matchy, Olive, Grandpa Stick, Gassy Gus, StickBot, Lagzilla, Lexi Likes), vozes Kokoro, mesmo rig (rig + rig_plus); personagens completas, nunca cortadas.
9. Cenário novo só entra na biblioteca com "OK cenário".
10. Um som por ação, sem sobreposições; música só em ~metade dos episódios.
11. Nunca alterar ficheiros de sistema do Windows; nada no OneDrive; fora de PALITOS só consultar.
12. "regra , atualizar notion , GitHub gogoole drive e comités" — no fim de cada bloco: Notion + commit/push GitHub (terminal do Windows, `core.autocrlf=input`) + Google Drive (pasta PALITOS) + docs do projeto.
13. "OK planos fechados" (30/11/2026): planos gerais como base (~60%), CAM_CLOSE até 1,5 s (~30%), CAM_EXTREME até 0,8 s em 1–2 picos (~10%), PUSH/PULL até 20%; nunca cortar cabeça, cara, mão com o objeto da piada nem nas articulações; cada cenário novo entra com plano geral (secção 5-B do Anexo A).

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1 | Pôs no guião do Episódio 6 os locais supermercado, hospital e Evereste | "esses cenário que eu dei foram exemplos , não para este episódio" — propor cenários próprios do episódio |
| 2 | Leu "passou a carvalho" como mudança de expressões e verificou o Emotion Director | Queria repor os nomes originais (Carvalho, Faísca, etc. → códigos técnicos) |
| 3 | Repôs também os códigos S0x nos episódios | Episódios passam a "Episódio 1, 2, 3…" e esquecer S09/S0x |
| 4 | Chamou "S09" ao próximo episódio | É o **Episódio 6** |

## 6. Decisions
| Decision | Why |
|---|---|
| Episódio 6 = "Matchy can't hide from smoke detectors 🔥🚨" (franquia Matchy Explodes + twist do Grandpa) | proposta de Claude 9/10; o João seguiu para os cenários |
| Cenários do Episódio 6 = **Trio A "Do dia a dia ao fim do mundo"**: cozinha da casa do Matchy → biblioteca silenciosa → fundo do mar | escolha do João |
| Mínimo 3 cenários por episódio, todos com profundidade | regra do João, 30/11 |
| Episódio 1–5 = vídeos já publicados; o 6 é o primeiro com as regras novas | decisão do João |
| "Grandpa is NOT an NPC" (antigo S08/E005, v6) não foi publicado → arquivado como ideia | nunca saiu; numeração nova |

## 7. Changed / rejected
- 1–2 cenários por episódio → mínimo 3 cenários (30/11)
- Nomes PT de 29/11 (Serração, Pinho/Cedro/Carvalho/Sobreiro, Faísca/Chama/Verniz, Porteiro, Maestro das Caras…) → nomes técnicos originais
- Códigos S02…S08/S09 → Episódio 1, 2, 3…
- Cenários supermercado/hospital/Evereste no Episódio 6 → Trio A (cozinha/biblioteca/fundo do mar)
- ❌ Trios B (quarto/sauna/igloo), C (aniversário/discoteca/praia ao pôr do sol), D (elevador/avião/Lua) — não escolhidos
- ❌ "Matchy vs. the PUSH door" (Viral Radar 30/11, 88) — substituída pela ideia dos detetores
- ❌ BrandMark nos Episódios 1–5 / CTA preto como pergunta — não voltar a levantar

## 8. Data & facts (exact)
**Episódios publicados (YouTube, lido a 30/11/2026):**
| Ep. | Título | Publicado | YouTube ID | Dur. | Views | Likes | Coment. |
|---|---|---|---|---|---|---|---|
| 1 | Pineapple on pizza at 3AM 🍍 | 21/11 | BifTdT0h2oM | 28 s | 1134 | 7 | 2 |
| 2 | Self-checkout vs. Matchy 🛒 | 22/11 | kmkSXAFkjng | 29 s | 232 | 0 | 1 |
| 3 | StickBot got me 1M views 📈 | 23/11 | VfiF6ZRD_sE | 19 s | 1188 | 9 | 1 |
| 4 | If you laugh, Matchy explodes 🔥 | 24/11 | F9BSANf5F7E | 17 s | 1422 | 3 | 1 |
| 5 | The quietest exam ever 🤫 | 29/11 | HR1V6bb2YTM | 20 s | 1421 | 15 | 1 |

**Canal:** YouTube channel ID UCJMF4J-rWmiDric9CTchKpg; conta Composio "palitoons". Horário (Lisboa): YouTube 21:00, Instagram 22:00 (Trial Reels A/B), TikTok 23:00, Facebook com o Instagram.

**Motor (PCE) no PC — `C:\Users\Joaop\PALITOS\motor-pce`, ramo `pce-arquitetura`:**
- Último commit `242eebf`; antes `fa05896`, `b0838ba`, `6691510` (v2.0-R), `e7a69ef` (v1.2 parte 2).
- 7 ficheiros modificados por gravar (rules.py, Episode.tsx, Fx.tsx, Overlays.tsx, Set3D.tsx, scenes/index.ts, types.ts) + não seguidos: `episodes/E005_avo_nao_e_npc.yaml`, `remotion/props_e005.json`, `npm_install.log`; `scenes/casa_avo.tsx` existe. Sem push no GitHub desde 24/11.
- Constantes: MIN_SCENES=3, MIN_SCENE_LAYERS=4, IDEAL_SCENE_LAYERS=6, MAX_VISUAL_STILL_S=2.0, MAX_SHOT_S 1,8.
- Render Remotion ~1 s/fotograma na nuvem (8–10 min para 18 s); no PC ~2 min por vídeo.
- Bibliotecas: 44 expressões (18 rig + 26 por parâmetros; 8 com desenho novo à espera de "OK expressões"), 158 poses (P0 89, P1 58, P2 11), catálogo de 100 cenários em 10 bairros (Stickville; `remotion/src/pce/library/scenes_catalog.json`): 94 planeados, 3 construídos no Remotion (biblioteca, cinema, campeonato) + casa_avo, 3 no PCE Python por portar (estudio_tv, sala_exame, estudio_lexi).
- Expressões nunca foram alteradas desde a v1.2 (rig.py e rig_plus.py iguais aos de `PALITOS\codigo`, só muda o fim de linha).

**Viral Radar 30/11:** relatório em `PALITOS\docs\crescimento\virais-2026-11-30.md`; vidIQ 10 créditos usados, restam 32, renovam a 04/12. Padrão menos saturado: objeto/física contra a personagem; saturado: pergunta → reviravolta (5.º dia).

## 9. People, terms & names
- **People:** João (dono do canal). Personagens: Matchy (fósforo, estrela ~70%), Olive, Grandpa Stick, Gassy Gus, StickBot, Lagzilla, Lexi Likes.
- **Terms & nicknames:** PCE = Palitoons Cinematic Engine; VP/SS/PQ = Viral Potential / Story Strength / Production Quality; Stickville = universo de 100 cenários; franquias: Matchy Explodes, Grandpa vs Machines, Life in Game Mode.
- **Names in use:** docs do projeto `claude/REGRAS_PALITOS.md`, `claude/DICIONARIO_PALITOS.md`, `claude/INDICE_CHATS.md`; skills `palitoons-virais-do-dia`, `palitoons-producao`, `palitoons-cenarios`, `palitoons-sons`, `palitoons-publicacao`, `palitoons-regras-shorts`; GitHub `henriques-code/Palitos`; Notion "PALITOS — Gestão do universo" (id 41d39697-4f73-81b6-853a-f02f34dc080f); câmaras CAM_HERO, CAM_CLOSE, CAM_EXTREME, CAM_TOP, CAM_SIDE, CAM_OVER_SHOULDER, CAM_PUSH, CAM_PULL, CAM_ORBIT, CAM_DUTCH.

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| REGRAS_PALITOS.md | final | projeto Claude | regras de 30/11 (3 cenários, 5-A profundidade, numeração Episódio N) |
| DICIONARIO_PALITOS.md | final | projeto Claude | tabela Episódio 1–5 + nomes originais |
| Memória do projeto | atualizada | areas/palitoons.md | nomes originais repostos |
| Guião Episódio 6 | rascunho | este ficheiro | refazer com o Trio A; falta "OK guião Episódio 6" |
| Cenários cozinha, fundo do mar | não começados | catálogo Stickville | construir no padrão 5-A, "OK cenário" cada um |
| Cenário biblioteca | construído | remotion/src/pce/scenes/biblioteca.tsx | verificar se cumpre o padrão 5-A |
| Notion | atualizado 30/11 | "Gestão do universo" | bloco "Atualização 30/11/2026" no topo |
| GitHub | sincronizado | `pce-arquitetura` commit ef45a04 (+ imagem-modelo) | push pelo terminal do Windows |
| Imagem-modelo de cenários | guardada | `docs\referencias\modelo_cenario_estudio_tv.png` (PC, GitHub, Drive) | referência obrigatória da secção 5-A |
| Pasta `shorts\E005_Grandpa_NOT_NPC` | arquivada | PC | ideia não publicada; não renomear sem pedido |
| Skill palitoons-virais-do-dia | desatualizada | skill | ainda propõe 1 cenário e nomes PT |

**Ideia do Episódio 6 (base aprovada para avançar com Trio A, a reescrever):**
- Título: *Matchy can't hide from smoke detectors 🔥🚨 #shorts* · 20 s · Matchy, Olive, Grandpa Stick.
- Conceito: o Matchy é fogo; em todo o lado há um detetor de fumo; foge para sítios cada vez mais absurdos; no último explode; twist: o Grandpa anda a instalá-los ("Safety first."); o Grandpa aparece escondido ao fundo nos cenários 1 e 2 (rewatch).
- Trio A: 1) **Cozinha da casa do Matchy** — só quer uma torrada, detetor apita, Olive aparece de toalha na cabeça ("AGAIN, Matchy?!"); 2) **Biblioteca silenciosa** — alarme dispara no meio do "SHHH", sprinklers, livros a voar; 3) **Fundo do mar** — desce num submarino de brinquedo, detetor colado a um peixe-balão, explode, a bolha de vapor dispara o submarino como foguete.
- Loop: o final volta à cozinha (frame 0). CTA: "Where should Matchy hide next? 👇".
- Scores previstos (versão anterior): Hook 9,5 · Curiosity 9 · Payoff 9 · Rewatch 9 · VP 9/10.

## 11. Next steps
1. **Next action:** reescrever o guião completo do Episódio 6 com o Trio A (título, ganchos A/B, guião por segundos, storyboard, câmaras, expressões, poses, cenários com 6 camadas, FX, SFX, descrição, hashtags, capa, análise de retenção) e pedir "OK guião Episódio 6".
2. Construir o cenário cozinha, mostrar ao lado da imagem-modelo para "OK cenário"; depois fundo do mar; rever a biblioteca no padrão 5-A.
3. Animar, render no PC, QC (−12 LUFS, 15–22 s, nada parado > 2 s), mostrar o vídeo final.
4. Publicação só com OK por plataforma; atualizar Notion.
5. Atualizar a skill palitoons-virais-do-dia às regras novas.

## 12. Open questions ⚠️
- Pôr do sol: criar como luz `LIGHT_SUNSET` reutilizável? (proposta sem resposta)

## 13. Re-attach checklist
- [ ] `modelo_cenario_estudio_tv.png`: imagem-modelo de todos os cenários (também em `PALITOS\docs\referencias\`).
- [ ] `handoff-palitoons-episodio-6.md`: este ficheiro (também em `PALITOS\docs\`).

---
<sub>Audit: 13/13 sections + Anexo A (regras completas) · 12 rules · 4 corrections · ~45 data points · secrets removed: none found · generated by active-memory</sub>

---

## ANEXO A — REGRAS PALITOS (cópia integral, 30/11/2026)

### REGRAS PALITOS ("OK regras", 29/11/2026; atualizado a 30/11/2026)

Em caso de conflito com as instruções gerais do projeto, vale esta lista. **Nomes:** episódios = **Episódio 1, 2, 3…** por ordem de publicação (5 publicados até 30/11/2026; o próximo é o Episódio 6, o primeiro feito só com estas regras). Motor, indicadores e departamentos usam os nomes originais (PCE v1.x/v2.0-R, VP/SS/PQ, Story Director…). Lista completa em DICIONARIO_PALITOS.md.

#### 1. Separação e acessos
- Palitos é um projeto único, separado de Casa Criativa, Aquanautix e Escravos do Sistema. Quatro sítios: Notion (PALITOS — Gestão do universo), Drive (Base de conhecimento), GitHub (henriques-code/Palitos, privado) e PC (C:\Users\Joaop\PALITOS).
- Fora de PALITOS: só consultar e copiar, nunca alterar nem apagar. Dentro: pode apagar-se duplicados e o desatualizado.
- **Regra de sincronização (30/11/2026): no fim de cada bloco de trabalho, atualizar os quatro sítios:**
  1. **Notion** — registar o que foi feito, decisões e próximo passo.
  2. **GitHub** — commit de todas as alterações com mensagem clara e push para `henriques-code/Palitos`. Nunca terminar um bloco com alterações por gravar. (Push feito pelo terminal do Windows; no `git add` usar `core.autocrlf=input` para não apanhar ficheiros só por causa das quebras de linha.)
  3. **Google Drive** — os ficheiros novos ficam na pasta `PALITOS` do PC, que sincroniza com o Drive; confirmar que entraram.
  4. **Docs do projeto Claude** (REGRAS, DICIONARIO, INDICE) quando mudam regras ou nomes.
  Segredos (chaves, tokens, `client_secret.json`, `youtube.token.json`, `.freeso`) nunca vão para o GitHub nem para o Notion.

#### 2. Os 9 mandamentos da viralidade
1. **Frame 0 já em ação:** cara, conflito e texto grande no ecrã. Zero apresentação. O que decide tudo é o espectador não deslizar nos primeiros 1–2 s.
2. **Loop obrigatório:** o último plano liga ao primeiro, ou a piada final obriga a rever o início.
3. **Franquias, não episódios soltos:** 3 formatos fixos que se repetem. O formato que ganhar recebe 3 episódios novos na mesma semana.
4. **Uma estrela:** o Matchy é a cara do canal (cerca de 70% dos episódios); os outros entram como par dele. O elenco de 7 mantém-se.
5. **Variedade de mundo (30/11/2026):** no mínimo 3 cenários diferentes por episódio, todos com profundidade (secção 5-A). A variedade vem dos cenários, das câmaras e dos cortes. Nada visualmente igual mais de 2 s.
6. **Aprovações por franquia:** o João aprova o modelo de cada franquia uma vez; em cada episódio aprova só o guião e o vídeo final. O animatic é automático (só vai ao João se a nota for baixa).
7. **Regra das 48 h:** ver "Visto vs. Deslizado" e a % vista. Abaixo da média do canal: corrigir ou matar o formato. Acima: duplicar.
8. **Comentários de propósito:** cada final deixa uma pergunta ou escolha. "Parte 2 amanhã" só quando a parte 2 existe.
9. **Meta de processo:** deslizes abaixo da média, mais de 80% visto, 1 franquia vencedora por mês. O milhão vem dos formatos vencedores.

#### 3. Canal e publicação
- Palitoons (@PalitoonsTV), inglês, público 13–34. Nenhum vídeo fraco sai.
- 1 episódio por dia sem falhar, com reserva de 7. Horário (Lisboa): YouTube 21:00, Instagram 22:00 (Trial Reels com 2 ganchos A/B), TikTok 23:00, Facebook com o Instagram. Agendamento aos domingos às 15:00.
- Nada é publicado sem o OK do João no chat, por vídeo e por plataforma. Gastar dinheiro e ações irreversíveis também precisam de OK.
- Numeração: Episódio 1, 2, 3… pela ordem de publicação (tabela no Dicionário).

#### 4. Elenco e vozes
- 7 personagens intocáveis: Matchy, Olive, Grandpa Stick, Gassy Gus, StickBot, Lagzilla, Lexi Likes. Personalidades da Bíblia v1. Vozes Kokoro aprovadas. Personagens novas só com ficha e "OK personagem <nome>". Mesmo modelo sempre (rig + rig_plus).

#### 5. Cada episódio
- 15–22 s, melhor piada no fim, CTA, título simples, −12 LUFS, legendas grandes queimadas no vídeo.
- **Marca do canal em todos os vídeos (29/11/2026):** logótipo PALITOONS (o mesmo da capa: pílula branca com contorno, palito e nome em Archivo Black) pequeno no canto superior esquerdo, acima da legenda (y < 110), durante o vídeo todo. Já está no PCE (BrandMark em Overlays.tsx). Os episódios 1–5 não a têm (decidido: não voltar a levantar).
- Caixa do CTA preta com letra amarela, sem tapar mãos nem corpo das personagens, acima de y ≈ 1560.
- Personagens completas (25–30% da altura) nos planos gerais; planos fechados só como na secção 5-B. Várias poses, movimento contínuo, reações exageradas. Cortes secos entre planos permitidos.
- **Mínimo de 3 cenários diferentes por episódio** (30/11/2026), todos no padrão da secção 5-A.
- Cenários da biblioteca com "OK cenário" na primeira utilização; depois reutilizam-se sempre.
- Som: um som por ação, sem sobreposições, biblioteca com licenças; música baixa e só em cerca de metade dos episódios.

#### 5-A. Padrão de cenários com profundidade (30/11/2026)

##### Imagem-modelo oficial (exemplo de referência)
**Ficheiro:** `PALITOS\docs\referencias\modelo_cenario_estudio_tv.png` (também no GitHub em `motor-pce/docs/referencias/` e no Google Drive pela pasta PALITOS). 768×1376, vertical.
É o **exemplo de modelo** para todos os cenários: Estúdio de TV da Lexi Likes, com a Olive (prancheta e café), a Lexi (microfone LIVE e ring light) e o StickBot (na mesa de mistura).

**O que a imagem tem e todos os cenários têm de ter (por camada):**
| Camada | No modelo (estúdio de TV) | Equivalente noutro local |
|---|---|---|
| L1 Fundo | parede do fundo com ecrã gigante "LEXI LIKES • LIVE BROADCAST / 10,000,000 VIEWS!" e timeline de edição | horizonte, céu, montanhas, parede do fundo |
| L2 Lados/perspetiva | paredes laterais com monitores de gráficos (esq.) e quadro SHOOT/EDIT/SCHEDULE com post-its, prateleira com troféus e cartaz da Lexi (dir.) | paredes, prateleiras, árvores, prédios a recuar |
| L3 Teto/topo | estrutura de truss com projetor aceso, cabos pendurados, letreiros néon "ON AIR" e "STUDIO A" | teto, candeeiros, nuvens, céu com elementos |
| L4 Chão | azulejo em perspetiva com linhas de fuga, cabos pelo chão, sombra de contacto debaixo de cada personagem | tábuas, relva, neve, passeio, areia |
| L5 Personagens e adereços médios | 3 personagens inteiras + mesa de mistura, cadeira, computador | a ação do episódio |
| L6 Foreground | câmara REC em tripé, microfone boom, guião na mesa, caneca, cabos — grandes, junto à câmara | carrinho de compras, bancada, ramos, rochas |
| L7 Atmosfera e movimento | papéis a voar, linhas de movimento, brilho do néon e do projetor, ecrãs a mexer | vapor, pó, neve, luz a piscar, bolhas |

##### Regras
**Todos os cenários, sem exceção, seguem este modelo:** um mundo com dimensão e profundidade, não um fundo plano. Vale para qualquer local: hospital, oficina, Evereste, quarto, supermercado, quinta, pôr do sol, cozinha, biblioteca, fundo do mar, estúdio, escola, rua, etc.
- **Camadas:** mínimo 4, ideal 6–7 (como na tabela).
- **Perspetiva:** linhas de fuga claras; paredes ou terreno que recuam; chão com padrão em perspetiva; teto ou céu com elementos.
- **Foreground:** objetos grandes junto à câmara, parcialmente fora de foco, para dar parallax.
- **Detalhe de contar história:** letreiros, ecrãs e cartazes legíveis que reforçam o tema e a piada (no modelo: ON AIR, STUDIO A, 10,000,000 VIEWS, 10M GOAL, SCRIPT).
- **Densidade:** cenário cheio de pormenores de "easter egg" (troféus, post-its, canecas, cabos) — recompensa quem revê.
- **LIGHT_COMEDY:** key light nas personagens, fundo ligeiramente mais escuro, rim light subtil, sombra de contacto, cores saturadas; luzes de cena visíveis (néon, projetor, ecrãs).
- **Movimento ambiente:** pelo menos 1 elemento do cenário mexe-se.
- **Estilo:** traço grosso preto e limpo, cores vivas, cartoon como no modelo; as personagens destacam-se sempre do fundo.
- **Ecossistema:** cada local é criado uma vez, guardado na biblioteca (Stickville) com variantes e reutilizado em muitos episódios.
- **Os 3 cenários de cada episódio:** lugares claramente diferentes entre si (interior/exterior, cor dominante diferente).
- **Aprovação:** antes do "OK cenário", mostrar o cenário novo lado a lado com a imagem-modelo.

#### 5-B. Planos e câmara ("OK planos fechados", 30/11/2026)
Substitui a regra antiga "zoom ≤ 5% e proibidos grandes planos". Os planos fechados são a pontuação da piada; o plano geral é a base.

| Plano | Quando | Duração máx. | Peso no vídeo |
|---|---|---|---|
| **Geral** (CAM_HERO, CAM_TOP, CAM_SIDE, CAM_OVER_SHOULDER, CAM_ORBIT, CAM_DUTCH): corpo inteiro + cenário | base, situação, entrada em cada cenário novo | sem limite | ~60% |
| **Médio** (CAM_CLOSE): da cintura para cima | diálogo e reações | 1,5 s | ~30% |
| **Grande plano** (CAM_EXTREME): só a cara | 1–2 picos por vídeo (choque, punchline) | 0,8 s | ~10% |
| **CAM_PUSH / CAM_PULL** | crescendo antes da piada, revelação | zoom até 20% | — |

Limites que não mudam:
- Nunca cortar a cabeça nem a cara; nunca cortar a mão que segura o objeto da piada.
- Nunca cortar nas articulações (pescoço, joelhos, tornozelos): o corte é na cintura ou no peito.
- Cada cenário novo entra sempre com um plano geral (o espectador tem de perceber onde está).
- Frame 0: plano médio com cara + conflito; logo a seguir um geral.
- Logótipo, legenda e CTA sempre nas zonas seguras (nada em x > 940 nem abaixo de y ≈ 1600).
- O Framing Guard do PCE aplica estes limites; os planos gerais continuam sem nada cortado.

#### 6. Motor (PCE — Palitoons Cinematic Engine)
- Existe para a retenção. Retenção vence visual; história forte > animação bonita; publicação consistente > perfeccionismo.
- Duas frentes (aprender e produzir); nada atrasa a produção. Render no Remotion. 3D/Blender arquivado.
- O João vê só 3 indicadores: Viral Potential (VP), Story Strength (SS) e Production Quality (PQ).
