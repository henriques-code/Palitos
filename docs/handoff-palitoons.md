# active-memory handoff: Palitoons — Shorts animados de palitos

**Handoff #10** · 2026-11-24 · Lineage: #1 (data não registada): handoff inicial do projeto Palitos; #2 (2026-11-20): 20 guiões v2, produção completa do S02, skills, yutu + autorização do canal; #3 (2026-11-20): banner e configuração do YouTube, Instagram criado, TikTok bloqueado, auditoria de monetização, regra de conselheiro, cenários, biblioteca de sons (418) com Freesound; #4 (2026-11-20/21): revisão completa, sons escolhidos, GitHub/Notion, banner v3 + foto A, canal verificado, S02 v4/v5 em privado; #5 (2026-11-21): horário fixo, S02 agendado YouTube/Instagram, vidIQ ligado; #6 (2026-11-21): Gmail palitoons.tv, TikTok @palitoonstv, regra do domingo 15:00, skill growth-intelligence, público 13–34, regra de personagens novas; #7 (2026-11-22): S01 apagado, S03 produzido e agendado nas 3 plataformas, relatório "50 milhões"; #8 (2026-11-23): Viral Radar diário, análise do S03 (fraco), S05 "The quietest exam ever" v1→v3, sons de bufas CC0, piloto Blender, desvio para 3D e regresso ao 2D original com "toque" (rig_plus.py); #9 (2026-11-23): S04 agendado nas 4 plataformas, gancho B cancelado, regra Notion/GitHub só Palitoons, 3 tarefas de verificação; #10 (2026-11-23/24): S04 cancelado e apagado; "OK toque"; regras de realização/som/cenários (doc 06 + skills); skill de produção reescrita (portas P1–P3); S06 "StickBot got me 1M views" produzido e publicado nas 4 plataformas (duplicados limpos); folha de cálculo S06; sincronização Notion/Drive/GitHub; Google Drive para computador passou a sincronizar a pasta PALITOS; regra Google Drive só Palitoons

## 0. Instructions for Claude (read first)

You are continuing work from a previous chat. That chat is gone; this file is the complete context and the source of truth.

1. Read this whole file before replying.
2. Follow sections 3 (Style), 4 (Hard rules) and 5 (Corrections) in every reply, for the rest of this chat. They override your defaults.
3. Use the values in section 8 exactly. Never round, re-estimate, or "correct" them.
4. Do not suggest anything listed in section 7 (Changed / rejected) again unless the user brings it up.
5. Code word: Start every reply with exactly "Yes Boss!".
6. Your first reply: at most 5 lines covering the goal, the current state, and the next step (section 11). Mention any files from section 13 that were not attached. Ask the questions in section 12 if there are any. End with "Ready to continue with <next step>?" Then wait for the user's go.

## 1. Mission
- **Goal:** produzir, publicar e **monetizar** Shorts animados de humor com bonecos de palitos (canal **Palitoons**, @PalitoonsTV), em inglês, para público global 13–34 anos, no YouTube Shorts, TikTok, Instagram Reels e Facebook Reels.
- **Done looks like:** cada Short passa o QC e as 3 portas (P1 guião, P2 storyboard/animatic, P3 master), é aprovado pelo João e publicado à hora fixa; meta do canal **50 milhões de visualizações**; meta por vídeo 1M (nunca prometer).
- **Why it matters / context:** "Eu quero ganhar dinheiro". "não podemos repetir outro video mau". O João quer qualidade "super profissional".

## 2. About the user (as relevant to this work)
- João Paulo de Jesus Henriques, Almada (Portugal), empreendedor ("Casa Criativa"); programador Flutter autodidata. "o Português não é o melhor" → resumir para ele dar o OK. Vê os vídeos no telemóvel.
- PC Windows ("jo-ohenriques") com Claude desktop; pasta ligada `C:\Users\Joaop\PALITOS` (no device_bash: `$HOME/mnt/PALITOS`, Linux). Placa gráfica Intel UHD integrada.
- Google Drive para computador instalado (unidade G:); desde 24/11 ~15:34 sincroniza a pasta `C:\Users\Joaop\PALITOS` ("O meu portátil"). Antes disso NENHUMA pasta do PC estava a sincronizar.
- Usa GitHub (henriques-code), Notion, Chrome (Claude in Chrome), Meta Business Suite, TikTok Studio, vidIQ, Freesound. Blender 5.3 instalado mas não ligado.
- Outras contas TikTok do João (não usar): @pacocortes9, @paco9, @casa.criativa2, aquanautix.app.

