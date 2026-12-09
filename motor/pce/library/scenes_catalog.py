"""Ecossistema de cenários de Stickville (v2.0-R) — 100 locais reutilizáveis.

Não são 100 cenários soltos: são 10 bairros com locais que se ligam entre si, donos (personagens),
adereços recorrentes (easter eggs que voltam episódio após episódio) e luz por omissão.
Cada local é construído no set 3D do Remotion com 6–7 camadas (regra: nunca menos de 4):
  L1 fundo · L2 paredes/lados · L3 meio · L4 chão + sombras · L5 personagens · L6 primeiro plano · L7 atmosfera
Estado: "construído" (já existe em remotion/src/pce/scenes) ou "planeado" (especificado aqui, pronto a construir).
"""
from __future__ import annotations

import json
import os

# (id, nome, bairro, interior?, luz, donos/habituais, L1 fundo, L3 meio, L6 primeiro plano, L7 atmosfera + movimento, recorrente, ganchos de história)
_D = [
    # ── 1 CENTRO (10)
    ("biblioteca", "Biblioteca Municipal", "Centro", 1, "LIGHT_COMEDY", "stickbot", "janela em arco, SILENCE, relógio", "estantes, mesa de leitura, globo", "carrinho de livros, planta", "raio de sol + pó, candeeiros a balançar", "letreiro SILENCE", "regras de silêncio, segredos em livros"),
    ("praca_central", "Praça de Stickville", "Centro", 0, "LIGHT_COMEDY", "todos", "câmara municipal, relógio da torre", "fonte, bancos, quiosque", "pombos, candeeiro", "água da fonte, pombos a voar, nuvens", "estátua do fundador (palito de fósforo)", "encontros, discursos, desafios públicos"),
    ("camara_municipal", "Câmara Municipal (gabinete do presidente)", "Centro", 1, "LIGHT_TENSION", "grandpa", "bandeiras, retrato do presidente", "secretária enorme, cofre", "candeeiro de pé, globo", "ventoinha do teto, papéis a voar", "carimbo gigante", "leis absurdas, burocracia"),
    ("correios", "Correios", "Centro", 1, "LIGHT_COMEDY", "grandpa", "cacifos numerados", "balcão, fila", "caixas de encomendas", "senha a mudar, tapete rolante", "encomenda que nunca chega", "esperas eternas, encomendas trocadas"),
    ("banco", "Banco de Stickville", "Centro", 1, "LIGHT_TENSION", "lexi", "cofre redondo, relógio", "balcões com vidro", "cordão de fila, planta", "luz fria a piscar, câmaras de segurança a rodar", "multibanco que come cartões", "assaltos falhados, PINs esquecidos"),
    ("esquadra", "Esquadra da Polícia", "Centro", 1, "LIGHT_TENSION", "stickbot", "quadro de suspeitos com fio vermelho", "secretárias, cela", "máquina de café, donuts", "luz fluorescente a falhar", "quadro com fotos dos amigos", "interrogatórios cómicos, mal-entendidos"),
    ("tribunal", "Tribunal", "Centro", 1, "LIGHT_TENSION", "grandpa", "brasão, cadeira do juiz", "bancos do júri, banco das testemunhas", "martelo, balaustrada", "pó no raio de luz, martelo a bater", "martelo dourado", "julgamentos absurdos (o Gus é o réu)"),
    ("museu", "Museu de Stickville", "Centro", 1, "LIGHT_COMEDY", "olive", "esqueleto de dinossauro palito", "vitrines, quadros", "cordão de segurança, segurança a dormir", "alarme laser, holofotes", "quadro com bigode desenhado", "coisas partidas, alarmes"),
    ("biblioteca_arquivo", "Arquivo secreto da biblioteca", "Centro", 1, "LIGHT_NIGHT", "stickbot", "estantes até ao infinito", "escada rolante de estantes", "lanterna, livro antigo", "pó denso, lanterna a varrer", "livro proibido", "mistérios, sustos"),
    ("estatua_fundador", "Monumento do Fundador", "Centro", 0, "LIGHT_SUNSET", "matchy", "estátua gigante de um fósforo", "relva, placa", "flores", "pássaros, folhas a cair", "a estátua muda de pose em cada episódio", "orgulho cívico, vandalismo acidental"),
    # ── 2 ESCOLA (10)
    ("sala_exame", "Sala de exame", "Escola", 1, "LIGHT_COMEDY", "gus, olive", "quadro FINAL EXAM, temporizador", "filas de carteiras", "carteira com teste F, mochila", "luzes fluorescentes, papéis", "teste com F vermelho", "silêncio, batota, pressão"),
    ("sala_aula", "Sala de aula", "Escola", 1, "LIGHT_COMEDY", "olive", "quadro, mapa-mundo", "carteiras, secretária do professor", "maçã, globo", "giz no ar, ventoinha", "mapa com Stickville a vermelho", "apresentações, perguntas impossíveis"),
    ("cantina", "Cantina", "Escola", 1, "LIGHT_COMEDY", "gus", "menu do dia, janela da cozinha", "mesas compridas, tabuleiros", "bandeja, pudim a tremer", "vapor dos tachos, pudim a tremer", "pudim verde misterioso", "comida estranha, batalhas de comida"),
    ("corredor_cacifos", "Corredor dos cacifos", "Escola", 1, "LIGHT_COMEDY", "lagzilla", "cacifos em fuga, troféus", "bebedouro, quadro de avisos", "cacifo aberto com tralha", "papéis a voar, porta a bater", "cacifo 404 (nunca abre)", "segredos, recados, correria"),
    ("ginasio", "Ginásio", "Escola", 1, "LIGHT_SPOTLIGHT", "matchy", "bancadas, cesto de basquete", "corda, cavalo de saltos", "bolas no chão", "bola a saltar, luz de holofote", "corda que ninguém sobe", "desporto, humilhação épica"),
    ("laboratorio", "Laboratório de ciências", "Escola", 1, "LIGHT_TENSION", "stickbot", "tabela periódica, quadro", "bancadas, frascos", "erlenmeyer a borbulhar", "bolhas, fumo colorido", "frasco que explode sempre", "experiências falhadas, explosões"),
    ("sala_professores", "Sala dos professores", "Escola", 1, "LIGHT_COMEDY", "grandpa", "máquina de café, cartaz SILENCE", "sofá, mesa", "pilha de testes", "vapor do café", "caneca 'Melhor Professor'", "o que os professores dizem dos alunos"),
    ("recreio", "Recreio", "Escola", 0, "LIGHT_COMEDY", "todos", "muro com graffiti, árvore", "escorrega, baloiços", "mochilas no chão", "folhas, baloiço a mexer", "árvore com nomes gravados", "desafios, apostas"),
    ("autocarro_escolar", "Autocarro escolar", "Escola", 1, "LIGHT_COMEDY", "gus, lagzilla", "janelas com paisagem a passar", "bancos em fila", "mochila, sanduíche", "paisagem a deslizar, solavancos", "banco de trás (lugar do Gus)", "viagens, enjoos, segredos"),
    ("gabinete_diretor", "Gabinete do diretor", "Escola", 1, "LIGHT_TENSION", "grandpa", "diplomas, relógio", "secretária, cadeira giratória", "cadeira do castigo", "ventoinha, relógio", "cadeira do castigo", "castigos, desculpas criativas"),
    # ── 3 BAIRRO RESIDENCIAL — casas das personagens (12)
    ("casa_matchy_sala", "Casa do Matchy — sala", "Bairro", 1, "LIGHT_COMEDY", "matchy", "parede com 12 extintores", "sofá ignífugo, TV", "extintor, comando", "fumo leve, faísca", "extintores por todo o lado", "o Matchy irrita-se e tudo arde"),
    ("casa_matchy_cozinha", "Casa do Matchy — cozinha", "Bairro", 1, "LIGHT_COMEDY", "matchy", "detetor de fumo, azulejos", "fogão, frigorífico", "panela, extintor", "fumo, detetor a piscar", "detetor de fumo que apita sempre", "cozinhar sem pegar fogo"),
    ("casa_olive", "Casa da Olive — sala", "Bairro", 1, "LIGHT_COMEDY", "olive", "estante organizada, quadro minimalista", "sofá verde, plantas", "chávena de chá, livro", "vapor do chá, gato a passar", "planta chamada 'Carlos'", "a única pessoa sensata"),
    ("casa_avo", "Casa do Avô — sala", "Bairro", 1, "LIGHT_SUNSET", "grandpa", "papel de parede às flores, retratos", "cadeirão, TV antiga com antena", "bengala, rádio", "pó, cuco do relógio", "TV com antena que ele ajusta sempre", "conselhos antigos, tecnologia"),
    ("casa_gus_wc", "Casa do Gus — casa de banho", "Bairro", 1, "LIGHT_COMEDY", "gus", "azulejos, ambientador", "sanita, banheira", "ambientador, revista", "nuvem verde, ambientador a disparar", "ambientador gasto", "o pior sítio para estar trancado"),
    ("casa_gus_quarto", "Casa do Gus — quarto", "Bairro", 1, "LIGHT_NIGHT", "gus", "janela com lua, posters", "cama, almofada de pum", "meias, feijão", "lua, cortinado a mexer", "almofada de pum", "noites barulhentas"),
    ("quarto_lagzilla", "Quarto gamer do Lagzilla", "Bairro", 1, "LIGHT_NIGHT", "lagzilla", "3 monitores RGB, posters de jogos", "cadeira gamer, secretária", "latas de energético, comando", "luzes RGB a ciclar, ventoinhas", "barra de 'LAG 999 ms'", "rage quit, vida real como jogo"),
    ("estudio_lexi", "Estúdio da Lexi", "Bairro", 1, "LIGHT_COMEDY", "lexi", "monitor de likes, cartaz #CONTENT", "porta, móvel, prateleira com troféus", "anel de luz, tripé", "anel de luz, contador a subir", "contador de likes", "tudo vira conteúdo"),
    ("lab_stickbot", "Laboratório do StickBot (garagem)", "Bairro", 1, "LIGHT_TENSION", "stickbot", "quadro com equações, ecrãs", "bancada, braço robótico", "ferramentas, cabos", "faíscas, LEDs a piscar", "carregador do StickBot", "invenções que levam tudo à letra"),
    ("jardim_vizinhos", "Jardins dos vizinhos", "Bairro", 0, "LIGHT_COMEDY", "todos", "casas, sebe", "relva, mangueira, grelhador", "anão de jardim", "aspersor, borboletas", "anão de jardim que muda de sítio", "rivalidades de vizinhos"),
    ("rua_bairro", "Rua do bairro", "Bairro", 0, "LIGHT_SUNSET", "todos", "casas coloridas, postes", "carros estacionados, caixa do correio", "caixote do lixo", "folhas, gato, candeeiros a acender", "gato laranja que observa tudo", "perseguições, entregas"),
    ("garagem_avo", "Garagem do Avô", "Bairro", 1, "LIGHT_TENSION", "grandpa", "ferramentas na parede", "carro antigo tapado", "caixas, bicicleta", "pó, lâmpada a balançar", "carro antigo que nunca pega", "relíquias, invenções do avô"),
    # ── 4 AVENIDA COMERCIAL (12)
    ("cinema", "Cinema Stickplex", "Avenida", 1, "LIGHT_CINEMA", "todos", "parede escura, projetor, EXIT", "filas de cadeiras com público", "pipocas, bebida", "feixe do projetor, luz do filme", "lugar 13 (sempre partido)", "silêncio, spoilers, sustos"),
    ("supermercado", "Supermercado", "Avenida", 1, "LIGHT_COMEDY", "matchy", "prateleiras em fuga, placas de corredor", "caixa self-checkout, carrinhos", "pirâmide de latas", "luz fluorescente, carrinho a rolar", "self-checkout rebelde", "filas, máquinas, promoções"),
    ("cafe", "Café da esquina", "Avenida", 1, "LIGHT_SUNSET", "olive", "menu de giz, máquina de café", "balcão, mesas", "chávena, croissant", "vapor, ventoinha", "barista que erra sempre o nome", "encontros, conversas"),
    ("restaurante_chique", "Restaurante chique", "Avenida", 1, "LIGHT_NIGHT", "lexi", "candelabro, janelas altas", "mesas com toalha, piano", "garrafa de vinho, vela", "velas a tremeluzir, piano", "empregado de mesa snob", "encontros desastrosos, contas"),
    ("pizzaria", "Pizzaria", "Avenida", 1, "LIGHT_COMEDY", "lagzilla", "forno a lenha, menu", "balcão, mesas", "caixa de pizza, ananás", "chamas do forno, queijo a esticar", "ananás proibido", "debates de pizza (episódio do ananás)"),
    ("loja_telemoveis", "Loja de telemóveis", "Avenida", 1, "LIGHT_COMEDY", "lexi", "parede de ecrãs", "balcão, expositores", "telemóvel de demonstração", "ecrãs a ciclar", "o mesmo modelo 'novo' todos os anos", "tecnologia, upgrades"),
    ("ginasio_fitness", "Ginásio fitness", "Avenida", 1, "LIGHT_SPOTLIGHT", "matchy", "espelhos, logo", "passadeiras, pesos", "garrafa de água, toalha", "passadeira a correr, suor", "máquina avariada", "resoluções de ano novo"),
    ("barbearia", "Barbearia", "Avenida", 1, "LIGHT_COMEDY", "grandpa", "espelhos, poste listrado", "cadeiras de barbeiro", "tesoura, pente", "poste a rodar, cabelo a cair", "cadeira que sobe sozinha", "cortes desastrosos"),
    ("centro_comercial", "Centro comercial", "Avenida", 1, "LIGHT_COMEDY", "lexi", "escadas rolantes, montras", "fonte, bancos", "sacos de compras", "escadas rolantes, fonte", "estátua de palito com selfie", "perder-se, saldos"),
    ("loja_jogos", "Loja de jogos", "Avenida", 1, "LIGHT_NIGHT", "lagzilla", "prateleiras de jogos, néon", "consolas de demonstração", "fila de pré-venda", "néon a piscar, ecrãs", "edição de colecionador esgotada", "lançamentos, filas"),
    ("lavandaria", "Lavandaria", "Avenida", 1, "LIGHT_COMEDY", "olive", "máquinas em fila", "cadeiras, mesa de dobrar", "cesto de roupa", "tambores a girar, espuma", "meia solitária", "esperas, roupa trocada"),
    ("farmacia", "Farmácia", "Avenida", 1, "LIGHT_COMEDY", "gus", "cruz verde, prateleiras", "balcão, senha", "cartaz anti-gases", "cruz a piscar", "cartaz anti-gases (sempre o Gus)", "vergonhas, sintomas"),
    # ── 5 ARENA E LAZER (10)
    ("campeonato", "Arena Stickville — palco", "Arena", 1, "LIGHT_SPOTLIGHT", "lexi", "faixa do campeonato, medidor", "colunas de som, mesa do júri", "público com telemóveis", "focos a varrer, fumo", "medidor de volume", "competições absurdas"),
    ("estadio", "Estádio de Stickville", "Arena", 0, "LIGHT_SPOTLIGHT", "matchy", "bancadas cheias, ecrã gigante", "campo, balizas", "bola, garrafa", "bandeiras, ola do público", "mascote do estádio", "golos falhados, kiss cam"),
    ("bowling", "Bowling", "Arena", 1, "LIGHT_NIGHT", "lagzilla", "pistas em fuga, néon", "bancos, sapatos", "bola, pinos", "bola a rolar, pinos a cair", "pino que nunca cai", "rivalidades"),
    ("karaoke", "Bar de karaoke", "Arena", 1, "LIGHT_SPOTLIGHT", "lexi", "ecrã de letras, palco pequeno", "mesas, microfone", "copos", "bola de espelhos, letras a passar", "microfone com feedback", "atuações horríveis"),
    ("parque_diversoes", "Parque de diversões", "Arena", 0, "LIGHT_SUNSET", "todos", "roda gigante, montanha-russa", "carrossel, barraca de tiro", "algodão doce", "roda a girar, luzes", "peluche impossível de ganhar", "medos, enjoos"),
    ("casa_assombrada", "Casa assombrada do parque", "Arena", 1, "LIGHT_HORROR", "gus", "corredor de espelhos", "esqueletos, teias", "abóbora, vela", "névoa, morcegos, luz a falhar", "fantasma de cartão", "sustos (bufas de susto)"),
    ("piscina", "Piscina municipal", "Arena", 0, "LIGHT_COMEDY", "matchy", "prancha, bancadas", "piscina, boias", "toalha, chinelos", "reflexos da água, ondas", "o Matchy não se pode molhar", "medo da água, mergulhos"),
    ("cinema_drive_in", "Cinema drive-in", "Arena", 0, "LIGHT_NIGHT", "lexi", "ecrã gigante, estrelas", "carros", "pipocas no tablier", "feixe, estrelas", "carro do avô", "encontros"),
    ("salao_jogos", "Salão de jogos arcade", "Arena", 1, "LIGHT_NIGHT", "lagzilla", "máquinas arcade em fila, néon", "mesa de air hockey", "fichas, máquina de garras", "ecrãs a piscar, garra", "máquina de garras viciada", "recordes, batota"),
    ("mini_golfe", "Mini-golfe", "Arena", 0, "LIGHT_COMEDY", "grandpa", "moinho, castelo", "buracos, obstáculos", "taco, bola", "moinho a rodar", "buraco 18 impossível", "paciência zero"),
    # ── 6 TECH PARK (10)
    ("estudio_tv", "Estúdio de TV — Studio A", "Tech Park", 1, "LIGHT_SPOTLIGHT", "lexi, stickbot", "ON AIR, STUDIO A, ecrã de emissão", "mesa de produção, monitores", "câmara REC, microfone de vara", "focos, cones de luz, cabos", "luz ON AIR", "diretos que correm mal"),
    ("escritorio_startup", "Escritório da startup", "Tech Park", 1, "LIGHT_COMEDY", "lexi", "janelas de vidro, logo", "secretárias, puff, mesa de pingue-pongue", "portátil, café", "ecrãs, cadeira a rodar", "post-it 'DISRUPT'", "reuniões inúteis"),
    ("data_center", "Centro de dados", "Tech Park", 1, "LIGHT_NIGHT", "stickbot", "corredores de servidores", "racks com LEDs", "cabos, ventoinha", "LEDs a piscar, ar frio", "servidor 'NÃO DESLIGAR'", "a internet cai"),
    ("sala_reunioes", "Sala de reuniões", "Tech Park", 1, "LIGHT_COMEDY", "lexi", "ecrã de apresentação", "mesa comprida, cadeiras", "copos de água, comando", "slides a passar", "gráfico sempre a subir", "apresentações desastrosas"),
    ("estudio_podcast", "Estúdio de podcast", "Tech Park", 1, "LIGHT_NIGHT", "lexi, lagzilla", "espuma acústica, néon ON AIR", "mesa, microfones", "auscultadores", "néon, ondas sonoras", "podcast com 3 ouvintes", "opiniões quentes"),
    ("loja_robotica", "Loja de robótica", "Tech Park", 1, "LIGHT_TENSION", "stickbot", "robôs em vitrines", "balcão, peças", "braço robótico", "LEDs, robôs a acenar", "o 'primo' do StickBot", "família robô"),
    ("centro_esports", "Arena de eSports", "Tech Park", 1, "LIGHT_SPOTLIGHT", "lagzilla", "ecrã gigante, placard", "postos de jogo em palco", "público, troféu", "luzes RGB, confettis", "troféu do Lagzilla (2.º lugar)", "finais, lag no momento decisivo"),
    ("fabrica_robos", "Fábrica de robôs", "Tech Park", 1, "LIGHT_TENSION", "stickbot", "linha de montagem em fuga", "braços industriais", "caixas, peças", "tapete rolante, faíscas", "StickBot defeituoso n.º 2", "clones, avarias"),
    ("cowork", "Espaço cowork", "Tech Park", 1, "LIGHT_SUNSET", "olive", "parede de tijolo, plantas", "mesas partilhadas", "portátil, chávena", "luz pela janela, vapor", "planta sempre a morrer", "vizinhos de mesa irritantes"),
    ("cabine_vr", "Cabine de realidade virtual", "Tech Park", 1, "LIGHT_NIGHT", "lagzilla", "grelha de néon", "plataforma VR", "óculos VR", "grelha a pulsar", "o Lagzilla não sai do jogo", "confundir jogo e vida real"),
    # ── 7 SAÚDE E SERVIÇOS (8)
    ("consultorio", "Consultório médico", "Serviços", 1, "LIGHT_COMEDY", "gus", "esqueleto, tabela de visão", "marquesa, secretária", "estetoscópio", "relógio, papel da marquesa", "esqueleto que muda de pose", "diagnósticos ridículos"),
    ("sala_espera", "Sala de espera", "Serviços", 1, "LIGHT_COMEDY", "grandpa", "ecrã de senhas, relógio", "cadeiras em fila", "revistas velhas", "senha a mudar, relógio", "revista de 1998", "esperas eternas"),
    ("dentista", "Dentista", "Serviços", 1, "LIGHT_TENSION", "matchy", "raio-X, quadro de dentes", "cadeira do dentista", "broca, babete", "candeeiro, broca a zumbir", "broca", "medos"),
    ("hospital_corredor", "Corredor do hospital", "Serviços", 1, "LIGHT_TENSION", "todos", "corredor em fuga, sinais", "macas, cadeira de rodas", "máquina de venda", "luz a falhar, maca a passar", "maca sem travões", "correrias, urgências"),
    ("veterinario", "Veterinário", "Serviços", 1, "LIGHT_COMEDY", "olive", "cartazes de animais", "marquesa, gaiolas", "trela, osso", "rabo a abanar, gato a fugir", "gato laranja do bairro", "animais do bairro"),
    ("bombeiros", "Quartel dos bombeiros", "Serviços", 1, "LIGHT_SPOTLIGHT", "matchy", "camião vermelho, varão", "capacetes, mangueiras", "extintor", "luz rotativa, sirene", "foto do Matchy 'Procurado'", "o Matchy é o inimigo n.º 1"),
    ("oficina", "Oficina de carros", "Serviços", 1, "LIGHT_TENSION", "grandpa", "ferramentas, pneus", "carro no elevador", "lata de óleo", "faíscas, elevador a subir", "carro do avô (outra vez)", "reparações caras"),
    ("cabeleireiro", "Salão de beleza", "Serviços", 1, "LIGHT_COMEDY", "lexi", "espelhos com lâmpadas", "cadeiras, secadores", "produtos", "secador a soprar, espuma", "penteado impossível", "transformações"),
    # ── 8 NATUREZA (10)
    ("parque", "Parque da cidade", "Natureza", 0, "LIGHT_COMEDY", "olive", "árvores em camadas, lago", "bancos, coreto", "arbustos, flores", "folhas, patos, nuvens", "pato rabugento", "piqueniques, corridas"),
    ("praia", "Praia de Stickville", "Natureza", 0, "LIGHT_SUNSET", "lexi", "mar, horizonte, sol", "guarda-sóis, nadador-salvador", "balde, castelo de areia", "ondas, gaivotas", "castelo de areia que cai sempre", "verão, queimaduras"),
    ("lago", "Lago dos patos", "Natureza", 0, "LIGHT_COMEDY", "grandpa", "montanhas, nuvens", "barco a remos, cais", "canas, juncos", "água a ondular, patos", "o pato rabugento", "pescarias, quedas na água"),
    ("floresta", "Floresta", "Natureza", 0, "LIGHT_TENSION", "todos", "árvores em várias profundidades", "trilho, tronco caído", "cogumelos, arbustos", "raios de luz, folhas, pássaros", "sinal 'NÃO ENTRAR'", "perder-se, campismo"),
    ("parque_campismo", "Parque de campismo", "Natureza", 0, "LIGHT_NIGHT", "todos", "céu estrelado, montanhas", "tendas, fogueira", "marshmallows", "fogueira a crepitar, vagalumes", "o Matchy não pode estar perto da fogueira", "histórias de terror"),
    ("montanha", "Topo da montanha", "Natureza", 0, "LIGHT_SUNSET", "matchy", "vale e cidade lá em baixo", "rochas, bandeira", "mochila", "vento, nuvens a passar", "bandeira de Stickville", "conquistas épicas"),
    ("quinta", "Quinta do tio", "Natureza", 0, "LIGHT_COMEDY", "grandpa", "celeiro, moinho", "trator, galinheiro", "feno, balde", "galinhas, moinho", "galo que acorda tarde", "vida rural vs. cidade"),
    ("jardim_botanico", "Estufa botânica", "Natureza", 1, "LIGHT_COMEDY", "olive", "vidro em arco, plantas gigantes", "planta carnívora", "regador, vasos", "vapor, gotas", "planta carnívora com fome", "sustos verdes"),
    ("cascata", "Cascata", "Natureza", 0, "LIGHT_COMEDY", "lexi", "cascata, arco-íris", "rochas, ponte", "plantas", "água a cair, névoa", "arco-íris para selfies", "selfies perigosas"),
    ("ilha_deserta", "Ilha deserta", "Natureza", 0, "LIGHT_SUNSET", "todos", "mar sem fim", "palmeira, cabana", "SOS na areia", "ondas, coqueiros", "bola de vólei com cara", "náufragos"),
    # ── 9 TRANSPORTES (8)
    ("estacao_comboio", "Estação de comboio", "Transportes", 1, "LIGHT_COMEDY", "grandpa", "painel de partidas, relógio", "plataforma, bancos", "mala, pombo", "comboio a passar, painel a rodar", "comboio sempre atrasado", "partidas, perder o comboio"),
    ("comboio", "Dentro do comboio", "Transportes", 1, "LIGHT_COMEDY", "todos", "janelas com paisagem", "bancos frente a frente", "mala, bilhete", "paisagem a deslizar, abanões", "revisor desconfiado", "viagens, segredos"),
    ("aeroporto", "Aeroporto — controlo de segurança", "Transportes", 1, "LIGHT_TENSION", "stickbot", "painel de voos, janela com avião", "detetor de metais, tapete", "tabuleiros", "luz do detetor, tapete a rolar", "detetor que apita com o StickBot", "segurança, malas"),
    ("aviao", "Dentro do avião", "Transportes", 1, "LIGHT_NIGHT", "gus", "janelas ovais, nuvens", "bancos, corredor", "carrinho de bebidas", "nuvens a passar, turbulência", "o Gus no lugar do meio", "vizinhos de lugar, turbulência"),
    ("autocarro", "Autocarro da cidade", "Transportes", 1, "LIGHT_COMEDY", "olive", "janelas, rua a passar", "bancos, varões", "sacos", "rua a deslizar, travagens", "condutor apressado", "lugares, paragens perdidas"),
    ("elevador", "Elevador", "Transportes", 1, "LIGHT_COMEDY", "matchy", "painel de andares, espelho", "corrimão", "planta de plástico", "números a mudar, música de elevador", "música de elevador", "silêncios constrangedores (episódio do riso)"),
    ("parque_estacionamento", "Parque de estacionamento", "Transportes", 1, "LIGHT_NIGHT", "lexi", "pilares numerados, rampas", "carros", "barreira, cone", "luzes a falhar, eco", "lugar sempre ocupado", "perder o carro"),
    ("bomba_gasolina", "Bomba de gasolina", "Transportes", 0, "LIGHT_NIGHT", "matchy", "loja de conveniência", "bombas, carro", "balde, rodo", "néon, mosquitos", "PROIBIDO FÓSFOROS (para o Matchy)", "perigo constante"),
    # ── 10 ESPECIAIS E NOITE (10)
    ("telhado_noite", "Telhado à noite", "Especiais", 0, "LIGHT_NIGHT", "olive", "skyline com janelas acesas, lua", "antenas, chaminé", "caixa de ar condicionado", "estrelas, janelas a acender", "antena do Avô", "conversas sérias, finais"),
    ("discoteca", "Discoteca", "Especiais", 1, "LIGHT_SPOTLIGHT", "lexi", "DJ, ecrã LED", "pista, bola de espelhos", "copos, segurança", "lasers, luzes a pulsar", "DJ que é o StickBot", "dança, vergonha"),
    ("casamento", "Salão de casamento", "Especiais", 1, "LIGHT_SUNSET", "todos", "arco de flores, janelas", "mesas redondas, bolo", "flores, copos", "pétalas a cair, velas", "bolo de 7 andares", "discursos, desastres"),
    ("funeral_planta", "Funeral do Carlos (a planta)", "Especiais", 0, "LIGHT_NIGHT", "olive", "cemitério de vasos", "vaso com flores", "guarda-chuva", "chuva, folhas", "Carlos (a planta)", "drama absurdo"),
    ("espaco", "Estação espacial", "Especiais", 1, "LIGHT_NIGHT", "stickbot", "janela para a Terra", "painéis, cápsula", "objetos a flutuar", "estrelas, objetos sem gravidade", "o StickBot no espaço", "episódios especiais"),
    ("sonho", "Mundo dos sonhos", "Especiais", 0, "LIGHT_SUNSET", "gus", "nuvens de algodão, ilhas a flutuar", "escadas no ar", "ovelhas", "nuvens a deslizar, brilhos", "ovelhas que contam", "pesadelos, sonhos"),
    ("videojogo", "Dentro do videojogo", "Especiais", 0, "LIGHT_COMEDY", "lagzilla", "céu pixelizado", "plataformas, moedas", "blocos '?'", "moedas a rodar, inimigos", "barra de vida", "a vida como um jogo"),
    ("natal_praca", "Praça no Natal", "Especiais", 0, "LIGHT_NIGHT", "todos", "árvore gigante, luzes", "mercado de Natal", "presentes", "neve a cair, luzes a piscar", "árvore que o Matchy incendeia todos os anos", "especial de Natal"),
    ("halloween_rua", "Rua no Halloween", "Especiais", 0, "LIGHT_HORROR", "gus", "casas decoradas, lua cheia", "abóboras, porta", "saco de doces", "névoa, morcegos", "abóbora com a cara do Gus", "especial de Halloween"),
    ("tribunal_internet", "Tribunal da Internet", "Especiais", 1, "LIGHT_SPOTLIGHT", "lexi", "comentários gigantes a passar", "púlpito de likes", "emojis", "comentários a cair, likes", "juiz que é um 'like'", "cancelamentos, polémicas"),
]

