# active-memory handoff: Palitoons — canal de YouTube de humor com bonecos de palitos

**Handoff #1** · 2026-11-18 · Lineage: #1 (2026-11-18): conceito, criação do canal @PalitoonsTV, escolha do estilo "storytime" e desenho dos 7 personagens v2

## 0. Instructions for Claude (read first)

You are continuing work from a previous chat. That chat is gone; this file is the complete context and the source of truth.

1. Read this whole file before replying.
2. Follow sections 3 (Style), 4 (Hard rules) and 5 (Corrections) in every reply, for the rest of this chat. They override your defaults.
3. Use the values in section 8 exactly. Never round, re-estimate, or "correct" them.
4. Do not suggest anything listed in section 7 (Changed / rejected) again unless the user brings it up.
5. Code word: None active. If the user types /amcodeword, start every reply with the phrase they choose (default "Yes Boss!").
6. Your first reply: at most 5 lines covering the goal, the current state, and the next step (section 11). Mention any files from section 13 that were not attached. Ask the questions in section 12 if there are any. End with "Ready to continue with <next step>?" Then wait for the user's go.

## 1. Mission
- **Goal:** lançar o canal de YouTube **Palitoons**, com Shorts animados de humor em inglês para público global (13–45 anos), com personagens próprios no estilo "storytime".
- **Done looks like:** canal configurado (foto, banner, descrição, definições), elenco com bíblia, fichas e folhas de produção, e Shorts animados publicados com o OK do João.
- **Why it matters / context:** projeto separado do "Escravos do Sistema". O João quer que o Claude faça o trabalho; ele revê e corrige.

## 2. About the user (as relevant to this work)
- João Paulo de Jesus Henriques, empreendedor português, programador Flutter autodidata. Marca "Casa Criativa".
- Trabalha num PC Windows (dispositivo "jo-ohenriques"), ligado pela app Claude desktop. Usa a extensão Claude in Chrome (o browser preferido).
- Tem conta no Metricool (grátis), no Higgsfield (plano grátis), no Canva e no Adobe.
- As referências de estilo de que gosta são as animações do **TheOdd1sOut** (James Rallison), mas com personagens próprios.

## 3. Style & communication
- **Language:** responder em **português europeu**. O conteúdo dos vídeos (títulos, diálogos, legendas, hashtags) é em **inglês**.
- **Tone:** direto, com opiniões francas e sem rodeios. Dizer qual é a melhor opção e porquê.
- **Reply length:** curto a médio. Listas quando há opções para comparar.
- **Formatting:** markdown com negritos, listas e tabelas. Entregar sempre ficheiros (PNG/MP4/MD) e guardá-los na pasta do projeto.
- **Working style:** mostrar exemplos visuais para ele escolher. Pedidos curtos, como "da-me exemplos" ou "faz essa modificação", são para executar logo. Fases: primeiro o visual dos personagens, depois as personalidades.
- **Avoid:** OneDrive, misturar com o Escravos do Sistema, copiar personagens de terceiros.

## 4. Hard rules (word for word)
1. "não quero nada com o onedrive" → guardar e criar todos os ficheiros fora do OneDrive. A pasta do projeto é **C:\Users\Joaop\PALITOS**.
2. Nunca alterar ficheiros de sistema do Windows ("fica combinado").
3. "não vais misturar com escravos do sistema. Os palitos é um Projeto a Parte".
4. Nada é publicado no YouTube, TikTok ou Instagram sem o OK explícito do João no chat, **por vídeo e por plataforma** (regra da skill shorts-publicacao-com-ok).
5. "neste momento fica só o Youtube ligado, para publicar shorts".
6. "Vamos criar primeiro as personagens, só depois criamos a personalidade de cada um".
7. Não reproduzir a personagem do TheOdd1sOut (o boneco branco em forma de feijão com sombra azul). Pode-se usar o estilo, nunca o personagem.

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1 | Usou a pasta C:\Users\Joaop\OneDrive\Ambiente de Trabalho\PALITOS | Nada no OneDrive. Ficou C:\Users\Joaop\PALITOS |
| 2 | Disse que a extensão do Chrome não estava ligada | O João tinha-a a correr. Era configuração e afinal ficou ligada ("já está") |
| 3 | Bonecos de palito com traço simples | "cria bonecos mais personalizados, palitos mais realistas" |
| 4 | Palitos de madeira 3D com elenco | "quero que mudes o boneco, quero mais exemplos de bonecos que tu consegues desenhar" |
| 5 | Mostrou 10 estilos | O João quer o estilo das animações TheOdd1sOut (enviou o link e duas capturas) |
| 6 | Fósforo sem pescoço visível | "No fosforo coloca um pescoço" |
| 7 | Azeitona com palito espetado na cabeça | "azeitona retira o bico que têm na cabeça" |
| 8 | Influencer genérico | Acrescentar o anel de luz atrás da cabeça e o selo de verificado azul ("faz essa modificação") |