## 3. Style & communication
- **Language:** português europeu nas respostas (sempre); conteúdo dos vídeos/contas (falas, títulos, legendas, CTA, hashtags) em inglês.
- **Tone:** direto, franco, de conselheiro; "quero que me digas a verdade direto e sem rodeios"; dizer sempre a melhor opção e alternativas ("não faças assim porque…, o melhor é…").
- **Reply length:** curto; resumir para o OK.
- **Formatting:** começar com "Yes Boss!"; listas curtas, tabelas para comparações, negrito nos pontos-chave; emojis com moderação.
- **Working style:** fazer o trabalho e mostrar; entregar vídeos/imagens na conversa e guardar no PC; questionário de opções para escolhas de gosto; OK explícito antes de produzir/publicar; ordens curtas ("podes avançar", "ponto de situação").
- **Avoid:** OneDrive; ficheiros de sistema do Windows; prometer visualizações; adivinhar menus; deixar sair vídeo fraco; bonecos ou cenários cortados; zooms grandes; inventar personagens novas; dizer "outra sessão" sem verificar.

## 4. Hard rules (word for word)
1. Palavra-código: começar todas as respostas com "Yes Boss!".
2. "não vamos alterar nada de personalidades, vamos manter tudo como está na bíblia" (Bíblia v1).
3. "manter sempre as mesmas personagens sem alterar nada, incluindo a voz de cada um".
4. Duração **15–22 s**.
5. "Bom Gancho logo no primeiro segundo do vídeo" e "no final remata com o melhor".
6. "Usa títulos simples e apelativos" (≤ 50 caracteres; dar 3 opções).
7. "Coloca uma chamada para ação no final ("Segue para mais", "Parte 2 amanhã", etc.)".
8. "Todos os videos têm de bater mais de 1 milhão de visualizações" → meta; nota viral ≥ 8; nunca prometer.
9. Armazenamento: PC `C:\Users\Joaop\PALITOS`, GitHub privado `henriques-code/Palitos`, Drive "Base de conhecimento" (+ pasta PALITOS sincronizada), Notion "Gestão do universo".
10. Publicar só com OK explícito no chat por vídeo e plataformas ("OK S06 todas"); nunca publicar em tarefas agendadas.
11. "não quero nada com o onedrive".
12. Nunca alterar ficheiros de sistema do Windows ("fica combinado").
13. "não vais misturar com escravos do sistema. Os palitos é um Projeto a Parte".
14. Só vozes gratuitas e open source (Kokoro; vozes fixas por personagem).
15. Não reproduzir a personagem do TheOdd1sOut (nem Alan Becker).
16. Nunca ler nem copiar `client_secret.json` nem `youtube.token.json`; chave Freesound em `PALITOS\.freeso\freesound_key.txt` nunca mostrar nem copiar.
17. Nunca escrever cartões nem palavras-passe; logins/OAuth/códigos são do João.
18. Nunca usar a skill `shorts-ricks-producao`.
19. Regra de conselheiro: "quero que me aconselhes sempre em todas as decisões que tomo … Tu és o meu mestre e conselheiro." · "Todo o trabalho que tu podes fazer, faz." · "tenta resumir para eu dar o ok" · "não quero que me escondas nada".
20. SFX só sintetizados em código ou CC0 com licença registada em `sons\sons_licencas.csv`; nunca sons em tendência do TikTok.
21. Horário: YouTube 21:00, Instagram (+Facebook) 22:00, TikTok 23:00 (Lisboa); agendamento em lote aos domingos 15:00.
22. Personagens novas só com justificação, ficha e "OK personagem <nome>"; preferir "dar um toque nas nossas personagens que já tinhamos".
23. Produção de episódio só com "OK MOTOR SNN".
24. Viral Radar: nunca inventar números ("sem dado"); nunca copiar personagens/guiões/diálogos/áudios; se os créditos vidIQ acabarem, dizer ao João e parar.
25. Enquadramento: corpo inteiro (~25–30% da altura); "não quero os bonecos cortados nem o senário e devemos de usar zoom pequenos" (≤ 5%); "Reações exageradas"; cenário com "Mais detalhe".
26. Estilo: **2D original melhorado** (rig.py + rig_plus.py) — sem 3D.
27. "no Notion o único projeto que tens de pesquisar é só Palitoons… no GitHub também só projeto Palitoons, mais projeto nenhum".
28. "Eu quero que seja tu a resolver. podes avançar" — não devolver tarefas ao João se o Claude as puder fazer.
29. Nunca publicar a mesma história duas vezes na mesma plataforma.
30. (23/11) Regra de realização/produção: "não cortar personagens , não cortar cenários . As personagens têm de se enquadrar dentro do cenário para se ver o boneco completo e o senário . Cada um deles têm de ter varias posses, costas de lado ,andar... Colocar movimento nos bonecos. Implementa estas regras para todos os videos . Cada senário criado e aprovado fica guardado para ser utilizado noutros videos . Manter sempre o mesmo modelo" → doc `docs\06_Regras_Realizacao_Enquadramento.md`.
31. (23/11) Som: "não vamos misturar sons tudo ao mesmo tempo , usar som em cada situação e quando possivel colocar sim musica baixa que se enquadre no video ou não" → um som por ação; música opcional, baixa (≈ −20 a −25 dB, ducking), no máximo ~metade dos episódios, só código ou CC0.
32. (24/11) Google Drive: "Claude só vais ter acesso ao projeto Criação , não tocas em mais ficheiro nem pasta que não seja referente a este projeto de animação para redes sociais , fica regra Google drive" → só PALITOS/Palitoons.
33. Não reenviar o mesmo pedido enquanto o Claude trabalha; para saber o estado dizer "ponto de situação" (conselho aceite após a dupla execução de 23/11).

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1–32 | (ver handoffs anteriores: Bíblia, OneDrive, −12 LUFS, S03 29 s, grandes planos, cenários cortados, Matchy, 3D, vidIQ, Blender, inglês, devolver tarefas) | mantêm-se |
| 33 | Storyboard S06 v1 com personagens sobrepostas | SC 0.95→0.88, reposicionadas, sofá mais estreito, sem ring light a flutuar |
| 34 | S06 P2 com porta "no chão" e monitor solto; bonecos sem boca a mexer no animatic | "coloca uma porta com tamanho normal , coloca o monitor em cima de um movel" (lip sync confirmado no render; animatic são quadros fixos) |
| 35 | Fala final "Me." soava "My." | mudar para "It was me." / legenda "It was ME." |
| 36 | Agendamento do S06 correu duas vezes → duplicados em todas as plataformas | apagar duplicados (MBS, TikTok), cópia YT TDuWArrIUAg privada; não reenviar pedidos |
| 37 | Disse que a duplicação era "outra sessão" | era a mesma sessão a correr duas vezes — verificar antes de afirmar |
| 38 | Assumiu que o Drive sincronizava o PALITOS | nenhuma pasta estava em "O meu portátil"; adicionada a PALITOS |
| 39 | (João tentou desinstalar o Drive) | não desinstalar; o problema era a pasta não estar adicionada |

