# PCE — Diretrizes permanentes

> Decididas pelo João a 24/11/2026 (1–14 na v1.0; 15–23 na aprovação da v1.1). Valem para todas as versões, fases e departamentos do motor.
> Em caso de conflito com qualquer outro documento, **estas diretrizes vencem** (abaixo só das regras do canal em `rules.py` e da Bíblia).

## A missão (permanente)
1. **O motor existe para maximizar a retenção e o crescimento do canal**, não a qualidade técnica.
2. **Missão do Palitoons Engine: não criar vídeos.** Criar um sistema capaz de aprender continuamente quais os elementos que geram mais **retenção, rewatch, comentários, partilhas e crescimento**, e transformar esse conhecimento em episódios cada vez melhores.
3. **Aprender enquanto produz. Não aprender primeiro e produzir depois.**
4. **Toda a funcionalidade nova responde a uma pergunta:** *"Como é que isto aumenta a probabilidade de o espetador continuar a ver?"* Se não houver resposta, não entra.
5. **Ordem de preferência:** história forte > animação bonita · retenção > complexidade · **publicação consistente > perfeccionismo**.

## Como se decide
4. Quando houver conflito entre **qualidade visual**, **complexidade técnica** e **retenção**, **a retenção vence**.
5. O **Story Director tem prioridade sobre todos os departamentos visuais**: uma história forte vence uma animação bonita. Se o Story Director disser que uma cena não serve, nenhum departamento visual a "salva".

## Como o motor evolui
6. **Duas frentes paralelas**: ① **Aprendizagem** e ② **Produção**.
   - **Nenhuma fase pode atrasar a capacidade de produzir episódios.**
   - A aprendizagem não pode bloquear melhorias de produção.
   - Cada versão tem de deixar o motor **mais inteligente e mais rápido**, não só mais inteligente.
7. **Antes de cada nova versão** apresenta-se ao João: **ganhos esperados · risco técnico · impacto na retenção · impacto na velocidade de produção** (pasta `versoes/`).

## O que o motor guarda e aprende (depois de cada episódio)
8. **Sistema de aprendizagem contínua:** métricas, notas, estrutura da história, duração, tipo de twist e tipo de final → `knowledge/episodes/<ID>/`.
9. **Base de conhecimento dos episódios:** Hook, Conflito, Curiosidade, Twist, Punchline, Final e Scores de cada episódio (`card.yaml` + `scores.json`).
10. **Growth Director:** analisa os episódios vencedores, identifica elementos repetidamente associados a melhor retenção, cria relatórios comparativos e sugere novos testes.
11. **WINNERS REPORT** automático: episódios mais fortes, elementos comuns, tendências e hipóteses para os próximos episódios. Diz sempre o tamanho da amostra e nunca inventa números ("sem dado").

## O que o motor avalia antes de publicar
12. **Audience Director** avalia 4 janelas: **0–2 s**, **2–5 s**, **5–10 s** e a **recompensa final**.
13. **Early Exit Detector** marca cada momento em que um espetador pode abandonar o vídeo, com a razão e a correção sugerida.

## O que o João vê (v1.1)
15. **Só 3 indicadores para o utilizador:** **Viral Potential**, **Story Strength** e **Production Quality** (0–100). Todas as outras métricas e notas ficam **internas** (ficheiros e relatórios técnicos). Sem excesso de dashboards.

## Regras de produção (v1.1)
16. **Vida automática obrigatória:** todas as personagens recebem sempre piscar de olhos, respiração, micro-movimento e direção do olhar. Nenhuma personagem pode parecer estática.
17. **Proteção contra cortes** em todos os fotogramas: personagens, contadores, temporizadores, objetos importantes da história e elementos críticos do cenário.
18. **Veto do Story Director antes do render:** se falhar Hook, Conflito, Curiosidade, Twist ou Final, o motor alerta e para antes de desenhar.
19. **Audience Director:** foco em 0–2 s, 2–5 s, 5–10 s e payoff final; identificar momentos mortos e de risco de abandono.

## Dados e conclusões
20. **Todos os padrões atuais são hipóteses** (amostra: S03, S05, S06). Só os dados reais as podem confirmar.
21. **Correlation Report:** quando existirem métricas reais do YouTube, comparar retenção real, likes, comentários e rewatch estimado contra Hook, Curiosity, Payoff e Retention Score, para descobrir quais as notas que realmente se correlacionam com o desempenho.
22. **Antes da v1.2** apresentar: ganhos medidos · correlação com dados reais · impacto no tempo de produção · impacto na retenção.

