# active-memory handoff: Palitoons — Shorts animados de palitos

**Handoff #3** · 2026-11-20 · Lineage: #1 (data não registada): handoff inicial do projeto Palitos; #2 (2026-11-20): 20 guiões v2, produção completa do S02, skills, yutu + autorização do canal; #3 (2026-11-20): banner e configuração do YouTube, Instagram criado, TikTok bloqueado, auditoria de monetização, regra de conselheiro, cenários, biblioteca de sons (418) com Freesound

## 0. Instructions for Claude (read first)

You are continuing work from a previous chat. That chat is gone; this file is the complete context and the source of truth.

1. Read this whole file before replying.
2. Follow sections 3 (Style), 4 (Hard rules) and 5 (Corrections) in every reply, for the rest of this chat. They override your defaults.
3. Use the values in section 8 exactly. Never round, re-estimate, or "correct" them.
4. Do not suggest anything listed in section 7 (Changed / rejected) again unless the user brings it up.
5. Code word: Start every reply with exactly "Yes Boss!".
6. Your first reply: at most 5 lines covering the goal, the current state, and the next step (section 11). Mention any files from section 13 that were not attached. Ask the questions in section 12 if there are any. End with "Ready to continue with <next step>?" Then wait for the user's go.

## 1. Mission
- **Goal:** produzir, publicar e **monetizar** Shorts animados de humor com bonecos de palitos (canal **Palitoons**, @PalitoonsTV), em inglês, para público global 13–45 anos, no YouTube Shorts, TikTok e Instagram Reels.
- **Done looks like:** cada Short passa o QC, é aprovado pelo João e publicado nas 3 plataformas com título simples, capa e chamada para ação; contas dentro das regras de monetização de cada plataforma.
- **Why it matters / context:** "Eu quero ganhar dinheiro". Meta de 1M de visualizações por vídeo (nunca prometer).

## 2. About the user (as relevant to this work)
- João Paulo de Jesus Henriques, Almada (Portugal), empreendedor, marca "Casa Criativa"; programador Flutter autodidata.
- PC Windows com Claude desktop; pasta ligada `C:\Users\Joaop\PALITOS` (no device_bash: `$HOME/mnt/PALITOS`). Browser preferido: Claude in Chrome.
- Usa Claude Code no PC, GitHub (henriques-code), Google Drive, Notion, Chrome; tem conta no Epidemic Sound e no Freesound.
- "o Português não é o melhor" → resumir para ele dar o OK.

## 3. Style & communication
- **Language:** português europeu nas respostas; conteúdo dos vídeos e das contas (falas, títulos, bios, CTA) em inglês.
- **Tone:** direto, franco, de conselheiro: "não faças assim porque…, a melhor maneira é assim…", sempre com alternativas.
- **Reply length:** curto; resumir para o OK.
- **Formatting:** tabelas e listas curtas; emojis com moderação (✅ ❌ ⚠️).
- **Working style:** fazer todo o trabalho possível sem pedir licença em passos reversíveis; pedir OK explícito antes de publicar ou de ações irreversíveis; o João dá ordens curtas ("ok", "avança", "verifica"). Quando pede "Crie uma planilha a partir da sua última resposta", fazer um artefacto Sheets novo.
- **Avoid:** OneDrive; ficheiros de sistema do Windows; alterar personagens/vozes; prometer visualizações; descargas em massa do Freesound.

