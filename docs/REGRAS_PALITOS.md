# REGRAS PALITOS ("OK regras", 29/11/2026; atualizado a 01/12/2026 — inclui o antigo MODO TURBO, que foi eliminado)

Em caso de conflito com as instruções gerais do projeto, vale esta lista. **Nomes:** episódios = **Episódio 1, 2, 3…** por ordem de publicação. Motor, indicadores e departamentos usam os nomes originais (PCE v1.x/v2.0-R, VP/SS/PQ, Story Director…). Lista completa em DICIONARIO_PALITOS.md.

Duas partes: as secções 1–6 dizem **o quê** (qualidade, elenco, cenários, câmara); a secção 7 diz **como** (processo TURBO, 01/12/2026). Autorizado pelo João a 01/12/2026: "se for necessário altera as regras". Objetivo: publicar todos os dias às horas fixas, gastar menos créditos, **sem perder qualidade**.

## 1. Separação e acessos
- Palitos é um projeto único, separado de Casa Criativa, Aquanautix e Escravos do Sistema. Quatro sítios: Notion (PALITOS — Gestão do universo), Drive (Base de conhecimento), GitHub (henriques-code/Palitos, privado) e PC (C:\Users\Joaop\PALITOS).
- Fora de PALITOS: só consultar e copiar, nunca alterar nem apagar. Dentro: pode apagar-se duplicados e o desatualizado. Nunca OneDrive e nunca ficheiros de sistema do Windows.
- **Regra de sincronização (01/12/2026): uma vez por dia, no fim do dia** (antes: no fim de cada bloco):
  1. **Notion** — 1 entrada: o que foi feito, decisões e próximo passo.
  2. **GitHub** — 1 commit com mensagem clara (ramo `pce-arquitetura`) e push para `henriques-code/Palitos`. (Push feito pelo terminal do Windows; no `git add` usar `-c core.autocrlf=input` para não apanhar ficheiros só por causa das quebras de linha.)
  3. **Google Drive** — sincroniza sozinho com a pasta `PALITOS` do PC; confirmar que os ficheiros novos entraram.
  4. **Docs do projeto Claude** (REGRAS, DICIONARIO, INDICE) só quando mudam regras ou nomes.
  Segredos (chaves, tokens, `client_secret.json`, `youtube.token.json`, `.freeso`) nunca vão para o GitHub nem para o Notion. Nunca palavras-passe.

## 2. Os 9 mandamentos da viralidade
1. **Frame 0 já em ação:** cara, conflito e texto grande no ecrã. Zero apresentação. O que decide tudo é o espectador não deslizar nos primeiros 1–2 s.
2. **Loop obrigatório:** o último plano liga ao primeiro, ou a piada final obriga a rever o início.
3. **Franquias, não episódios soltos:** 3 formatos fixos que se repetem. O formato que ganhar recebe 3 episódios novos na mesma semana.
4. **Uma estrela:** o Matchy é a cara do canal (cerca de 70% dos episódios); os outros entram como par dele. O elenco de 7 mantém-se.
5. **Variedade de mundo (30/11/2026):** no mínimo 3 cenários diferentes por episódio, todos com profundidade (secção 5-A). A variedade vem dos cenários, das câmaras e dos cortes. Nada visualmente igual mais de 2 s.
6. **Aprovações por franquia:** o João aprova o modelo de cada franquia uma vez; em cada episódio aprova só o guião e o vídeo final (2 aprovações, ver secção 7). O animatic e a prova visual são automáticos (só vão ao João se a nota for baixa ou junto com o vídeo final).
7. **Regra das 48 h:** ver "Visto vs. Deslizado" e a % vista. Abaixo da média do canal: corrigir ou matar o formato. Acima: duplicar.
8. **Comentários de propósito:** cada final deixa uma pergunta ou escolha. "Parte 2 amanhã" só quando a parte 2 existe.
9. **Meta de processo:** deslizes abaixo da média, mais de 80% visto, 1 franquia vencedora por mês. O milhão vem dos formatos vencedores.

## 3. Canal e publicação
- Palitoons (@PalitoonsTV), inglês, público 13–34. Nenhum vídeo fraco sai.
- 1 episódio por dia sem falhar, com reserva de 7. Horário (Lisboa): YouTube 21:00, Instagram 22:00, TikTok 23:00, Facebook com o Instagram. Trial Reels só pela app e só se o João o pedir (aí sim, com 2 ganchos A/B). Agendamento aos domingos às 15:00.
- Nada é publicado sem o OK do João no chat, por vídeo e por plataforma. Gastar dinheiro e ações irreversíveis também precisam de OK.
- Numeração: Episódio 1, 2, 3… pela ordem de publicação (tabela no Dicionário).

## 4. Elenco e vozes
- 7 personagens intocáveis: Matchy, Olive, Grandpa Stick, Gassy Gus, StickBot, Lagzilla, Lexi Likes. Personalidades da Bíblia v1. Vozes Kokoro aprovadas. Personagens novas só com ficha e "OK personagem <nome>". Mesmo modelo sempre (rig + rig_plus).

