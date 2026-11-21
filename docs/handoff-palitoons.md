# active-memory handoff: Palitoons — Shorts animados de palitos

**Handoff #5** · 2026-11-21 · Lineage: #1 (data não registada): handoff inicial do projeto Palitos; #2 (2026-11-20): 20 guiões v2, produção completa do S02, skills, yutu + autorização do canal; #3 (2026-11-20): banner e configuração do YouTube, Instagram criado, TikTok bloqueado, auditoria de monetização, regra de conselheiro, cenários, biblioteca de sons (418) com Freesound; #4 (2026-11-20/21): revisão completa (relatório Docs), sons escolhidos, GitHub/Notion, banner v3 + foto A, canal verificado, e-mail de contacto Casa Criativa, S02 v4/v5 em privado; #5 (2026-11-21): horário fixo de publicação, S02 agendado no YouTube (21:00) e no Instagram via Meta Business Suite (22:00), teste antigo apagado, vidIQ ligado, TikTok: todos os e-mails do João já têm contas → falta Gmail novo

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
- **Done looks like:** cada Short passa o QC, é aprovado pelo João e publicado nas 3 plataformas, todos os dias à hora fixa, com título simples, capa e chamada para ação; contas dentro das regras de monetização de cada plataforma.
- **Why it matters / context:** "Eu quero ganhar dinheiro". Meta de 1M de visualizações por vídeo (nunca prometer). Quer viralizar e trazer seguidores às contas novas.

## 2. About the user (as relevant to this work)
- João Paulo de Jesus Henriques, Almada (Portugal), empreendedor, marca "Casa Criativa"; programador Flutter autodidata.
- PC Windows com Claude desktop; pasta ligada `C:\Users\Joaop\PALITOS` (no device_bash: `$HOME/mnt/PALITOS`; é Linux). Browser preferido: Claude in Chrome.
- Usa Claude Code, GitHub (henriques-code), Google Drive, Notion, Chrome, Meta Business Suite (login feito a 21/11); contas Epidemic Sound e Freesound.
- "o Português não é o melhor" → resumir para ele dar o OK. Vê os vídeos no telemóvel.
- Outras contas TikTok do João (não usar para o Palitoons): @pacocortes9, @paco9, @casa.criativa2, aquanautix.app.

## 3. Style & communication
- **Language:** português europeu nas respostas; conteúdo dos vídeos e das contas (falas, títulos, legendas, bios, CTA) em inglês.
- **Tone:** direto, franco, de conselheiro: "não faças assim porque…, a melhor maneira é assim…", sempre com alternativas e opinião sem rodeios.
- **Reply length:** curto; resumir para o OK.
- **Formatting:** listas curtas e passos numerados; negrito nos pontos-chave; emojis com moderação (✅ ❌ ⚠️).
- **Working style:** fazer todo o trabalho possível sem pedir licença em passos reversíveis; pedir OK explícito antes de publicar ou de ações irreversíveis; o João dá ordens curtas ("ok", "avança", "OK vidIQ"). Quando ele não consegue, resolver ("quero que resolvas") e mostrar exatamente o passo que falta dele.
- **Avoid:** OneDrive; ficheiros de sistema do Windows; alterar personagens/vozes; prometer visualizações; descargas em massa do Freesound; escrever códigos de verificação ou palavras-passe; abrir caixas de correio que o João não pediu.