## 6. Decisions
| Decision | Why |
|---|---|
| Nome do canal **Palitoons** (palito + cartoon) | Escolha do João |
| Handle **@PalitoonsTV** | @Palitoons estava ocupado |
| Estilo **"storytime" premium**: contorno grosso, sombra lisa de um lado, cenários pintados, expressões exageradas | O João gostou do exemplo; inspirado no TheOdd1sOut |
| Assinatura visual: **pescoço de palito de madeira** em todos os personagens | Identidade do Palitoons |
| Elenco atual: Fósforo, Azeitona, Avô, O Bufas, Palito IA, Gamer, Influencer | Lista do João |
| Publicar só no YouTube Shorts por agora, via Metricool | Decisão do João |
| Animar em código (Python → SVG → rsvg-convert → ffmpeg) | Grátis e consistente. O João aceitou os exemplos |

## 7. Changed / rejected
- Pasta C:\Users\Joaop\OneDrive\Ambiente de Trabalho\PALITOS → C:\Users\Joaop\PALITOS (sem OneDrive). A pasta antiga ficou vazia e pode ser apagada pelo João.
- Nome "Sticky Situations" → Palitoons (todas as variantes do handle estavam ocupadas: @StickySituations, -TV, -Toons, -Studio, @TheStickySituations, @sticky.situations, @StickySitch).
- Estilo palito simples (Alan Becker) → palito de madeira 3D → **storytime** (o atual).
- ❌ Bonecos de madeira realistas em 3D (imagem do Gemini, "O Mundo em Palito"): bons para miniaturas, mas inviáveis de animar em código. Não foram adotados.
- ❌ 10 estilos testados (clássico, madeira, palito e azeitona, giz, caderno, néon, plasticina, pixel, recorte, silhueta): substituídos pelo storytime.
- Elenco antigo (Pal, Toni, Fósforo antigo, Prof, Avó Palmira, Gato Pau, Chef, Músculo, Bebé, etc.) → elenco atual de 7. O "Pal" (protagonista antigo) **não** está na lista atual (ver secção 12).
- Azeitona com palito na cabeça → sem palito, só com o pimento vermelho.
- ❌ Usar a marca atual do Metricool (blogId 7521344) para o Palitoons: tem ligado o canal Casa Criativa.
- ❌ Higgsfield para gerar imagens: o plano grátis recusa o modelo gpt_image_2_6 ("Requires basic plan or higher").