## 5. Cada episódio
- 15–22 s, melhor piada no fim, CTA, título simples, legendas grandes queimadas no vídeo. Nota viral ≥ 8.
- **Som:** −12 LUFS, pico ≤ −1 dBTP, sem silêncio > 0,7 s. Um som por ação, sem sobreposições, biblioteca com licenças; música baixa e só em cerca de metade dos episódios.
- **Marca do canal em todos os vídeos (29/11/2026):** logótipo PALITOONS (o mesmo da capa: pílula branca com contorno, palito e nome em Archivo Black) pequeno no canto superior esquerdo, acima da legenda (y < 110), durante o vídeo todo. Já está no PCE (BrandMark em Overlays.tsx). Os episódios 1–5 não a têm (decidido: não voltar a levantar).
- Caixa do CTA preta com letra amarela, sem tapar mãos nem corpo das personagens, acima de y ≈ 1560.
- Personagens completas (25–30% da altura) nos planos gerais; planos fechados só como na secção 5-B. Várias poses, movimento contínuo, reações exageradas. Cortes secos entre planos permitidos.
- **Sem riscos brancos de movimento (30/11/2026):** experimentados e retirados por decisão do João. Não desenhar speed lines junto às personagens.
- **Mínimo de 3 cenários diferentes por episódio** (30/11/2026), todos no padrão da secção 5-A.
- Cenários da biblioteca com "OK cenário" na primeira utilização; depois reutilizam-se sempre.

## 5-A. Padrão de cenários com profundidade (30/11/2026)

### Imagem-modelo oficial (exemplo de referência)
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
| L7 Atmosfera e movimento | papéis a voar, brilho do néon e do projetor, ecrãs a mexer | vapor, pó, neve, luz a piscar, bolhas |

### Regras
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

## 5-B. Planos e câmara ("OK planos fechados", 30/11/2026)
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

## 6. Motor (PCE — Palitoons Cinematic Engine)
- Existe para a retenção. Retenção vence visual; história forte > animação bonita; publicação consistente > perfeccionismo.
- Duas frentes (aprender e produzir); nada atrasa a produção. Render no Remotion. 3D/Blender arquivado.
- O João vê só 3 indicadores: Viral Potential (VP), Story Strength (SS) e Production Quality (PQ).

## 7. Processo TURBO (01/12/2026; antigo MODO_TURBO.md)
1. **Tudo no PC** (device_bash, pasta PALITOS). Render Remotion no PC (~2 min). Nada de clonar repo, instalar pacotes ou descarregar modelos na nuvem a cada episódio; modelos Kokoro em `PALITOS\modelos` (uma vez). MP4 nunca em chunks: `device_stage_files` direto. **Render:** nunca em paralelo, nunca loops de `sleep` longos, nunca `rm -rf` quando já existirem frames úteis; retomar sempre dos frames já renderizados.
2. **Radar 1× por dia, cache primeiro:** se `docs/crescimento/virais-HOJE.md` existe, usa-o; não gastar créditos vidIQ outra vez. `palitoons-viral-radar` e `palitoons-virais-do-dia` fazem a mesma recolha: corre-se só uma por dia e a outra lê a cache. Reserva de ideias aprovadas por score (≥ 80) para os dias seguintes.
3. **Só 2 aprovações por episódio:** "OK guião Episódio N" e "OK Episódio N <plataformas>". O João pode antecipar o 2.º como OK condicional ("OK Episódio N todas se QC ≥ 8"); então, se o QC passar, agenda-se sem perguntar. Storyboard/animatic: automáticos e internos. **Prova visual:** antes do render completo o Claude gera uma folha com ~6–8 frames-chave (abertura, cada cenário, momentos críticos/efeitos, fim/loop), verifica-a e corrige sozinho; **não pára para aval**. A folha vai ao João junto com o vídeo final, no 2.º OK. Só "OK cenário <nome>" continua a parar, e só para cenário novo.
4. **Só gancho A e capa A** por defeito. Gancho B só se o João for publicar Trial Reel.
5. **QC num só comando** + uma folha de fotogramas vista uma vez. Whisper só se as falas mudaram. Sem testes de espectador separados (a folha cobre-os).
6. **Lote:** vozes e renders de 3–4 episódios na mesma sessão; domingo 15:00 fecha-se a semana.
7. **Agendar em vez de "publicar já"**; 3 plataformas em paralelo (uma aba cada).
8. **Leitura mínima por tarefa:** guião = este doc + regras-shorts + radar do dia + últimas linhas de aprendizagens.csv. As skills `shorts-ricks-producao`, `shorts-publicacao-com-ok` e `shorts-qc-e-aprovacao` são de outro projeto ou duplicadas: não ler nem usar.
9. **Anti-repetição:** não repetir tema, cenário-chave ou final do episódio anterior.

**Fluxo de um dia (alvo ≤ 40 min de trabalho do Claude por episódio):** radar (cache) → guião (P1) → YAML + áudio → prova visual (interna, sem paragem) → render + QC (automático) → P2 (vídeo + folha de prova) → agendar 3 plataformas em paralelo → fim do dia: Notion + commit.