## 4. Hard rules (word for word)
1. Palavra-código: começar todas as respostas com "Yes Boss!".
2. "não vamos alterar nada de personalidades, vamos manter tudo como está na bíblia" (Bíblia v1).
3. "manter sempre as mesmas personagens sem alterar nada, incluindo a voz de cada um".
4. Vídeos "entre 15 e 45 segundos".
5. "Bom Gancho logo no primeiro segundo do vídeo" e "no final remata com o melhor".
6. "Usa títulos simples e apelativos" (≤ 50 caracteres; dar 3 opções).
7. "Coloca uma chamada para ação no final ("Segue para mais", "Parte 2 amanhã", etc.)".
8. "Todos os videos têm de bater mais de 1 milhão de visualizações" → meta; nota viral ≥ 8; nunca prometer.
9. Armazenamento "sem folga": PC `C:\Users\Joaop\PALITOS`, GitHub privado `henriques-code/Palitos`, Drive "Base de conhecimento", Notion "Gestão do universo".
10. Publicar só com OK explícito no chat por vídeo e plataformas (ex. "OK S02 todas").
11. "não quero nada com o onedrive".
12. Nunca alterar ficheiros de sistema do Windows ("fica combinado").
13. "não vais misturar com escravos do sistema. Os palitos é um Projeto a Parte".
14. Só vozes gratuitas e open source.
15. Não reproduzir a personagem do TheOdd1sOut.
16. Nunca ler nem copiar o conteúdo de `client_secret.json` nem de `youtube.token.json`.
17. Nunca escrever cartões nem palavras-passe; o clique de consentimento OAuth é sempre do João.
18. Nunca usar a skill `shorts-ricks-producao`.
19. Regra de conselheiro (gravada em memória do projeto): "quero que me aconselhes sempre em todas as decisões que tomo, que me digas, não faças assim porque .... a melhor maneira é assim .... quero que me dês sempre as melhores alternativas. Tu és o meu mestre e conselheiro." · "Quero que quando existe um obstaculo de faturar tu arranjas logo uma alternativa sempre." · "Todo o trabalho que tu podes fazer, faz." · "tenta resumir para eu dar o ok".
20. Chave do Freesound: lê-se de `PALITOS\.freeso\freesound_key.txt`; nunca a mostrar, nunca a escrever no repositório nem noutros ficheiros.
21. SFX: só sintetizados em código ou CC0/livres de royalties com licença registada em `sons\sons_licencas.csv`.

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1 | Alterou personalidades (prompt de 20 episódios) | Manter a Bíblia v1 |
| 2 | Duração máx. 30 s | 15–45 s |
| 3 | Propôs apagar projetos Google Cloud | Reutilizar "My First Project" |
| 4 | Gravou utilizador de teste OAuth sem confirmar → 403 | Confirmar no ecrã |
| 5 | Reutilizou stagedPath e deixou MP4 antigo | Pasta de saída nova + verificar no PC |
| 6 | Etiquetas cortadas e margens nos painéis | Larguras corrigidas |
| 7 | Silêncios > 0,7 s no S02 | Tique-taque nas pausas |
| 8 | Capa B pouco expressiva | Cara mais expressiva (rage) |
| 9 | Banner v1 cortava o Avô | Recorte corrigido |
| 10 | Título original do banner fora da zona segura | Removido; texto novo dentro da zona segura |
| 11 | Usou foto antiga de 800 px no Instagram | Foto Gemini_…4bx9.jpg (Fósforo) |
| 12 | Utilizador do Instagram ficou preenchido automaticamente | `palitoonstv` |
| 13 | Deu as opções Freesound e Epidemic Sound juntas; o João criou chave no Epidemic Sound a pensar que era Freesound | Explicar sempre em que site se está; chave do Freesound é "Client secret/Api key" em freesound.org/apiv2/apply |

