# active-memory handoff: Palitoons — canal de YouTube de humor com bonecos de palitos

**Handoff #3** · 2026-11-19 · Lineage: #1 (2026-11-18): conceito, criação do canal @PalitoonsTV, estilo "storytime" e os 7 personagens v2; #2 (2026-11-18): retoma a partir do #1, sem trabalho novo; #3 (2026-11-19): Bíblia, vozes v3 aprovadas, Notion/Drive/GitHub como regra absoluta, repositório privado, folhas de expressões e poses (incluindo as extra), rig em código, 10 guiões, Short S01 renderizado com QC, 8 candidatos a novas personagens

## 0. Instructions for Claude (read first)

You are continuing work from a previous chat. That chat is gone; this file is the complete context and the source of truth.

1. Read this whole file before replying.
2. Follow sections 3 (Style), 4 (Hard rules) and 5 (Corrections) in every reply, for the rest of this chat. They override your defaults.
3. Use the values in section 8 exactly. Never round, re-estimate, or "correct" them.
4. Do not suggest anything listed in section 7 (Changed / rejected) again unless the user brings it up.
5. Code word: Start every reply with exactly "Yes Boss!".
6. Your first reply: at most 5 lines covering the goal, the current state, and the next step (section 11). Mention any files from section 13 that were not attached. Ask the questions in section 12 if there are any. End with "Ready to continue with <next step>?" Then wait for the user's go.

## 1. Mission
- **Goal:** lançar o canal de YouTube **Palitoons**, com Shorts animados de humor em inglês para público global (13–45 anos), com personagens próprios no estilo "storytime".
- **Done looks like:** canal configurado (foto, banner, descrição, definições), elenco completo com bíblia e folhas, e Shorts publicados com o OK do João (3 a 5 por semana durante 6 semanas; revisão de retenção ao fim de 10).
- **Why it matters / context:** projeto separado do "Escravos do Sistema". O João quer que o Claude faça o trabalho; ele revê e corrige. Disse "podes avançar no automático" para o plano aprovado.

## 2. About the user (as relevant to this work)
- João Paulo de Jesus Henriques, empreendedor português, programador Flutter autodidata. Marca "Casa Criativa".
- PC Windows (dispositivo "jo-ohenriques") ligado pela app Claude desktop; pasta ligada C:\Users\Joaop\PALITOS. Usa a extensão Claude in Chrome (browser preferido); o GitHub está com sessão iniciada no Chrome dele.
- Contas: Metricool (grátis), Higgsfield (grátis), Canva, Adobe, Notion, Google Drive, GitHub (henriques-code).
- Referência de estilo: animações do **TheOdd1sOut** (James Rallison), com personagens próprios.

## 3. Style & communication
- **Language:** responder em **português europeu**. Conteúdo dos vídeos (títulos, diálogos, legenda no ecrã, hashtags) em **inglês**.
- **Tone:** direto, opiniões francas e sem rodeios ("quero a tua verdadeira opinião como especialista"). Dizer qual é a melhor opção e porquê.
- **Reply length:** curto a médio. Listas/tabelas quando há opções.
- **Formatting:** markdown com negritos, listas e tabelas. Entregar sempre ficheiros (PNG/MP4/MD/MP3) e guardá-los na pasta do projeto.
- **Working style:** mostrar exemplos visuais/áudio para ele escolher (opções A/B/C). Pedidos curtos ("sim", "faz essa modificação", "continua") são para executar logo. Em modo automático, decidir o razoável e dizer o que se decidiu.
- **Avoid:** OneDrive, misturar com o Escravos do Sistema, copiar personagens de terceiros, eco/graves a retumbar nas vozes.