## 6. Decisions
| Decision | Why |
|---|---|
| S04 "Never bet against Grandpa" cancelado e apagado em todas as plataformas | "apaga este video do agendamento" → "Todas, apagar tudo" |
| "OK toque": rig_plus.py aprovado (23/11) | OK do João |
| Skill `palitoons-producao` reescrita: portas P1 (guião + "OK MOTOR SNN") → P2 (storyboard + animatic) → P3 (master + QC) | "super profissional" |
| Skills novas/atualizadas: `palitoons-regras-shorts` (6b.1–8), `palitoons-cenarios`, `palitoons-sons` | regras 30–31 |
| S06 = ideia 1 do Viral Radar ("StickBot gets Lexi 1M views", Score 88) | "OK MOTOR S06" |
| S06 publicado nas 4 plataformas, capa A, sem música | "OK S06 todas" |
| Base de produção: `short05_v3.py` + rig_plus; zonas seguras x>940 e y>1600 livres | skill |
| Envio por Chrome: cópia "envio" 2-pass 1250k (< 3,8 MB) | limite do file_upload |

## 7. Changed / rejected
- S04 agendado → ❌ cancelado e apagado (23/11).
- ❌ Desinstalar o Google Drive (sem utilidade; faltava só adicionar a pasta).
- ❌ Maximizar a janela da app Drive (tamanho fixo de fábrica).
- S06 v1 ("Me." pouco percetível, dança discreta) → v2 ("It was ME.", dança com passos/saltinhos/7 poses).
- ❌ Ring light a flutuar no cenário; porta deitada no chão → porta normal; monitor solto → em cima de móvel.
- ❌ 3D, ❌ Grease Pencil, ❌ personagens novas, ❌ automação total por API, ❌ ferramentas pagas, ❌ repetir vídeo na mesma plataforma, ❌ OneDrive, ❌ legendas PT queimadas, ❌ gancho B fora de Trial Reel.