## 8. Data & facts (exact)
| Item | Valor |
|---|---|
| Canal novo | **Palitoons**, handle **@PalitoonsTV**, ID **UCJMF4J-rWmiDric9CTchKpg** (Conta de Marca do joaopaulojesushenriques@gmail.com). Ainda **sem** foto, banner, descrição nem definições |
| Outros canais na conta | Casa Criativa (@Casacriativa-2, ID UCx8cRA7yuFVuuYax7iI87Sw, 8 subscritores); Casa Criativa Studio - Dopamina Limpa (@dopaminalimpa) |
| Metricool | Marca blogId **7521344**, fuso Europe/Lisbon, com o YouTube **Casa Criativa** ligado. O Palitoons precisa de uma marca nova (por confirmar se o plano grátis permite uma segunda) |
| Higgsfield | Plano grátis, 1,1 créditos. Imagem com gpt_image_2_6 bloqueada no grátis |
| Canva | generate-image funciona com upload de referência. Exemplo gerado: media MAHbSwZrrSI |
| Repo da automação | C:\Users\Joaop\video-autopublisher (Remotion + publicadores para YouTube, TikTok e Instagram com trava de aprovação). No .env, as credenciais do YouTube, TikTok e Instagram estão VAZIAS; ElevenLabs e HF preenchidas. Pertence ao projeto Escravos do Sistema e não deve ser usado para os Palitoons sem decisão do João |
| Rede | Os uploads para upload.higgsfield.ai são bloqueados pelo proxy (a partir da cloud e do PC). O conector ElevenLabs falha a ligação |
| Formato dos Shorts | 1080×1920, 30 fps, H.264 CRF 20, AAC 160k, loudnorm I=-14 TP=-1.5 |
| Imagens do canal | Foto 800×800; banner 2048×1152 com zona segura de 1235×338 ao centro |

**Estilo storytime (premium.py):** contorno K="#1E1A18", espessura OW=11. Madeira WOOD="#F2C98E", sombra WOODSH="#D9A15F", luz WOODHI="#FBE3BA". Fontes: Archivo Black (títulos) e Poppins 700/800 (legendas). Legendas numa caixa branca em cima (x 80, y 110, 920×170, raio 28).

**Os 7 personagens v2 (charsheet.py):**
| Personagem | Visual |
|---|---|
| Fósforo | Cabeça de fósforo vermelha #E3402F (sombra #B32A1F), pequena chama no topo, sobrancelhas carregadas, pescoço visível, camisola preta #2B2B2E, mãos na cintura |
| Azeitona | Cabeça verde #7FA03A (sombra #58772A), pimento vermelho #D9342B no topo como boina, sem palito, camisola às riscas branco/azul #2D4B7A, sorriso de lado |
| Avô | Pele #F3D9B5, boina cinzenta #6E6A5E, cabelo, sobrancelhas e bigode brancos, óculos redondos, casaco castanho #8A5A3C de botões, bengala |
| O Bufas | Cabeça amarelo-esverdeada #E4D79A, cara enjoada (olhos a meio-pau, boca ondulada, bochechas cheias #9FBF5A, suor), nuvens de gás verdes #B9D77A, camisola verde-tropa #7E8B4A, mão na barriga |
| Palito IA | Cabeça metálica #C9D2DD, visor escuro #14202E com olhos LED ciano #34E7FF e sorriso, antena com luz vermelha #FF4F5E, parafusos, camisola branca com circuitos, pescoço metálico |
| Gamer | Auscultadores verdes #39FF7A com microfone, cabelo escuro, olheiras e olhos raiados, hoodie roxo #4B2E83, comando, lata de energético verde |
| Influencer | Cabelo loiro #F4C84A com madeixa, óculos escuros, beicinho, casaco rosa #FF7EB6, telemóvel em selfie, **anel de luz atrás da cabeça**, **selo de verificado azul #1D9BF0** no cabelo |

