# active-memory handoff: Palitoons — Shorts animados de palitos

**Handoff #8** · 2026-11-23 · Lineage: #1 (data não registada): handoff inicial do projeto Palitos; #2 (2026-11-20): 20 guiões v2, produção completa do S02, skills, yutu + autorização do canal; #3 (2026-11-20): banner e configuração do YouTube, Instagram criado, TikTok bloqueado, auditoria de monetização, regra de conselheiro, cenários, biblioteca de sons (418) com Freesound; #4 (2026-11-20/21): revisão completa, sons escolhidos, GitHub/Notion, banner v3 + foto A, canal verificado, S02 v4/v5 em privado; #5 (2026-11-21): horário fixo, S02 agendado YouTube/Instagram, vidIQ ligado; #6 (2026-11-21): Gmail palitoons.tv, TikTok @palitoonstv, regra do domingo 15:00, skill growth-intelligence, público 13–34, regra de personagens novas; #7 (2026-11-22): S01 apagado, S03 produzido e agendado nas 3 plataformas, relatório "50 milhões"; #8 (2026-11-23): Viral Radar diário, análise do S03 (fraco), S05 "The quietest exam ever" v1→v3, sons de bufas CC0, piloto Blender, desvio para 3D (7 personagens 3D) e regresso ao 2D original com "toque" (rig_plus.py)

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
- **Done looks like:** cada Short passa o QC, é aprovado pelo João e publicado à hora fixa; meta do canal **50 milhões de visualizações**; meta por vídeo 1M (nunca prometer).
- **Why it matters / context:** "Eu quero ganhar dinheiro". 23/11: "não podemos repetir outro video mau". O João acha os vídeos atuais "muito básicos sem cuidado de construção" e quer qualidade profissional.

## 2. About the user (as relevant to this work)
- João Paulo de Jesus Henriques, Almada (Portugal), empreendedor ("Casa Criativa"); programador Flutter autodidata. "o Português não é o melhor" → resumir para ele dar o OK. Vê os vídeos no telemóvel.
- PC Windows ("jo-ohenriques") com Claude desktop; pasta ligada `C:\Users\Joaop\PALITOS` (no device_bash: `$HOME/mnt/PALITOS`, Linux). Placa gráfica Intel UHD integrada (sem NVIDIA).
- Blender **5.3** instalado em `C:\Program Files\Blender Foundation\Blender 5.3` mas **não ligado** ao conector (ver 12).
- Usa GitHub (henriques-code), Google Drive (Drive para computador, unidade G:), Notion, Chrome (Claude in Chrome), Meta Business Suite, TikTok Studio, vidIQ, Freesound.
- Outras contas TikTok do João (não usar): @pacocortes9, @paco9, @casa.criativa2, aquanautix.app.

## 3. Style & communication
- **Language:** português europeu nas respostas; conteúdo dos vídeos/contas (falas, títulos, legendas, CTA, hashtags) em inglês.
- **Tone:** direto, franco, de conselheiro; "quero que me digas a verdade direto e sem rodeios"; dizer sempre a melhor opção e alternativas.
- **Reply length:** curto; resumir para o OK.
- **Formatting:** listas curtas, tabelas para comparações, negrito nos pontos-chave; emojis com moderação.
- **Working style:** fazer o trabalho e mostrar ("cria e cola aqui para verificação"); entregar imagens/vídeos na conversa e guardar no PC; quando há escolhas de gosto, usar questionário de opções (o João pediu "pergunta … com um questionário de opções para poder escolher"); OK explícito antes de publicar ou produzir episódio; ordens curtas ("podes avançar", "surpreende-me").
- **Avoid:** OneDrive; ficheiros de sistema do Windows; prometer visualizações; adivinhar menus; deixar sair vídeo fraco; bonecos ou cenários cortados; zooms grandes; inventar personagens novas.