## 6. Decisions
| Decision | Why |
|---|---|
| Banner v1 (`canal\Palitoons_banner_2560x1440.jpg`) publicado no YouTube | o João carregou-o |
| YouTube configurado: descrição, palavras-chave, país PT, não é para crianças, dobragem automática, predefinições Privado + Comédia + Inglês, moeda EUR | auditoria do Claude, aceite |
| Instagram @palitoonstv: conta de criador, foto do Fósforo, bio 127 caracteres | pedido do João (contas iguais) |
| TikTok: **conta pessoal de criador** (não Business), e-mail `+palitoons`, criar pela app | Creator Rewards exige conta pessoal; o site bloqueou |
| Rótulo de IA: YouTube "Conteúdo alterado" = **Não**; TikTok e Instagram = **ligado** em cada vídeo | animação; vozes TTS realistas |
| Não criar contas com país falso | conselho do Claude, aceite ("Ok tudo") |
| Cenários 2D em código (`codigo\cenarios.py`) | pedido do João (cenários melhores) |
| Biblioteca de sons CC0 + sintetizados com registo de licenças | pedido do João |
| Freesound pela API (grátis), lotes curtos escolhidos a dedo | recomendado; OK do João |
| Publicar com yutu (CLI) no YouTube; renovação semanal da autorização | do handoff #2 |

## 7. Changed / rejected
- SFX só sintetizados → sintetizados ou CC0 com licença registada.
- TikTok Business → conta pessoal de criador.
- Banner 2048×1152 (handoff antigo da raiz) → 2560×1440, zona segura 1546×423.
- ❌ Contas fora de Portugal / país falso para faturar (risco de banimento e retenção de pagamentos).
- ❌ Descargas em massa do Freesound (termos da API proíbem cópias da base de dados).
- ❌ Novas personagens ("esquece essas novas personagens").
- ❌ OneDrive.
- ❌ Publicar a app OAuth em produção por agora.
- ❌ Epidemic Sound por agora (pago); chave "Palitoons1" criada por engano, nunca usada.