## 4. Hard rules (word for word)
1. "não quero nada com o onedrive" → tudo fora do OneDrive. Pasta do projeto: **C:\Users\Joaop\PALITOS**.
2. Nunca alterar ficheiros de sistema do Windows ("fica combinado").
3. "não vais misturar com escravos do sistema. Os palitos é um Projeto a Parte".
4. Nada é publicado no YouTube, TikTok ou Instagram sem o OK explícito do João no chat, **por vídeo e por plataforma** (skill shorts-publicacao-com-ok).
5. "neste momento fica só o Youtube ligado, para publicar shorts".
6. "Vamos criar primeiro as personagens, só depois criamos a personalidade de cada um" (cumprido: personagens → bíblia).
7. Não reproduzir a personagem do TheOdd1sOut. Pode-se usar o estilo, nunca o personagem.
8. "vamos utilizar o Notion "Gestão do universo". google drive "Base de conhecimento ". e o GitHub , vai virar regra absoluta do projecto sem folga" → gestão no Notion, ficheiros no Drive, código no GitHub **Palitos** ("particular e não publico será privado").
9. Vozes: "grátis", "open source" (pesquisadas no GitHub), em inglês.

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1 | Usou C:\Users\Joaop\OneDrive\Ambiente de Trabalho\PALITOS | Nada no OneDrive: C:\Users\Joaop\PALITOS |
| 2 | Disse que a extensão do Chrome não estava ligada | Estava a correr ("já está") |
| 3 | Palitos de traço simples | "cria bonecos mais personalizados, palitos mais realistas" |
| 4 | Palitos de madeira 3D | "quero mais exemplos de bonecos que tu consegues desenhar" |
| 5 | 10 estilos | Estilo das animações TheOdd1sOut |
| 6 | Fósforo sem pescoço | "No fosforo coloca um pescoço" |
| 7 | Azeitona com palito na cabeça | "azeitona retira o bico que têm na cabeça" |
| 8 | Influencer genérico | Anel de luz + selo azul ("faz essa modificação") |
| 9 | Interpretou "narrador de histórias" como uma voz de narrador à parte | "narrador de historias é para o avô" |
| 10 | Vozes do Avô A–D (adultas) | "tenta encontrar uma voz e corresponda mais com a idade" → escolheu a 2.ª dos envelhecidos (F) |
| 11 | Influencer com af_bella | "ficava bem uma voz mais irritante" → opção C (af_nova) |
| 12 | Vozes com eco/graves (Avô com reforço de graves e tremido; Palito IA com aecho) | "retira os graves "eco"" → corte < 120 Hz, sem eco |
| 13 | Avô de costas com faixa branca que parecia sorriso/rugas que pareciam olhos | Corrigido pelo Claude (só tufos laterais e faixa fina) |

## 6. Decisions
| Decision | Why |
|---|---|
| Canal **Palitoons**, handle **@PalitoonsTV** | Escolha do João |
| Estilo storytime premium; assinatura: pescoço de palito de madeira | Escolha do João |
| Elenco atual (7): Matchy, Olive, Grandpa Stick, Gassy Gus, StickBot, Lagzilla, Lexi Likes | O João; **o Pal sai** ("o pai sai") |
| **Nomes em inglês** (tabela 8) | "os nomes ficam em inglês" |
| Vozes Kokoro-82M v3 todas aprovadas ("as vozes estão ok") | O João |
| Plano: folhas → 10 guiões → 3–5 Shorts/semana × 6 semanas → rever retenção ao fim de 10 | "correto podes avançar no automático" |
| Repositório GitHub **henriques-code/Palitos**, privado | O João |
| Animar em código (Python → SVG → rsvg-convert → ffmpeg) | Grátis e consistente |
| Legendas: voz + legenda no ecrã em inglês; português como faixa CC (.srt) + dobragem automática | Recomendação do Claude, usada por defeito (ver 12) |
| Vista "de lado" = cara em 3/4 (não perfil verdadeiro) | Recomendação do Claude; João não contestou |