## 4. Hard rules (word for word)
1. Palavra-código: começar todas as respostas com "Yes Boss!".
2. "não vamos alterar nada de personalidades, vamos manter tudo como está na bíblia" (Bíblia v1).
3. "manter sempre as mesmas personagens sem alterar nada, incluindo a voz de cada um".
4. Duração **15–22 s** (aprovado 22/11; antes "entre 15 e 45 segundos").
5. "Bom Gancho logo no primeiro segundo do vídeo" e "no final remata com o melhor".
6. "Usa títulos simples e apelativos" (≤ 50 caracteres; dar 3 opções).
7. "Coloca uma chamada para ação no final ("Segue para mais", "Parte 2 amanhã", etc.)".
8. "Todos os videos têm de bater mais de 1 milhão de visualizações" → meta; nota viral ≥ 8; nunca prometer.
9. Armazenamento "sem folga": PC `C:\Users\Joaop\PALITOS`, GitHub privado `henriques-code/Palitos`, Drive "Base de conhecimento", Notion "Gestão do universo".
10. Publicar só com OK explícito no chat por vídeo e plataformas ("OK S05 todas"); nunca publicar em tarefas agendadas.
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
22. Personagens novas só com justificação, ficha e "OK personagem <nome>". 23/11: "vamos perder tempo em criar novas personagens , penso que é um erro , o que vamos fazer é dar um toque nas nossas personagens que já tinhamos".
23. Produção de episódio só com "OK MOTOR SNN" (o João também aceitou "podes avançar" para o S05).
24. Viral Radar (tarefa agendada): nunca inventar números ("sem dado"); nunca copiar personagens/guiões/diálogos/áudios; se os créditos vidIQ acabarem, dizer ao João e parar.
25. Enquadramento (23/11, questionário): personagens de corpo inteiro "Como na v2" (~25–30% da altura); câmara: "não quero os bonecos cortados nem o senário e devemos de usar zoom pequenos"; movimento: "Reações exageradas" + "Sentados nas carteiras"; cenário: "Mais detalhe".
26. "não quero senários cortados como já mencionei antes".
27. Estilo: **2D original melhorado** (escolha de 23/11 no questionário) — sem 3D.

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1–23 | (ver handoffs anteriores: Bíblia, OneDrive, −12 LUFS, Notion, menus TikTok, capas, S01 apagado, etc.) | mantêm-se |
| 24 | S03 publicado com 29 s e abertura sem personagem | Regra 15–22 s e conflito no fotograma 0 ("não podemos repetir outro video mau") |
| 25 | S05 v1 com grandes planos: bonecos "muito grandes … cortados a meio do cenário" | "bonecos mais pequenos e bem introduzidos no cenário, quero ver bem o senário … as expressões e movimentos" |
| 26 | S05 v2 com cenário recortado pelo zoom | "não quero senários cortados como já mencionei antes"; "mais profissionais estão muito básicos sem cuidado de construção" |
| 27 | Matchy 3D com tronco preto, calças e chama em cone | "tronco, coloca cor de madeira mais escura do q o pescoço, as calças retira e coloca uns calções laranja as pernas a vista da cor do pescoço, a chama perfeita" (aplicado também ao Matchy 2D) |
| 28 | Criou 7 personagens 3D novas | "dar um toque nas nossas personagens que já tinhamos" → 2D original melhorado |
| 29 | Disse "Gastei 30 créditos vidIQ hoje … restam 50" | Real: 50 gastos, **30 restantes** (confirmado por vidiq_balance) — avisar o João |
| 30 | Disse que o Blender ficava ligado com `setx BLENDER_PATH` | Depois de o João dizer "Ligado", os dois modos continuaram a falhar |

## 6. Decisions
| Decision | Why |
|---|---|
| Estilo final: 2D original (rig.py) + "toque" (`rig_plus.py`) | escolha do João (questionário) |
| Matchy: tronco e braços madeira escura `#B9783F` com veios, calções laranja `#FF8A1F`, pernas cor do pescoço, chama cartoon com 3 línguas | pedido do João (falta "OK toque") |
| Enquadramento: corpo inteiro ~25–30% da altura, nada cortado, zoom máx. 5% | questionário |
| S05 = "The quietest exam ever" (Gus + Olive + StickBot), opção A | "vamos apontar para opção A" |
| Bufas: sons CC0 do Freesound, cartoon, nunca nojentos ("molhados/juicy" excluídos) | pedido do João + Bíblia |
| Produção do piloto/3D feita na cloud com bpy 5.3 (o Blender do PC não liga) | técnica |

## 7. Changed / rejected
- ❌ 3D (Blender, 7 personagens 3D cel-shading, `palitoons3d.py`, `palitoons3d_v2.py`) → arquivado; "acabou a regra do 2D" foi revertido no mesmo dia → 2D original melhorado.
- ❌ Grease Pencil no Blender 5.3 (materiais passaram a nós; cores não saíam) → curvas vetoriais (só no piloto).
- ❌ Criar personagens novas / redesenhar o elenco.
- S05 v1 (grandes planos) → v2 (corpo inteiro, SC 1.0) → v3 (sala nova inteira, sentados, zoom ≤ 5%) → próximo: v4 com `rig_plus`.
- Viral Radar: recomendação do dia "Lexi asks Grandpa for a life hack" (86) → o João escolheu a opção A do Gus (84) para o S05.
- Mantêm-se os de #7: ❌ automação total por API, ❌ ferramentas pagas, ❌ repetir vídeo na mesma plataforma, ❌ OneDrive, ❌ legendas PT queimadas.