## 4. Hard rules (word for word)
1. Palavra-código: começar todas as respostas com "Yes Boss!".
2. "não vamos alterar nada de personalidades, vamos manter tudo como está na bíblia" (Bíblia v1).
3. "manter sempre as mesmas personagens sem alterar nada, incluindo a voz de cada um".
4. Vídeos "entre 15 e 45 segundos" (alvo aconselhado e aceite: 18–28 s, ~25 s).
5. "Bom Gancho logo no primeiro segundo do vídeo" e "no final remata com o melhor".
6. "Usa títulos simples e apelativos" (≤ 50 caracteres; dar 3 opções).
7. "Coloca uma chamada para ação no final ("Segue para mais", "Parte 2 amanhã", etc.)".
8. "Todos os videos têm de bater mais de 1 milhão de visualizações" → meta; nota viral ≥ 8; nunca prometer.
9. Armazenamento "sem folga": PC `C:\Users\Joaop\PALITOS`, GitHub privado `henriques-code/Palitos`, Drive "Base de conhecimento", Notion "Gestão do universo".
10. Publicar só com OK explícito no chat por vídeo e plataformas (ex. "OK S02 todas", "OK S02 YouTube").
11. "não quero nada com o onedrive".
12. Nunca alterar ficheiros de sistema do Windows ("fica combinado").
13. "não vais misturar com escravos do sistema. Os palitos é um Projeto a Parte" (também não misturar com AQUANAUTIX nem com a Casa Criativa em contas).
14. Só vozes gratuitas e open source.
15. Não reproduzir a personagem do TheOdd1sOut.
16. Nunca ler nem copiar o conteúdo de `client_secret.json` nem de `youtube.token.json`.
17. Nunca escrever cartões nem palavras-passe; o clique de consentimento OAuth, logins e os códigos SMS/e-mail são sempre do João.
18. Nunca usar a skill `shorts-ricks-producao`.
19. Regra de conselheiro: "quero que me aconselhes sempre em todas as decisões que tomo, que me digas, não faças assim porque .... a melhor maneira é assim .... quero que me dês sempre as melhores alternativas. Tu és o meu mestre e conselheiro." · "Quero que quando existe um obstaculo de faturar tu arranjas logo uma alternativa sempre." · "Todo o trabalho que tu podes fazer, faz." · "tenta resumir para eu dar o ok".
20. Chave do Freesound: lê-se de `PALITOS\.freeso\freesound_key.txt`; nunca a mostrar nem escrever noutros ficheiros.
21. SFX: só sintetizados em código ou CC0/livres de royalties com licença registada em `sons\sons_licencas.csv`.
22. "não quero que me escondas nada" (revisões honestas).
23. Horário: "OK S02 YouTube às 21 grava esse horário para não falhar" → YouTube 21:00, Instagram 22:00, TikTok 23:00 (Lisboa), todos os dias.
24. "eu não quero este email publico joaopaulojesushenriques+palitoons@gmail.com" → e-mails de registo nunca aparecem em perfis; o público é só jphcasa.criativa@gmail.com.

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
| 10 | Título do banner fora da zona segura | Texto dentro da zona segura |
| 11 | Usou foto antiga de 800 px no Instagram | Foto A 2D |
| 12 | Utilizador do Instagram preenchido automaticamente | `palitoonstv` |
| 13 | Misturou Freesound e Epidemic Sound | Explicar sempre em que site se está |
| 14 | E-mail de contacto "ajphcasa…" | `jphcasa.criativa@gmail.com` exato |
| 15 | Master S02 a −14,5 LUFS ("som … no telemovel está baixo") | v5 a −12,3 LUFS com voz realçada |
| 16 | Disse "Ponho-as depois" (legendas PT) | YouTube tem dobragem automática → PT não é preciso |
| 17 | Mandou registar o TikTok com o +palitoons sem verificar | Esse e-mail já estava ligado à @pacocortes9; verificar primeiro de que conta é um e-mail (pedido de código → "Olá <nome>") |
| 18 | Mandou o João recuperar a palavra-passe e ele "não consegue encontrar a conta" | "quero que resolvas" → Claude abre a página certa, preenche o e-mail, pede o código e diz exatamente o que falta |
| 19 | Tentou abrir outra caixa Gmail (u/2) no Chrome | Bloqueado: não abrir caixas de correio sem pedido explícito; pedir ao João o nome em "Olá ____" (nunca o código) |