## 9. People, terms & names
- **People:** João (dono e decisor). TheOdd1sOut / James Rallison = referência de estilo (não copiar o personagem).
- **Terms & nicknames:** "palitos" = bonecos de palitos (stickman). "O Bufas" = o personagem dos gases, com cara de enjoado. "storytime" = o estilo de animação narrada escolhido.
- **Names in use:** pasta C:\Users\Joaop\PALITOS. Código em C:\Users\Joaop\PALITOS\codigo\. Projeto claude.ai "Palitos". Skills do projeto: shorts-qc-e-aprovacao, shorts-publicacao-com-ok, shorts-ricks-producao; remotion-* para animação.

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| Canal YouTube Palitoons | Criado, não configurado | @PalitoonsTV | Faltam foto, banner, descrição e definições (vídeos em Privado por defeito, "não é para crianças", Comédia, Inglês) |
| Personagens (visual) | **Final v2** | PALITOS\Palitoons_personagens_v2.png | Aprovado com as 3 alterações |
| Exemplo animado storytime | Exemplo | PALITOS\Palitoons_exemplo_storytime.mp4 (13 s) | Faltam gestos de corpo, narração por voz e SFX reais |
| Frames estáticos storytime | Exemplo | PALITOS\Palitoons_estilo_premium_1.png e _2.png | Pal ao portátil; Pal e Avó no café |
| Conceito "Stickman Has Lag" | Rascunho | PALITOS\01_Stickman_Has_Lag.md | Escrito para o estilo antigo, adaptar ao elenco novo |
| Kit do canal | **Desatualizado** | PALITOS\02_Canal_YouTube_Sticky_Situations.md | Tem o nome antigo; reaproveitar passos e definições |
| Foto e banner antigos | Superados | PALITOS\Palitoons_foto_perfil_800.png, Palitoons_banner_2048x1152.png | No estilo de madeira; refazer em storytime |
| Outros testes | Arquivo | Palitoons_teaser_lag.mp4, Palitoons_estilos_boneco.png, Palitoons_novos_personagens.png, Palitoons_personagens.png, Palitoons_personagens_v1.png, Palitoons_estilo_storytime.png, referencia_estilo.jpg | Só referência |
| Código | Guardado | PALITOS\codigo\ (premium.py, charsheet.py, anim2.py, sfx2.py, wood.py, storytime.py, styles.py, anim.py, sfx.py) | charsheet.py importa premium.py e anim2.py |

Pipeline de render: `python3 anim2.py <ini> <fim>` gera PNGs (rsvg-convert) em frames2/, `python3 sfx2.py` gera o sfx2.wav, e depois:
`ffmpeg -framerate 30 -i frames2/f%04d.png -i sfx2.wav -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -af loudnorm=I=-14:TP=-1.5 -shortest out.mp4`

## 11. Next steps
1. **Next action:** escrever a **Bíblia das personagens** e as **fichas completas** (personalidade, feitio, frase típica, manias, relações) dos 7 personagens v2, como documento, e guardar uma cópia em C:\Users\Joaop\PALITOS.
2. Folhas de expressões faciais (8–12 por personagem).
3. Turnaround (frente, lado, costas) e folhas de poses.
4. Refazer a foto de perfil e o banner no estilo storytime e configurar o canal no YouTube Studio pelo Chrome.
5. Criar uma marca nova no Metricool para o Palitoons e ligar o @PalitoonsTV.
6. Guiões, depois storyboards, depois o primeiro Short completo (30–60 s, com narração), e por fim prompts para geradores de imagem.

O João listou o que quer criar: Bíblia, Fichas, Turnaround, Expressões, Guiões, Storyboards, Folhas de poses, Prompts. A ordem acima foi a recomendação do Claude, à espera do "avança".

## 12. Open questions ⚠️
- O **Pal** (protagonista antigo, de madeixa e camisola amarela) continua no elenco ou sai? Não está na lista atual de 7.
- Narração dos Shorts: voz do João, voz IA em inglês (ElevenLabs, com o conector a falhar), ou sem voz?
- O plano grátis do Metricool permite uma segunda marca? Se não: plano pago, ou publicar o Palitoons por outra via (com o OK do João).
- A pasta antiga e vazia no OneDrive pode ser apagada? Fica para o João fazer.

## 13. Re-attach checklist
- [ ] Palitoons_personagens_v2.png: referência visual do elenco aprovado.
- [ ] Palitoons_estilo_premium_1.png: referência do estilo storytime.
- [ ] Ligar de novo as pastas C:\Users\Joaop\PALITOS (código e ficheiros) e, se for preciso, C:\Users\Joaop\video-autopublisher na app Claude desktop ("Add folder").

---
<sub>Audit: 13/13 sections · 7 rules · 8 corrections · 31 data points · secrets removed: none found · generated by active-memory</sub>