## 8. Data & facts (exact)
**Contas e IDs** (inalterados): canal `UCJMF4J-rWmiDric9CTchKpg`; Notion "Gestão do universo" `41d39697-4f73-81b6-853a-f02f34dc080f`; Drive `1sInH8HcXtAH9nAmRmjpzD3hzhkMqMi0z`; GitHub `henriques-code/Palitos` (o remoto indica a nova localização `https://github.com/henriques-code/Palitos.git`); tarefa domingo `trig_01Dp523xDXJe4o9S7d7NMBhz`; Página Facebook ID `61596794613115`.
**vidIQ:** 30 créditos a 23/11 (renova 2026-12-04T15:32Z, máx. 150). Viral Radar = ~10 créditos/dia.
**Tarefa agendada Viral Radar diário** (09:58 Lisboa): guarda `docs\crescimento\virais-AAAA-MM-DD.md`, resumo no topo do Notion, mensagem a terminar com "OK motor SNN para avançar?".

**Viral Radar 23/11** (`docs\crescimento\virais-2026-11-23.md`): padrões = pergunta/entrevista no segundo 0 → revelação absurda (4 vídeos); "walking down the hallway" (4); dupla em conflito (3). Ideias: Lexi/Grandpa life hack 86 · Quietest exam (Gus) 84 · StickBot vs Matchy 82.

**S03 "Unexpected Item" (análise ~14 h, 23/11 ~11:40 UTC)**
| Plataforma | Views | Gostos |
|---|---|---|
| YouTube kmkSXAFkjng | 219 | 0 (1 comentário do canal) |
| Instagram DgDwsJGhNOb | 504 | 6 |
| TikTok 7711027480328506646 | 124 | 2 |
| Facebook | sem dado (Chrome desligado) | — |
- Muito mal: fotograma 0 = ecrã da máquina sem personagem; 29 s (regra 15–22). Mal: setup 0–6 s, barrigas 0:13–0:15 e 0:20–0:23, CTA de ecrã inteiro sem loop. Registado em `docs\crescimento\aprendizagens.csv` (4 linhas S03).
- Bloqueio proposto (sem resposta do João): não agendar se > 22 s, se o fotograma 0 não tiver cara + conflito, ou se não for a versão final aprovada.