## 7. Changed / rejected
- Pasta no OneDrive → C:\Users\Joaop\PALITOS (pasta antiga já apagada pelo João).
- "Sticky Situations" → Palitoons.
- Palito simples → madeira 3D → **storytime**.
- ❌ Bonecos de madeira 3D realistas (Gemini); ❌ 10 estilos testados.
- Elenco antigo (Pal, Toni, Prof, Avó Palmira, Gato Pau, Chef, Músculo, Bebé…) → elenco de 7; **Pal removido**.
- Nomes PT no ecrã (Fósforo, Azeitona, Avô, O Bufas, Palito IA, Gamer, Influencer) → nomes EN.
- Avô: bm_george tremido → bm_lewis envelhecido (F). Influencer: af_bella → af_nova (C). Palito IA: flanger+aecho → só flanger leve.
- ❌ Legenda queimada em português com voz em inglês (Claude desaconselhou: afasta o público global).
- ❌ Metricool marca 7521344 para o Palitoons (tem a Casa Criativa; plano grátis = 1 marca).
- ❌ Higgsfield gpt_image_2_6 (exige plano pago). ❌ XTTS e F5-TTS (licenças não comerciais).
- ❌ Música "Baby Shark" no guião 7 (direitos) → música original inventada.

## 8. Data & facts (exact)
| Item | Valor |
|---|---|
| Canal | Palitoons, @PalitoonsTV, ID **UCJMF4J-rWmiDric9CTchKpg** (Conta de Marca de joaopaulojesushenriques@gmail.com). Ainda sem foto, banner, descrição nem definições |
| Outros canais | Casa Criativa (@Casacriativa-2, ID UCx8cRA7yuFVuuYax7iI87Sw); Casa Criativa Studio - Dopamina Limpa (@dopaminalimpa) |
| Notion | Página **Gestão do universo**: id 41d39697-4f73-81b6-853a-f02f34dc080f (privada, com checklist de estado) |
| Drive | **Base de conhecimento** 1sInH8HcXtAH9nAmRmjpzD3hzhkMqMi0z · subpasta Vozes 1ByJXgRwN5ubmettwWzSEQoHRuUjZ7e_C · Personagens e estilo 1VuQwG2eIACzh9vjJ0C-stJW-9afAHDyc |
| Google Docs | Bíblia 11F3Ur5EKX0jUuwYzyaSvvrVrxH2FFlVYIeMtsqsSTc0 · 10 Guiões 1iw4V62-CKXWJnqu-XofjUiJf7_R5aSv0uou1Mu-zmU4 |
| GitHub | henriques-code/Palitos (privado), ramo main. Pastas codigo/ e docs/. .gitignore exclui png/jpg/mp3/mp4/wav/onnx/bin |
| Metricool | Grátis = 1 marca (ocupada: blogId 7521344, Casa Criativa), 20 posts/mês. Starter desde 16 €/mês (5 marcas, anual) |
| Formato Shorts | 1080×1920, 30 fps, H.264 CRF 20, AAC 192k; áudio −14 LUFS, pico ≤ −1.5 dBTP (masterizar.py) |
| Imagens do canal | Foto 800×800; banner 2048×1152, zona segura 1235×338 |
| S01 medido | 25,33 s; −14,88 LUFS; pico −2,77 dBTP; sem silêncios > 0,7 s; Whisper: 9 falas = legendas |
| Kokoro | kokoro-onnx; ficheiros kokoro-v1.0.onnx e voices-v1.0.bin (releases github.com/thewh1teagle/kokoro-onnx, model-files-v1.0) |
| Whisper | faster-whisper small.en, CPU int8; correr com HF_HUB_DISABLE_XET=1 e áudio como numpy (codigo/transcrever.py) |