## 6. Decisions
| Decision | Why |
|---|---|
| Horário fixo diário: YouTube 21:00, Instagram 22:00, TikTok 23:00 (Lisboa) | decisão do João |
| Instagram agenda-se pelo **Meta Business Suite** (instagram.com web não agenda) | login MBS feito pelo João a 21/11 |
| TikTok: conta **pessoal (criador)**, não de negócio | "ok combinado" (biblioteca de sons completa, presentes; reversível) |
| Palitoons TikTok precisa de **e-mail novo** (proposto `palitoons.tv@gmail.com`) | +palitoons → @pacocortes9; jphcasa.criativa → @casa.criativa2; não reaproveitar contas existentes |
| vidIQ ligado ao canal Palitoons (análises, comentários); yutu configurar antes do S03 | conselho aceite ("OK vidIQ") |
| Teste antigo `2fFSj81U2yU` apagado | "apaga o teste antigo" |
| Banner **v3** e foto **A "Matchy em fúria"** | escolha do João |
| E-mail de contacto público = `jphcasa.criativa@gmail.com` em todas as contas | decisão do João |
| Canal YouTube verificado por telefone | feito a 20/11 |
| Legendas PT não precisas; só .srt EN; dobragem automática | decisão do João |
| Duração alvo 18–28 s (≈25 s) | conselho aceite |
| Master de áudio −12 LUFS com realce de voz | após queixa de som baixo |
| YouTube "Utilização de IA" = Não; TikTok e Instagram rótulo IA = ligado | animação irrealista; vozes TTS realistas |
| Publicação pelo YouTube Studio no Chrome | yutu é Windows e o device_bash é Linux |

## 7. Changed / rejected
- ❌ Transformar @pacocortes9, @paco9, @casa.criativa2 ou aquanautix.app no Palitoons (público de outro nicho / conteúdo de afiliados possivelmente marcado como não original / mistura de marcas)
- Registo TikTok com +palitoons → jphcasa.criativa → Gmail novo (ambos já registados)
- ❌ Agendar Reels pelo instagram.com (não tem agendamento; só "Partilhar")
- ❌ Esperar até às 22:00 para carregar em "Partilhar" no PC (risco do PC adormecer)
- Descrição do S02 com `#shorts … #palitoons` → `#palitoons #animation #funny #pizza #pineapplepizza #relatable`
- Banner v1 Gemini (3D) → banner v3 rig 2D; foto Gemini 3D → foto A 2D
- ❌ Banner novo do Gemini 1024×572 (resolução baixa, personagens diferentes da Bíblia)
- "NEW SHORTS EVERY WEEK" → "NEW SHORTS EVERY DAY"
- Master −14 LUFS → −12 LUFS
- S02 v3 → v4 (gancho Matchy a gritar + "3:00 AM") → v5 (som mais alto)
- Biblioteca 418 sons → 409 ativos (+9 rejeitados)
- ❌ Legendas PT no YouTube
- ❌ Contas fora de Portugal / país falso para faturar
- ❌ Descargas em massa do Freesound
- ❌ Novas personagens ("esquece essas novas personagens")
- ❌ OneDrive
- ❌ Publicar a app OAuth em produção por agora
- ❌ Epidemic Sound por agora (pago); chave "Palitoons1" criada por engano, nunca usada
- TikTok Business → conta pessoal de criador
- SFX só sintetizados → sintetizados ou CC0 com licença registada