**S05 "The quietest exam ever"** — guião (A): Olive "One sound... and we all fail." · StickBot "Silence level: perfect." · GRRRUMBLE · SQUEAK · StickBot "Source: chair." · 0:03…0:01 · StickBot "Exam over." · Gus "I did it!" (salta) · PFFRRRT (aterra na cadeira) · StickBot "Sound detected. Everyone fails." · Olive "Wow." · CTA "COULD YOU HOLD IT? COMMENT YES or NO ▼" + "RETAKE 0:20" (loop).
| Versão | Duração A / B | LUFS / dBTP (A; B) | Pasta |
|---|---|---|---|
| v1 | 18,47 / 19,47 s | −11,59 / −2,64 ; −11,28 / −1,38 | `shorts\S05_The_Quietest_Exam_Ever\` |
| v2 | igual | igual | `...\v2\` |
| v3 | 18,47 / 19,47 s | −11,60 / −2,64 ; −11,29 / −1,38 | `...\v3\` |
- Whisper 7/7. Títulos: "The quietest exam ever 🤫" (preferido), "One sound and everyone fails", "Never celebrate too early 😬". Fixado: "Could you hold it? YES or NO 👇". Hashtags #stickman #animation #palitoons #exam #comedy. Nota viral 9; Palitoons Score 84.
- Ganchos: A = close/plano do Gus a inchar + timer 0:20 + faixa "ONE SOUND = EVERYONE FAILS"; B = 1 s de imagem "⚠ WARNING ⚠" + "BELLY PRESSURE" + alarme.

**Sons novos (Freesound CC0, em `sons\bufas`, `sons\barriga`, `sons\cadeiras`, registados no CSV):** bufas 446000, 445998, 445999 (Breviceps), 523467 (TV_LING), 26793 (Walter_Odington), 398284 Whoopee Cushion (FlashTrauma), 97979 Raspberry (oldedgar), 241000 (DSISStudios); barriga 447911 (Breviceps), 618147 (AddictPunk), 811612 (DieUntergang); cadeiras 232240, 232232 (lezaarth). Punchline do S05 = 398284 + 446000.

**rig_plus.py (toque, 23/11):** traço variável (contorno desviado +3,+5), sombra + rim light + brilho na cabeça; pescoço com luz; membros com volume; mãos com 3 dedos + polegar (open/fist/point, orientadas pelo antebraço); expressões novas: fakecalm, pop, deadpan, smug, crying, sleepy, determined, disgusted, love, shocked, pout; bocas novas flat, grit_smile, smirk_big, cry, grimace, pout; braços novos hips, write, clench, nose, think, both_up, run_f, run_b, hold; pernas com joelho sit_front, crouch, kick, stand_k; `walk_legs(t)` / `walk_arms(t)`. Uso: `import rig` e depois `import rig_plus`.

**Ambiente cloud (para render):** modelos Kokoro em `/home/claude/models` (kokoro-v1.0.onnx, voices-v1.0.bin); Rhubarb em `/home/claude/rhubarb_dl/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb`; `pip install kokoro-onnx soundfile faster-whisper bpy` (bpy = 5.3.0); EEVEE precisa de `xvfb-run -a -s "-screen 0 1280x1024x24"`; transcrever com `HF_HUB_DISABLE_XET=1`; SONS a partir de `/mnt/user-data/uploads/PALITOS/sons` (stage dos ficheiros necessários). Render ~40 s/imagem no Blender; SVG ~8 blocos em paralelo.

## 9. People, terms & names
- **People:** João — dono do canal, decide e aprova tudo.
- **Terms:** "OK SNN todas" = publicar; "OK MOTOR SNN" = produzir; "OK toque" = aprovar o toque nas personagens; "capa C" = Matchy vs. máquina; "toque" = melhorias sem mudar o desenho.
- **Personagens (EN):** Matchy, Olive, Grandpa Stick, Gassy Gus, StickBot, Lagzilla, Lexi Likes.
- **Código:** `short05_exam.py` (v1/v2), `short05_v3.py`, `rig_plus.py`, `blender_piloto_gus.py`, `palitoons3d.py`, `palitoons3d_v2.py`, `teste3d.py` (3D arquivado).
- **Skills:** `palitoons-viral-radar`, `palitoons-regras-shorts`, `palitoons-producao`, `palitoons-publicacao`, `palitoons-cenarios`, `palitoons-sons`, `palitoonstv-growth-intelligence`.

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| Toque nas 7 personagens | à espera do OK | `PALITOS\folhas\toque\` (antes/depois, expressões, poses) · `codigo\rig_plus.py` · GitHub 3cfddcd | inclui Matchy novo |
| S05 | v3 produzida, não publicada | `shorts\S05_The_Quietest_Exam_Ever\v3\` · `codigo\short05_v3.py` · GitHub bf5becc | refazer como v4 com rig_plus |
| S04 "Never bet against Grandpa" | produzido, não publicado | `shorts\S04_Never_Bet_Against_Grandpa\` | espera "OK S04 todas" |
| S03 | publicado, fraco | análise em aprendizagens.csv | — |
| Piloto Blender | feito | `shorts\PILOTO_Blender\` · GitHub d074563 | arquivado |
| Personagens 3D | arquivado | `PALITOS\personagens_3d\` · GitHub 0f3c224, 3fe7200 | não usar |
| Notion | atualizado 23/11 | Gestão do universo | |
| Skill palitoons-regras-shorts | ok | — | continua "Sem 3D" (correto) |

## 11. Next steps
1. **Next action:** receber o veredicto do João sobre o toque ("OK toque" ou ajustes personagem a personagem).
2. Refazer o S05 (v4) com `rig_plus` + sala de aula da v3 (sentados, corpo inteiro, zoom ≤ 5%, reações exageradas), ganchos A/B, QC completo, mostrar ao João.
3. Andar de lado mais marcado no rig (o de frente é discreto).
4. Pedir decisão sobre o bloqueio de QC e publicar S04/S05 só com OK.

## 12. Open questions ⚠️
- Aprova o toque nas 7 personagens e o novo Matchy? ("OK toque" / ajustes)
- Bloqueio fixo de agendamento (> 22 s, fotograma 0 sem cara + conflito, versão não aprovada)? (sim / não)
- Blender no PC continua sem ligar (BLENDER_PATH não lido; add-on MCP porta 9876 não ativo). Ainda interessa? (sim, ajudar / não, 2D chega)
- Facebook e retenção do S03 no Studio ficaram sem dado (Chrome desligado).

## 13. Re-attach checklist
Nothing to attach. Tudo está no PC (`C:\Users\Joaop\PALITOS`, pasta ligada), GitHub, Notion e Drive.

---
<sub>Audit: 13/13 sections · 27 rules · 30 corrections · 120 data points · secrets removed: none found (nenhuma chave ou palavra-passe incluída) · generated by active-memory</sub>
