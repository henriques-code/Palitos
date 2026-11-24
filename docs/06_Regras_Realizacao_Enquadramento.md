# Palitoons: regras de realização, enquadramento, animação e som

**Em vigor a partir de 23/11/2026, por decisão do João. Aplicam-se a todos os episódios, sem exceções.**

## 1. Enquadramento e área de segurança
- Nenhuma personagem nem elemento do cenário pode ficar cortado pelos limites do quadro.
- As personagens aparecem sempre de corpo inteiro (plano geral ou plano de conjunto), com cerca de 25–30% da altura do quadro.
- Toda a ação fica dentro da área de segurança do formato vertical 1080×1920:
  - 60 px de margem lateral;
  - nada abaixo de y ≈ 1600, porque essa zona fica tapada pela interface das apps;
  - nada por baixo da legenda.
- Não se usam grandes planos nem planos de pormenor que cortem a personagem ou o cenário.

## 2. Integração da personagem no cenário
- A escala e a perspetiva das personagens têm de ser coerentes com o cenário.
- Os pés assentam na linha de chão (CHAO) e levam sombra de contacto.
- As personagens são compostas dentro do décor, nunca coladas por cima. Tem de se ler ao mesmo tempo o boneco completo e o cenário completo.

## 3. Câmara
- Só se fazem movimentos suaves: zoom ou travelling até 5% no máximo, e paralaxe ligeira.
- O movimento de câmara nunca pode cortar personagens nem cenário.
- O ritmo vem da ação das personagens e da montagem entre planos de conjunto, não de zooms agressivos.

## 4. Poses e acting (folha de rotação)
Cada personagem tem um repertório de poses e usa várias em cada episódio:
- vistas de frente, 3/4, perfil e costas;
- ciclo de marcha (andar), sentado, a correr e de cócoras;
- poses de reação exageradas, com antecipação e exagero, coerentes com a personalidade da Bíblia.

## 5. Animação contínua
- Nenhuma personagem fica estática em cena.
- Em espera, cada personagem mantém um ciclo de "idle": respiração, pestanejar e transferência de peso.
- As personagens que não falam reagem com acting secundário (olhar, gestos, reações).
- O movimento segue os princípios de animação: antecipação, exagero, ação secundária e sobreposição (overlap).

## 6. Biblioteca de cenários aprovados
- Cada cenário aprovado pelo João é arquivado em `PALITOS\cenarios_aprovados\<nome>\` e fica disponível para outros episódios. O arquivo leva:
  - o código (função em `codigo/cenarios.py`);
  - renders de referência de dia e de noite, com as personagens ao corpo inteiro;
  - a ficha do cenário: data de aprovação e episódios onde foi usado.
- Um cenário aprovado não é redesenhado. Só pode variar a hora (dia ou noite), os adereços e o enquadramento, para cumprir a regra de originalidade.

## 7. Consistência de modelo
- Todos os episódios usam sempre o mesmo modelo de personagem aprovado (folha de modelo 2D: `rig.py`, com `rig_plus.py` depois do "OK toque").
- Não se alteram as proporções, as cores, o traço, a personalidade nem as vozes.

## 8. Desenho de som e mistura
- **Um som por ação:** cada efeito sonoro serve uma situação concreta (sincronizado com a ação ou a reação) e não há camadas de efeitos a tocar ao mesmo tempo.
- **Hierarquia da mistura:** 1.º diálogo, 2.º efeito da ação, 3.º ambiente ou música. Um efeito nunca tapa uma fala; se coincidir, baixa 6–10 dB ou desloca-se.
- **Espaçamento:** no máximo 1 efeito a cada ~2 s, salvo numa sequência cómica pensada para isso.
- **Música de fundo (opcional, por episódio):** só quando se enquadra no tom da cena. Fica baixa, a cerca de −20 a −25 dB abaixo do diálogo, com ducking automático nas falas, e corta ou muda na punchline para reforçar a piada. Se não acrescentar nada, o episódio fica sem música. Referência: música em cerca de metade dos episódios, no máximo; a piada e as vozes vêm primeiro.
- **Direitos da música:** só música criada por nós em código ou CC0, registada em `sons\sons_licencas.csv`. Nunca música com direitos nem sons em tendência do TikTok.
- **Masterização:** −12 LUFS integrados e pico ≤ −1,0 dBTP (inalterado). Sem silêncios mortos acima de 0,7 s; um ambiente discreto ou a música baixa preenche as pausas.

## 9. Controlo de qualidade (a acrescentar à lista de QC)
- [ ] Nenhum fotograma com personagem ou cenário cortado (verificar na folha de contacto)
- [ ] Personagens de corpo inteiro, a cerca de 25–30% da altura, dentro da área de segurança
- [ ] Zoom ≤ 5% em todos os planos
- [ ] Pelo menos 3 poses diferentes por personagem principal (incluindo perfil ou costas quando a ação o pede)
- [ ] Nenhuma personagem parada mais de 1 s sem "idle"
- [ ] Cenário retirado da biblioteca de aprovados, ou novo cenário aprovado pelo João antes do render
- [ ] Modelo de personagem igual à folha de modelo aprovada
- [ ] Nenhum momento com 2 ou mais efeitos sobrepostos; nenhum efeito a tapar falas
- [ ] Música (se existir) baixa, com ducking nas falas, CC0 ou própria e registada no CSV