## 8. Data & facts (exact)
**Canal e contas**
| Item | Valor |
|---|---|
| Canal YouTube | Palitoons, @PalitoonsTV, ID `UCJMF4J-rWmiDric9CTchKpg` |
| Conta de marca | id `109063422480571489157` |
| E-mail das contas TikTok/Instagram | joaopaulojesushenriques+palitoons@gmail.com |
| Instagram | @palitoonstv, criador, bio 127 car.; link do YouTube só se põe pela app |
| TikTok | não criado (erro "acesso demasiado frequente"); bio máx. 80 car. |
| Projeto Google Cloud | "Palitoons-Publicacao" `project-61a795fd-4be3-4dd2-9db`; app OAuth "Palitoons Publisher" (Testing) |
| yutu | 0.11.1; pasta `C:\Users\Joaop\Yutu-palitoons\`; variáveis `YUTU_CREDENTIAL`, `YUTU_CACHE_TOKEN`, `YUTU_ROOT=C:\Users\Joaop\PALITOS`; tarefa semanal `trig_01SSdtG45S4Qf648grLtwN2A` (quintas 18:47 Lisboa) |

**Banner YouTube:** 2560×1440, zona segura 1546×423 (x 507–2053, y 508–931), máx. 6 MB. Ficheiros: `canal\Palitoons_banner_2560x1440.jpg` (v1, publicado), `canal\Palitoons_banner_v2_2560x1440.jpg` (alternativa). Texto: "PALITOONS / Animated Comedy Universe / New Shorts • @PalitoonsTV".

**Monetização (verificado 20/11/2026)**
| Plataforma | Regras |
|---|---|
| YouTube YPP hoje | 1.000 subscritores + 4.000 h ou 10M visualizações de Shorts em 90 dias |
| YouTube 1.º nível | 500 subscritores + 3M visualizações + 3 envios |
| YouTube a partir de 1/2/2027 | 8.000 h ou 20M visualizações; 10M em 90 dias para receitas de Shorts |
| YouTube requisitos | verificação em 2 passos + AdSense; evitar conteúdo inautêntico |
| TikTok Creator Rewards | países EUA, RU, Alemanha, Japão, Coreia do Sul, França, México, Brasil; vídeos > 1 min; 10k seguidores; 100k visualizações/30 dias; conta pessoal |
| Instagram | prendas em Reels disponíveis em Portugal; conta profissional; bónus Reels Play acabou |

**Licenças:** Kokoro Apache-2.0; Rhubarb MIT; Kenney CC0; Sonniss GDC sem royalties/sem atribuição (proibido treinar IA); Freesound só CC0; fontes Archivo Black, Poppins, DejaVu.

**Biblioteca de sons (`PALITOS\sons\`, WAV 44,1 kHz mono, loudnorm I=-16:TP=-3)**
| Pasta | Sons |
|---|---|
| cartoon | 38 (24 sintetizados + 14 Freesound) |
| vidros | 25 · portas 19 · impactos_quedas 16 · passos 35 · objetos 31 · telemovel_interface 136 · impactos_pancadas, impactos_madeira, impactos_metal |
| risos 6 · multidao 7 · campainhas 5 · ambiente_escritorio 5 · ambiente_cozinha 6 | novas (Freesound) |
| **Total** | **418 WAV**; 62 do Freesound registados no CSV (fonte "Freesound (pré-visualização HQ)") |
- Sons mal classificados (por mover): `cartoon\fs615471_border_alarm`, `ambiente_cozinha\fs222603_camera_closing`, `impactos_quedas\fs813053_big_robot_footstep` (serve ao StickBot), `multidao\fs716568_applause_in_church`.
- Demos: `PALITOS\demo_sons_palitoons.mp3`, `PALITOS\demo_sons_freesound.mp3` (2 min 21 s).

**Freesound**
- Domínios permitidos na conta: `freesound.org` e `cdn.freesound.org`.
- Chave: `PALITOS\.freeso\freesound_key.txt` (40 caracteres; `.freeso/` no `.gitignore`). [secret removed: re-enter it — nunca copiar para aqui]
- Só dá pré-visualizações HQ MP3; originais exigem OAuth (clique do João).
- Termos: API grátis para uso não comercial; uso comercial negociado com a UPF; proibido copiar a base de dados e usar robôs.
- Script: `codigo\freesound_baixar.py listar|baixar`; lista em `codigo\freesound_lote.json`.

**Cenários (`codigo\cenarios.py`):** `fundo(nome, noite=0.0, dx=0.0, uid="c")`, `frente(nome, noite=0.0, dx=0.0)`, `CENARIOS`, `CHAO=1500`; cozinha, sala, escola, escritorio, rua (Cartoon Pizza, Blip & Play Arcade); paralaxe 0,2/0,3 fundo, 0,6 meio, 1,3 frente; pré-visualização `canal\previa_cenarios.png`. Personagens com translate(540,760) scale(1.35), pés em y≈1498.

**S02 "3 AM Comment War":** `shorts\S02_3AM_Comment_War\Palitoons_S02_3AM_Comment_War.mp4`, 28,37 s, título "Pineapple on pizza at 3AM 🍍", capa B, nota viral 9, não publicado. Metadados S01 e S02 têm secção "Conformidade para monetização (verificado a 20/11/2026)".

**Artefactos claude.ai**
| Artefacto | Link |
|---|---|
| Docs "Palitoons — Verificação de monetização e conformidade" (secções 1–8, plano de faturação) | https://claude.ai/artifact/WctEdCG72QbSvg7hUvqo7v |
| Sheets "Palitoons — Configuração Instagram e TikTok" | https://claude.ai/artifact/7h8zZWRdJfAbMAamrGYffo |
| Sheets "Palitoons — Freesound e checkpoint" | https://claude.ai/artifact/XPfPAoAvp3ScjqQAWRYX3H |
| Sheets "Palitoons — Criar chave da API Freesound" | https://claude.ai/artifact/4YiwFPbyRq6DTGVmmGRPWF |
| Sheets "Palitoons — Configuração do yutu" | https://claude.ai/artifact/P8tjyMt7wnzkbNZ6bcGAYU |

**IDs:** Drive "Base de conhecimento" `1sInH8HcXtAH9nAmRmjpzD3hzhkMqMi0z`; Notion "Gestão do universo" `41d39697-4f73-81b6-853a-f02f34dc080f`; Doc Bíblia `11F3Ur5EKX0jUuwYzyaSvvrVrxH2FFlVYIeMtsqsSTc0`.

**Ferramentas:** device_bash não apaga ficheiros (pedir permissão ou mover para `_to_delete`); Chrome file_upload só aceita ficheiros passados antes por device_stage_files (`/mnt/user-data/uploads/PALITOS/...`).

## 9. People, terms & names
- **People:** João — dono do canal, decide e aprova tudo.
- **Terms:** "Bíblia" = Bíblia v1; "OK SNN todas" = publicar nas 3 plataformas; "teste S02" = envio privado de teste; "chave corrigida" / "cdn feito" = passos feitos pelo João.
- **Names in use:** skills `palitoons-regras-shorts` (sec. 10 Monetização), `palitoons-producao`, `palitoons-publicacao` (rótulo de IA por plataforma; TikTok conta pessoal; links do Instagram só na app), `palitoons-cenarios`, `palitoons-sons`; código `codigo\cenarios.py`, `codigo\sintetizar_cartoon.py`, `codigo\construir_biblioteca.py`, `codigo\freesound_baixar.py`, `codigo\short02_pizza.py`, `codigo\capa.py`.

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| Banner + configuração YouTube | final | `canal\` | 2FA e verificação por telefone pendentes (João) |
| Instagram @palitoonstv | final | app | falta link do YouTube (app) |
| TikTok | bloqueado | — | João cria na app; depois Claude configura |
| Relatório de monetização | final | Docs (link acima) | — |
| Cenários | v1 | `codigo\cenarios.py` | afinar luz noturna; enviar para GitHub |
| Biblioteca de sons | 418 sons | `PALITOS\sons\` | mover 4 sons; enviar scripts para GitHub |
| S02 | final, QC | `shorts\S02_3AM_Comment_War` | à espera de "teste S02" |
| S01 | produzido | `shorts\S01_Password_Expired` | à espera de OK |
| Ficheiros para apagar (João) | pendente | `PALITOS\sons_palitoons.zip`, `PALITOS\canal\_contact_tmp.jpg`, ficheiro antigo `PALITOS\.freeso\Chave_secret ….txt` | Claude não consegue apagar |
| `handoff-palitoons.md` na raiz de PALITOS | desatualizado (Handoff #3 de 19/11, outra linhagem) | raiz | usar este, em `docs\` |

## 11. Next steps
1. **Next action:** perguntar ao João o que achou de `demo_sons_freesound.mp3`; mover os rejeitados e os 4 mal classificados para `sons\_rejeitados` (ou pasta certa) e atualizar o CSV.
2. Quando o João disser "teste S02": envio privado do S02 com yutu (título "Pineapple on pizza at 3AM 🍍", capa B, descrição dos metadados) e confirmar o ID.
3. Configurar o TikTok quando a conta existir (foto, bio, conta pessoal, links, rótulo de IA).
4. Enviar `cenarios.py`, scripts de sons e `freesound_baixar.py` para o GitHub `henriques-code/Palitos` (Claude Code no PC).
5. Produzir o próximo episódio do top 5 ("Unexpected Item") usando cenários e sons novos.

## 12. Open questions ⚠️
- Revogar a chave Epidemic Sound "Palitoons1" (não usada)? (revogar / manter)
- Usa e-mail de contacto público no YouTube/Instagram? (sim, qual / não)
- Termos comerciais do Gemini para o banner e a foto de perfil: por verificar.

## 13. Re-attach checklist
Nothing to attach. Tudo está no PC (`C:\Users\Joaop\PALITOS`, pasta ligada na app Claude desktop), GitHub, Drive e Notion.

---
<sub>Audit: 13/13 sections · 21 rules · 13 corrections · 60 data points · secrets removed: yes · generated by active-memory</sub>