## 8. Data & facts (exact)
**Canal e contas**
| Item | Valor |
|---|---|
| Canal YouTube | Palitoons, @PalitoonsTV, ID `UCJMF4J-rWmiDric9CTchKpg` (conta de marca; telemóvel: foto de perfil → Mudar de conta → Palitoons) |
| Conta de marca | id `109063422480571489157` |
| E-mail de registo Instagram | joaopaulojesushenriques+palitoons@gmail.com (privado) |
| E-mail de contacto público | jphcasa.criativa@gmail.com (YouTube ✅, Instagram ✅, TikTok quando existir) |
| Instagram | @palitoonstv, criador, foto A, link do YouTube na bio ✅ (feito pelo João na app) |
| Meta Business Suite | business_id `1220343936988256`; asset_id Instagram palitoonstv `1368925856312124` |
| vidIQ | conta joaopaulojesushenriques@gmail.com; canal Palitoons ligado (21/11) |
| TikTok @palitoonstv | **não existe** (nome livre a 21/11); bio máx. 80 car. |
| Contas TikTok já ligadas aos e-mails do João | +palitoons/Gmail pessoal → @pacocortes9 "Paquito" (4117 seguidores, aviação); jphcasa.criativa → @casa.criativa2 "Casa Criativa" (3 seguidores, produtos/afiliados; palavra-passe reposta pelo João a 21/11); @paco9 "Paco" (4071 seguidores, João diz que é dele); aquanautix.app |
| Projeto Google Cloud | "Palitoons-Publicacao" `project-61a795fd-4be3-4dd2-9db`; app OAuth "Palitoons Publisher" (Testing) |
| yutu | 0.11.1 no Windows; `C:\Users\Joaop\Yutu-palitoons\`; tarefa semanal `trig_01SSdtG45S4Qf648grLtwN2A` (quintas 18:47 Lisboa) |

**S02 "3 AM Comment War"**
| Item | Valor |
|---|---|
| Ficheiro master | `shorts\S02_3AM_Comment_War\Palitoons_S02_3AM_Comment_War.mp4` (v5) |
| Ficheiro de envio (< 3,8 MB) | `shorts\S02_3AM_Comment_War\Pineapple on pizza at 3AM.mp4` (v5, 3584 KB) |
| Duração / som v5 | 27,47 s · −12,3 LUFS · pico −1,0 dBTP |
| Título | "Pineapple on pizza at 3AM 🍍" |
| Descrição YouTube | "Matchy and StickBot fought all night online... from the next room. Then Grandpa joined the chat. 👴🏆 / Pineapple on pizza: YES or NO? 👇 / #palitoons #animation #funny #pizza #pineapplepizza #relatable" |
| **YouTube** | ID `BifTdT0h2oM` · **Agendado 21/11/2026 21:00** (GMT+0000 hora local) · https://youtube.com/shorts/BifTdT0h2oM |
| **Instagram** | Reel **agendado 21/11/2026 22:00** no MBS, público, capa B, legenda abaixo, **sem rótulo de IA** (MBS não tem o interruptor) |
| Legenda Instagram/TikTok | "3AM. Two stick figures. One pizza war. 🍕🔥 / Then Grandpa joined the chat. 👴 / Pineapple on pizza: YES or NO? 👇 / #palitoons #animation #funny #pizza #relatable" |
| Capa | `S02_capa_B_matchy.png` |
| Legendas | `Palitoons_S02_legendas_EN.srt` (−0,9 s) |
| Comentário a fixar (após 21:00) | "Pineapple on pizza: YES or NO? 🍍🍕" |
| Teste antigo `2fFSj81U2yU` | **apagado** a 21/11 |

**Banner e foto:** banner 2560×1440, zona segura 1546×423 (x 507–2053, y 508–931); v3: título PALITOONS + 7 caras; lados "ANIMATED COMEDY UNIVERSE", "STICKVILLE", "NEW SHORTS EVERY DAY", "@PalitoonsTV". Foto 800×800, Matchy `angry`. Gerados por `codigo\banner.py` e `codigo\perfil.py`.

**Monetização (verificado 20–21/11/2026)**
| Plataforma | Regras |
|---|---|
| YouTube YPP hoje | 1.000 subscritores + 4.000 h ou 10M visualizações de Shorts em 90 dias |
| YouTube 1.º nível | 500 subscritores + 3M visualizações + 3 envios |
| YouTube a partir de 1/2/2027 | 8.000 h ou 20M visualizações; 10M em 90 dias para receitas de Shorts |
| TikTok Creator Rewards | só conta pessoal; países EUA, RU, Alemanha, Japão, Coreia do Sul, França, México, Brasil (Portugal não); vídeos > 1 min; 10k seguidores; 100k visualizações/30 dias → TikTok = crescimento |
| TikTok negócio vs pessoal | negócio: só Commercial Music Library, sem presentes/Creator Rewards, link na bio com 0 seguidores; pessoal: biblioteca completa, link na bio a partir de 1000 seguidores |
| Instagram | prendas em Reels disponíveis em Portugal |

**Licenças:** Kokoro Apache-2.0; Rhubarb MIT; Kenney CC0; Sonniss GDC; Freesound só CC0; fontes Archivo Black, Poppins, DejaVu.

**Biblioteca de sons (`PALITOS\sons\`)**: 409 ativos (Kenney 332, sintetizados 24, Freesound CC0 53) + 9 em `_rejeitados\`.

**Master de áudio (ffmpeg v5):** `highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,acompressor=threshold=-26dB:ratio=4:attack=4:release=80:makeup=3,volume=12dB,alimiter=limit=0.72:attack=0.5:release=40:level=false,asoftclip=type=tanh:threshold=0.75`, AAC 192k → −12,3 LUFS / −1,0 dBTP.

**Cenários (`codigo\cenarios.py`):** `fundo(nome, noite, dx, uid)`, `frente(nome, noite, dx)`, `CHAO=1500`; cozinha, sala, escola, escritorio, rua. Personagens `character(c, expr, pose, cx, top)`.

**GitHub `henriques-code/Palitos` (main):** `77a2b76`, `dcae821`, `bfc0e66` (20/11). PC não é repositório git.

**Artefactos claude.ai:** Revisão completa https://claude.ai/artifact/LfptEX1GKrNRLD9hAgwcd7 · Escolher sons https://claude.ai/artifact/TpfZbSAqFCRHZVjgoxu31D · Monetização https://claude.ai/artifact/WctEdCG72QbSvg7hUvqo7v · Config Instagram/TikTok https://claude.ai/artifact/7h8zZWRdJfAbMAamrGYffo · Freesound https://claude.ai/artifact/XPfPAoAvp3ScjqQAWRYX3H · Chave Freesound https://claude.ai/artifact/4YiwFPbyRq6DTGVmmGRPWF · yutu https://claude.ai/artifact/P8tjyMt7wnzkbNZ6bcGAYU

**IDs:** Drive `1sInH8HcXtAH9nAmRmjpzD3hzhkMqMi0z`; Notion "Gestão do universo" `41d39697-4f73-81b6-853a-f02f34dc080f`; Doc Bíblia `11F3Ur5EKX0jUuwYzyaSvvrVrxH2FFlVYIeMtsqsSTc0`.

**Ferramentas (truques que funcionam):**
- Chrome `file_upload` só com ficheiros em `/mnt/user-data/uploads/PALITOS/...` (device_stage_files) e máx. 3,8 MB.
- YouTube Studio e instagram.com: file-inputs escondidos → find + file_upload.
- **Meta Business Suite**: o file-input só nasce no clique; antes de clicar "Adicionar vídeo"/"Carregar imagem" correr no javascript_tool: `HTMLInputElement.prototype.click` substituído para, quando `type==='file'`, anexar o input ao body e guardar em `window.__fi` (sem abrir o seletor); depois find "file input" + file_upload. Criar Reel: `https://business.facebook.com/latest/reels_composer?asset_id=1368925856312124&business_id=1220343936988256`; passos Criar → Editar → Partilhar → Agendar (hora: clicar no campo e escrever "22"). Lista: `.../latest/posts/scheduled_posts?...`.
- Janela do Chrome estreita → `resize_window` 1520×900.
- Separador do YouTube Studio "Personalização do canal" tem alterações da descrição por guardar: não navegar nele (dá "Leave site?").
- TikTok: saber a que conta pertence um e-mail = página `tiktok.com/login/email/forget-password` → "Enviar código" → o e-mail diz "Olá <utilizador>" (o João lê; nunca usar o código).
- Conector Gmail desligado; não abrir caixas de correio no Chrome sem pedido explícito.
- device_bash não apaga (pedir permissão ou `_to_delete`).