**Elenco e vozes (aprovadas, v3; todas com highpass 120 Hz e −2 dB a 200 Hz):**
| Nome EN | PT | Voz Kokoro | Velocidade / efeito | Frase típica |
|---|---|---|---|---|
| Matchy | Fósforo | am_fenrir | 1.1, tom ×1.06 | "I'm totally calm. This is my calm face." |
| Olive | Azeitona (feminina) | bf_isabella | 0.95 | "Wow. Bold choice. Wrong, but bold." |
| Grandpa Stick | Avô | bm_lewis | 0.8, tom ×0.9, highpass 160, −4 dB a 250 Hz, lowpass 6000, tremolo 5.5 Hz d=0.15 | "Back in my day... we didn't have Wi-Fi. We had sticks. And we liked it!" |
| Gassy Gus | O Bufas | am_eric | 0.9, tom ×0.94 | "Nobody panic... but I ate the gas station burrito." |
| StickBot | Palito IA | am_echo | 1.0, flanger delay=1 depth=1.5 speed=6 | "Processing... Done! I have made it worse by 400%." |
| Lagzilla | Gamer | am_puck | 1.2, tom ×1.08 | "Real life is so laggy. Where's the respawn button?" |
| Lexi Likes | Influencer (feminina) | af_nova | 1.2, tom ×1.15, anasalada (EQ 1400/3200 Hz) | "Oh my gosh, you guys! Wait, wait, do that again, but for the content!" |

**Estilo storytime:** contorno K="#1E1A18", OW=11; madeira WOOD="#F2C98E", WOODSH="#D9A15F", WOODHI="#FBE3BA"; fontes Archivo Black (títulos) e Poppins 700/800 (legendas); caixa de legenda branca em cima (x 70, y 110, largura 940, raio 30). Cores dos 7 personagens: ver rig.py (CHARS).

**Expressões (rig.py, 10 + 2):** neutral, happy, laugh, angry, sad, surprised, scared, embarrassed, suspicious, sick (+ sleep, determined no rig2.py).
**Poses (rig.py, 8):** idle, talk, wave, point, shrug, facepalm, celebrate, crossed. **Poses extra (rig2.py, 16):** lado, costas, deitado, sentado, a andar, a correr, mãos ao ar, mãos na cabeça, polegar, braços abertos, pontapé, agachado, ao telefone, salto em estrela, a cair, a espreguiçar.

**Candidatos a novas personagens (candidatos.py; "coisas espetadas num palito"):** 1 Coco Swab (cotonete, vizinha cusca) · 2 Freezy (gelado, descontraído) · 3 Lolly (chupa-chupa, prima hiperativa) · 4 Prof. Pencil (lápis, professor/chefe) · 5 Chef Kebab (espetada, chef/empregado) · 6 Marsh (marshmallow, tímido que tosta) · 7 Mint (menta, par do Gus) · 8 Corny (cachorro de milho, desportista). Claude recomendou 5, 7, 4 e depois 6 e 1; total ≤ 10–12.

## 9. People, terms & names
- **People:** João (dono e decisor). TheOdd1sOut / James Rallison = referência de estilo.
- **Terms:** "palitos" = bonecos de palitos; "O Bufas" = Gassy Gus; "storytime" = estilo narrado; "no automático" = avançar sem pedir OK a cada passo (exceto publicar).
- **Código (codigo/):** premium.py (estilo), charsheet.py (cartões v2), anim2.py, sfx2.py, gerar_vozes.py (vozes oficiais; função falar(nome,texto,ficheiro)), teste_vozes.py, rig.py (character(c,expr,pose,cx,top,m,uid,blink)), rig2.py (pose2(c,pose,expr,cx,top,m,uid,phase,flip)), folhas.py, folhas2.py, candidatos.py, short01_password.py, masterizar.py, transcrever.py.
- **Docs (docs/ e PALITOS):** 03_Biblia_Personagens_Palitoons.md, 04_Guioes_Shorts_v1.md, S01_metadados.md, handoff-palitoons.md.
- **Skills do projeto:** shorts-qc-e-aprovacao, shorts-publicacao-com-ok, shorts-ricks-producao.

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| Bíblia das personagens | v1 final | PALITOS\03_Biblia_Personagens_Palitoons.md + Google Doc + GitHub | Fósforo narrador; Azeitona e Influencer femininas (propostas aceites) |
| Vozes | v3 aprovadas | PALITOS\vozes\ (00_Todas_as_vozes.mp3 + 7 MP3); opcoes\ | — |
| Vídeo de teste das vozes | Feito | PALITOS\Palitoons_teste_vozes.mp4 | — |
| Folhas de expressões e poses | Feitas (14) | PALITOS\folhas\NN_nome_expressoes/poses.png | — |
| Poses extra | Feitas (7 folhas) | PALITOS\folhas\NN_nome_poses_extra.png | lado = 3/4 |
| 10 guiões | v1 | PALITOS\04_Guioes_Shorts_v1.md + Google Doc | Ordem: 1→2→5→6→10→7→3→4→8→9 |
| S01 "Password Expired" | Renderizado + QC passa | PALITOS\shorts\S01_Password_Expired\ (MP4, .srt EN/PT, metadados, qc_fotogramas.png) | **À espera do OK** do João; não publicado |
| Candidatos a personagens | À espera de escolha | PALITOS\Palitoons_candidatos_personagens.png | — |
| Notion Gestão do universo | Atualizada | id acima | Atualizar a cada passo |
| Drive (ficheiros binários) | **Em falta** | — | Conector só aceita texto; Chrome file_upload só em aprovação automática |
| Transições suaves entre poses | Não iniciado | — | Fazer antes do S02 |
| Canal (foto, banner, definições) | Não iniciado | — | Refazer em storytime |