BUILT = {"biblioteca", "cinema", "campeonato"}                 # já construídos no Remotion (set 3D, 7 camadas)
# rascunhos procedurais (gen/gerar_cenarios.py): 7 camadas, por aprovar ("OK cenário <nome>")
import pathlib as _pl
_EN = _pl.Path(__file__).resolve().parents[3] / "gen" / "ingles.txt"
PROC = {l.split("|")[0] for l in _EN.read_text(encoding="utf-8").splitlines() if l.strip()} if _EN.exists() else set()
BUILT_PCE = {"estudio_tv", "sala_exame", "estudio_lexi"}       # construídos no motor Python (por portar)


def catalog() -> list[dict]:
    out = []
    for (sid, nome, bairro, interior, luz, donos, l1, l3, l6, l7, rec, ganchos) in _D:
        estado = "construído (Remotion)" if sid in BUILT else ("construído (PCE Python, por portar)" if sid in BUILT_PCE else ("rascunho (procedural, por aprovar)" if sid in PROC else "planeado"))
        out.append({
            "id": sid, "nome": nome, "bairro": bairro, "tipo": "interior" if interior else "exterior", "luz": luz,
            "donos": donos, "estado": estado,
            "camadas": {"L1_fundo": l1, "L2_paredes_lados": "paredes laterais em perspetiva" if interior else "edifícios/árvores laterais em fuga",
                        "L3_meio": l3, "L4_chao_sombras": "chão em planta (visto de cima) + sombras de contacto",
                        "L5_personagens": "plano das personagens (z = 0)", "L6_primeiro_plano": l6, "L7_atmosfera": l7},
            "movimento_ambiente": [x.strip() for x in l7.split(",")],
            "recorrente": rec, "ganchos": ganchos,
        })
    return out