## 9. People, terms & names
- **People:** João — dono do canal, decide e aprova tudo.
- **Terms:** "Bíblia" = Bíblia v1; "OK SNN todas" = publicar nas 3 plataformas; "OK SNN YouTube" = só YouTube; "OK GitHub" = enviar para o GitHub; "OK descrição" = guardar a descrição do canal; "OK vidIQ"; "OK jphcasa"; "feito TikTok" = conta criada; "opção A" = foto Matchy em fúria.
- **Personagens (EN):** Matchy (Fósforo), Olive (Azeitona), Grandpa Stick (Avô), Gassy Gus (O Bufas), StickBot (Palito IA), Lagzilla (Gamer), Lexi Likes (Influencer).
- **Names in use:** skills `palitoons-regras-shorts`, `palitoons-producao`, `palitoons-publicacao`, `palitoons-cenarios`, `palitoons-sons`; código `codigo\cenarios.py`, `banner.py`, `perfil.py`, `capa.py`, `short02_pizza.py`, `sintetizar_cartoon.py`, `construir_biblioteca.py`, `freesound_baixar.py`, `masterizar.py` (ainda −14 LUFS → atualizar para −12), `gerar_vozes.py` (v3).

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| S02 YouTube | agendado 21/11 21:00 | `BifTdT0h2oM` | fixar comentário depois das 21:00 |
| S02 Instagram | agendado 21/11 22:00 | MBS | sem rótulo IA → João tenta ligar na app (⋯ → Editar) depois de publicado |
| S02 TikTok | bloqueado | — | falta conta @palitoonstv com Gmail novo |
| Descrição do canal YouTube | escrita, por guardar | separador "Personalização do canal" no Chrome | à espera de "OK descrição" |
| vidIQ | ligado | canal Palitoons | relatório S02 às 24 h (22/11 ~21:00) |
| yutu | instalado, não usado | `C:\Users\Joaop\Yutu-palitoons\` | configurar antes do S03 |
| S01 | produzido, sem CTA, som −14,9 LUFS | `shorts\S01_Password_Expired` | corrigir antes de publicar |
| Notion | atualizado 20/11 | Gestão do universo | registar horário, agendamentos e vidIQ |
| Memória do projeto | horário e decisão TikTok gravados | areas/palitos.md | — |
| Motor de episódios | não iniciado | — | proposto |
| Raiz de PALITOS | desarrumada | raiz | mover para `_arquivo` (sem apagar) |
| Ficheiros para o João apagar | pendente | `canal\_contact_tmp.jpg`, ficheiro antigo em `.freeso\` | Claude não apaga |
| Este handoff | #5 | `PALITOS\docs\handoff-palitoons.md` | — |

## 11. Next steps
1. **Next action:** perguntar se o João já criou o Gmail novo para o Palitoons (proposto `palitoons.tv@gmail.com`; criação da conta Google é dele). Com o endereço, abrir `https://www.tiktok.com/signup/phone-or-email/email`, escrever o e-mail; o João põe data de nascimento, palavra-passe, código, captcha e o nome `palitoonstv`. Depois: confirmar conta pessoal, foto A, nome "Palitoons", bio com "YouTube: @PalitoonsTV", e-mail de contacto, e publicar/agendar o S02 com rótulo "Conteúdo gerado por IA" (23:00, ou amanhã às 23:00 se já passou).
2. A partir das 21:00 de 21/11: confirmar que o S02 está público e fixar o comentário "Pineapple on pizza: YES or NO? 🍍🍕".
3. Depois das 22:00: confirmar que o Reel saiu e lembrar o João do rótulo de IA na app.
4. 22/11: relatório vidIQ do S02 (visualizações, retenção, swipe-away, comentários) → ajustes para o S03.
5. "OK descrição" do canal; registar no Notion; atualizar `masterizar.py` para −12 LUFS; configurar yutu; corrigir S01; motor de episódios; S03.

## 12. Open questions ⚠️
- Que e-mail novo usar para o TikTok do Palitoons? (palitoons.tv@gmail.com / outro / número de telemóvel não ligado às contas Paco)
- A @pacocortes9 é do João? (dois pedidos de reposição de palavra-passe a 21/11 — se for dele, mudar a palavra-passe; se não, investigar)
- Revogar a chave Epidemic Sound "Palitoons1"? (revogar / manter)
- Avançar com o motor de episódios antes do S03? (sim / não)
- Arrumar a raiz de PALITOS em `_arquivo`? (sim / não)

## 13. Re-attach checklist
Nothing to attach. Tudo está no PC (`C:\Users\Joaop\PALITOS`, pasta ligada na app Claude desktop), GitHub, Notion, Meta Business Suite e artefactos claude.ai.

---
<sub>Audit: 13/13 sections · 24 rules · 19 corrections · 110 data points · secrets removed: yes (códigos de verificação do TikTok e telefone omitidos) · generated by active-memory</sub>