## 8. Data & facts (exact)
**Contas e IDs:** canal `UCJMF4J-rWmiDric9CTchKpg`; Notion "Gestão do universo" `41d39697-4f73-81b6-853a-f02f34dc080f`; Drive "Base de conhecimento" `1sInH8HcXtAH9nAmRmjpzD3hzhkMqMi0z`; Drive pasta sincronizada PALITOS `1-5q-_WW8MULa1zzcharP3FE8VciSRhXm`; Drive pasta S06 `140iG2xazW2zLqDlNjXStA5OwqbDllelB`; GitHub `henriques-code/Palitos` (clone cloud `/home/claude/palitos`); MBS business_id `1220343936988256`; Página Facebook ID `61596794613115`; tarefa domingo `trig_01Dp523xDXJe4o9S7d7NMBhz`.
**Tarefas S04 antigas:** `trig_01WhV2gdPZEhVtvPgqPNK9Xn` desativada; `trig_016tj…` (23:06, só verifica) ficou ativa (o apagar foi recusado).
**vidIQ:** 10 créditos restantes a 24/11 (renova 2026-12-04). Viral Radar diário 09:58 Lisboa → `docs\crescimento\virais-AAAA-MM-DD.md`.

**S06 "StickBot got me 1M views 📈" (v2, publicado 23/11/2026)**
| Plataforma | Estado | Link / ID |
|---|---|---|
| YouTube | público ~21:02; comentário "Would you be viewer #2? 👇" afixado | https://youtube.com/shorts/VfiF6ZRD_sE (cópia TDuWArrIUAg = PRIVADO) |
| Instagram | 22:01, etiqueta IA ligada | https://www.instagram.com/reel/DgGZ5x6zgGA/ |
| Facebook | 22:01, 1 Reel na página Palitoons; sem rótulo IA no MBS | — |
| TikTok | 23:00, rótulo IA, 32 views na 1.ª leitura | https://www.tiktok.com/@palitoonstv/video/7711483102954130710 |
- QC v2: 1080×1920, 30 fps, **18,37 s**, **−11,39 LUFS**, pico **−2,27 dBTP**, 0 silêncios > 0,7 s, Whisper 6/6, nota viral 9, Palitoons Score 88. Elenco Lexi Likes, StickBot, Olive. Sem música.
- Guião: Lexi "StickBot! One million views. NOW!" · StickBot "Command accepted." · contador 3 → 1.000.000 · Lexi "I'M FAMOUS!" · Olive entra "Cool. Who watched it?" · StickBot "Analyzing... Viewers: ONE." · "It was ME." · Lexi congela · CTA no monitor "BE VIEWER #2 · FOLLOW".
- Código: SC=0.88, FLOOR=1570, LX=515, BX=860, OX_END=185, DOORX=190, SCR=(328,560,460,330); porta 74,590 (220×570); cartaz #CONTENT; sofá turquesa.
- SFX (um por ação): bip, contador, pop, porta, zumbido, disco riscado, queda, notificação.
- Folha de cálculo "S06 — Publicação nas 4 plataformas": https://claude.ai/artifact/PHvuqh5LaL1XvTXR1e3bZc (pt-PT).
- GitHub commit `860bf4b` (short06_views.py, doc 06, S06/S04 metadados, legendas).

**S03 (análise 23/11):** YT 219 views · IG 504 · TikTok 124 · FB sem dado. Fraco: fotograma 0 sem personagem, 29 s.
**S05 "The quietest exam ever":** v3 produzida (18,47/19,47 s), não publicada; refazer v4 com rig_plus.

**Viral Radar 24/11** (`docs\crescimento\virais-2026-11-24.md`): ideias 1 "If you laugh, Matchy explodes 🔥" (88) · 2 "StickBot, stop me from gaming! 🎮" (84) · 3 "Matchy stubs his toe 🦶🔥" (80). Padrão "hallway" saturado — evitar.

