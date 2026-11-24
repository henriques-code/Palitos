# PCE — Diretrizes permanentes

> Decididas pelo João a 24/11/2026. Valem para todas as versões, fases e departamentos do motor.
> Em caso de conflito com qualquer outro documento, **estas diretrizes vencem** (abaixo só das regras do canal em `rules.py` e da Bíblia).

## A missão
1. **O motor existe para maximizar a retenção e o crescimento do canal**, não a qualidade técnica.
2. **O objetivo do Palitoons Engine não é produzir episódios.** É criar um sistema que **aprende continuamente** quais os elementos que geram mais retenção, rewatch e crescimento.
3. **Aprender enquanto produz. Não aprender primeiro e produzir depois.**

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

## Blender
14. **Continua congelado como experimental.** Só é reavaliado quando as três condições se juntarem:
    - existirem dados suficientes (o WINNERS REPORT mostrar que o limite é visual, e não de história);
    - houver necessidade real (algo que o motor 2D não consiga fazer);
    - o hardware o justificar (o PC atual tem uma Intel UHD integrada).