## Cenários (26/11/2026)
24. **Cenários com dimensão e profundidade** (referência do João: estúdio de TV em perspetiva). A partir de agora todos os cenários novos são salas em perspetiva com:
    - parede do fundo, paredes laterais a fugir para um ponto de fuga, teto com estrutura/luzes e chão em ladrilho com perspetiva;
    - adereços do fundo mais pequenos (estão longe) e luz/vinheta para dar volume;
    - primeiro plano só nas bordas e abaixo da linha dos pés (câmara, microfone, cantos de mesa, mochila…), com parallax 1,3×;
    - **nunca tapa personagens** (o Framing Guard mede a sobreposição em todos os fotogramas) e nunca fica por cima das legendas;
    - contornos grossos e cor chapada, iguais aos bonecos; os bonecos não mudam.
    Cada cenário novo continua a precisar de "OK cenário <nome>" antes de ir para um episódio publicado.

## Dados reais
25. **Primeira leitura real (YouTube, 26/11/2026):** S06 92% visto, S03 72%. O S03 tem MAIS movimento e retém MENOS. Até haver n ≥ 5, movimento é hipótese fraca; história e duração ≤ 19 s explicam melhor estes dois casos.

## Remotion e Viral Director Mode (29/11/2026)
26. **Tudo passa para o Remotion (PCE v2.0-R).** O Python é o cérebro e a voz (histórias, vozes, lip sync, emoções, vida, som, notas); o Remotion é o corpo (câmara, luz, cenários, legendas, render). As personagens continuam a vir do rig aprovado (regra 22).
27. **Biblioteca fixa de câmaras:** CAM_HERO, CAM_CLOSE, CAM_EXTREME, CAM_TOP, CAM_SIDE, CAM_OVER_SHOULDER, CAM_PUSH, CAM_PULL, CAM_ORBIT, CAM_DUTCH — câmara 2.5D sobre um set 3D real. Cada plano justifica-se no YAML.
28. **Iluminação:** LIGHT_COMEDY por omissão (key 75%, rim 35%, sombra 20%, fundo 90%; brilhante, colorido, alegre; personagem bem iluminado, fundo ligeiramente mais escuro, rim subtil, sombra de contacto, cores saturadas) + LIGHT_CINEMA, LIGHT_SPOTLIGHT, LIGHT_TENSION, LIGHT_NIGHT, LIGHT_SUNSET, LIGHT_HORROR.
29. **Cenários:** nunca menos de 4 camadas, ideal 6 (o set do PCE tem 7): profundidade, movimento ambiente, sombra de contacto, primeiro plano, fundo e atmosfera. Os locais vêm do **ecossistema de Stickville (100 locais)** e repetem-se para criar universo.
30. **Cada vídeo tem no mínimo 3 cenários** (o exportador recusa menos).
31. **Nenhum momento visualmente igual durante mais de 2 s** (Rhythm Director antes do render + medição de píxeis depois).
32. **Viral Director Mode:** antes do guião, "Porque é que alguém iria ver até ao fim?"; conflito nos primeiros 2 s; 1.º fotograma com personagem + conflito + curiosidade; gancho, escalada, surpresa, twist, punchline; cada cena com emoção dominante indicada; Hook/Curiosity/Payoff/Rewatch/Viral calculados no fim.
33. **Poses:** biblioteca universal (158 poses, P0/P1/P2); uma pose nunca pertence a uma só personagem.

## Cortes (29/11/2026)
34. **"OK cortes": os cortes secos entre planos passam a ser permitidos** (substitui a regra antiga do doc 06). A nota de qualidade deixa de os penalizar e passa a medir "nada visualmente igual > 2 s"; o ritmo de planos desejado passa a 4–10 mudanças por 10 s. Continua proibido: cortar personagens, cartão final parado.

## Futuro
23. **Universe Director (planeado):** personagens, piadas, cenários e objetos recorrentes, para transformar a PalitoonsTV num universo reconhecível.

## Blender
14. **Continua congelado como experimental.** Só é reavaliado quando as três condições se juntarem:
    - existirem dados suficientes (o WINNERS REPORT mostrar que o limite é visual, e não de história);
    - houver necessidade real (algo que o motor 2D não consiga fazer);
    - o hardware o justificar (o PC atual tem uma Intel UHD integrada).