def export(json_path: str, md_path: str) -> dict:
    cat = catalog()
    assert len(cat) == 100, len(cat)
    assert len({c["id"] for c in cat}) == 100
    os.makedirs(os.path.dirname(json_path), exist_ok=True)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
    bairros = list(dict.fromkeys(c["bairro"] for c in cat))
    md = ["# Ecossistema de cenários de Stickville — 100 locais", "",
          "> Gerado por `motor/pce/library/scenes_catalog.py`. Os mesmos locais voltam em vários episódios: familiaridade = universo.",
          "> Cada local tem 7 camadas (mínimo absoluto 4), movimento ambiente e um **elemento recorrente** (easter egg).", "",
          f"Construídos no Remotion: {', '.join(sorted(BUILT))} · no motor Python (por portar): {', '.join(sorted(BUILT_PCE))} · restantes: planeados.", ""]
    for b in bairros:
        rows = [c for c in cat if c["bairro"] == b]
        md += [f"## {b} ({len(rows)})", "", "| ID | Local | Luz | Donos | Elemento recorrente | Movimento ambiente | Ganchos | Estado |", "|---|---|---|---|---|---|---|---|"]
        for c in rows:
            md.append(f"| `{c['id']}` | {c['nome']} | {c['luz']} | {c['donos']} | {c['recorrente']} | {', '.join(c['movimento_ambiente'])} | {c['ganchos']} | {c['estado']} |")
        md.append("")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    return {"total": len(cat), "bairros": {b: sum(c["bairro"] == b for c in cat) for b in bairros},
            "construidos_remotion": len(BUILT), "construidos_pce": len(BUILT_PCE)}