Pipeline do S01: `cd <pasta com kokoro-v1.0.onnx> && python3 codigo/short01_password.py <saida>` → vozes (gerar_vozes.falar), SFX sintetizados, frames SVG→PNG, masterizar.py, MP4 + .srt EN/PT. QC: ffprobe, loudnorm print_format=json, silencedetect n=-45dB d=0.7, transcrever.py, quadro de fotogramas.

## 11. Next steps
1. **Next action:** perguntar ao João quais das 8 personagens candidatas ficam; depois fazer as fichas na Bíblia, escolher vozes Kokoro, gerar folhas de expressões/poses e atualizar Notion, Drive (Doc) e GitHub.
2. Implementar transições suaves entre poses no rig (interpolação de braços/pernas).
3. Produzir o S02 "Count to Ten" (Matchy + Olive, fila do supermercado) usando rig2 e o QC completo; apresentar ao João.
4. Depois do OK ao S01: publicar pelo caminho que o João escolher (secção 12), sempre com OK por vídeo e plataforma.
5. Refazer foto de perfil e banner em storytime e configurar o canal (Privado por defeito, não é para crianças, Comédia, Inglês).

## 12. Open questions ⚠️
- Que personagens novas ficam? (candidatas 1–8; recomendadas 5, 7, 4, 6, 1)
- OK ao S01 "Password Expired"? Para que plataforma (só YouTube por agora)?
- Publicação: Metricool Starter pago (desde 16 €/mês), YouTube Studio pelo Chrome (Claude carrega só com aprovação automática), ou o João carrega à mão?
- Legendas: confirma voz + legenda no ecrã em inglês com português em CC? (o João tinha pedido "as legendas colocava em Português"; o Claude desaconselhou legenda PT queimada; usada a opção EN + CC PT por defeito)
- Drive: o João instala o Google Drive para computador (modo "Espelhar ficheiros" e "Add folder" à Base de conhecimento) ou muda o chat para aprovação automática?
- Placa gráfica do PC (para o Chatterbox, opcional): nome em Ctrl+Shift+Esc → Desempenho → GPU.

## 13. Re-attach checklist
- [ ] Ligar de novo a pasta C:\Users\Joaop\PALITOS na app Claude desktop ("Add folder"): código, folhas, vozes, S01.
- [ ] Palitoons_personagens_v2.png e Palitoons_candidatos_personagens.png (estão na pasta PALITOS): referência visual.
- [ ] No chat novo, o Claude volta a ligar o repositório henriques-code/Palitos (add_repo com push) e a descarregar os modelos Kokoro.

---
<sub>Audit: 13/13 sections · 9 rules · 13 corrections · 48 data points · secrets removed: none found · generated by active-memory</sub>