**Lições de publicação:** Chrome file_upload ≤ 3,8 MB; MBS: intercetar `HTMLInputElement.prototype.click`, horas por foco JS + setas; TikTok Studio: hashtags primeiro, depois ctrl+Home e descrição; capa em "Editar a capa"; IA em "Mostrar mais"; verificação leve ~5 min.
**Computer use (Windows):** no seletor de pastas o sistema bloqueia escrever caminhos e entrar em `C:\Utilizadores` — passos assim ficam para o João.

**Ambiente cloud:** Kokoro em `/home/claude/models`; Rhubarb 1.14.0 em `/home/claude/rhubarb_dl/...` (SHA a9a9074862cff47b2d59b8bf399a678a3b0b74f9452ad6ad94cb292913dd8667); `gerar_vozes.falar(nome, texto, ficheiro)`; transcrever com `HF_HUB_DISABLE_XET=1`.

## 9. People, terms & names
- **People:** João — dono do canal, decide e aprova tudo.
- **Terms:** "OK SNN todas" = publicar; "OK MOTOR SNN" = produzir; "OK toque" = aprovado; "ponto de situação" = pedir estado; "feito Drive" = sincronização feita; "envio" = cópia leve para upload.
- **Personagens (EN) e vozes:** Matchy (am_fenrir, 01_Fosforo), Olive (bf_isabella, 02_Azeitona), Grandpa Stick (bm_lewis, 03_Avo), Gassy Gus (am_eric, 04_Bufas), StickBot (am_echo, 05_Palito_IA), Lagzilla (am_puck, 06_Gamer), Lexi Likes (af_nova, 07_Influencer).
- **Código:** `short06_views.py`, `short05_v3.py`, `rig.py`, `rig_plus.py`, `capa.py`, `cenarios.py`, `masterizar.py`, `transcrever.py`.
- **Skills:** `palitoons-producao`, `palitoons-regras-shorts`, `palitoons-publicacao`, `palitoons-cenarios`, `palitoons-sons`, `palitoons-viral-radar`, `palitoons-virais-do-dia`, `palitoonstv-growth-intelligence`.

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| S06 | publicado 4 plataformas | `shorts\S06_StickBot_Got_Me_1M_Views\v2\` | métricas às 24 h por ler |
| Cenário "estúdio da Lexi" | arquivado em parte | `cenarios_aprovados\estudio_lexi\` (ficha.md + referencia_dia.png) | faltam render noite e registo em cenarios.py / tabela da skill |
| S05 | v3, não publicado | `shorts\S05_The_Quietest_Exam_Ever\v3\` | fazer v4 com rig_plus + regras novas |
| S04 | cancelado e apagado | `S04_metadados.md` secção "CANCELADO (23/11/2026)" | — |
| Google Drive | pasta PALITOS a sincronizar desde 24/11 15:34 | Drive `1-5q-_WW8MULa1zzcharP3FE8VciSRhXm` | capas/srt/metadados do S06 já subiram; MP4 grandes ainda a subir |
| Notion | atualizado 24/11 | Gestão do universo | |
| GitHub | `860bf4b` | henriques-code/Palitos | este handoff por commitar |

## 11. Next steps
1. **Next action:** confirmar no Drive que os MP4 do S06 v2 (`Palitoons_S06_StickBot_Got_Me_1M_Views.mp4`, `envio_S06.mp4`) e v1 já subiram (pesquisa `'140iG2xazW2zLqDlNjXStA5OwqbDllelB' in ancestors and mimeType = 'video/mp4'`).
2. Ler métricas do S06 às 24 h nas 4 plataformas e comparar com S03; registar em `aprendizagens.csv`.
3. Completar o arquivo do cenário estúdio da Lexi (render noite + registo).
4. Próximo episódio: S05 v4 ou ideia 1 do Viral Radar 24/11 (Matchy, 88) — pedir "OK MOTOR SNN".

## 12. Open questions ⚠️
- Próximo episódio: S05 v4 ("The quietest exam ever") ou "If you laugh, Matchy explodes" (88)?
- Bloqueio fixo de agendamento (> 22 s, fotograma 0 sem cara + conflito, versão não aprovada)? (sim / não)

## 13. Re-attach checklist
Nothing to attach. Tudo está no PC (`C:\Users\Joaop\PALITOS`, pasta ligada), GitHub, Notion e Drive.

---
<sub>Audit: 13/13 sections · 33 rules · 39 corrections · 150 data points · secrets removed: none found · generated by active-memory</sub>
