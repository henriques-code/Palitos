// GERADO por gen/gerar_cenarios.py — não editar à mão. Rascunhos por aprovar ("OK cenário <nome>").
export const SPECS = [
 {
  "id": "praca_central",
  "name": "Stickville Square",
  "district": "Centro",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#CDEBE3",
  "wall2": "#5FBFA8",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#FF5BA8",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "STICKVILLE SQUARE",
  "egg": "FOUNDER'S MATCHSTICK STATUE",
  "owner": "todos",
  "name_pt": "Praça de Stickville",
  "back": [
   "clock",
   "window",
   "poster"
  ],
  "side": [
   "clock",
   "window",
   "poster"
  ],
  "far": "city",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "fountain",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "tree",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "lamp",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "bubbles",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «STICKVILLE SQUARE», câmara municipal, relógio da torre",
   "L2 laterais: prédios a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, fountain, tree, lamp",
   "L6 primeiro plano (parallax): lamp + bush",
   "L7 atmosfera: bubbles, leaves"
  ],
  "ambient": [
   "água da fonte",
   "pombos a voar",
   "nuvens",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "camara_municipal",
  "name": "City Hall",
  "district": "Centro",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#FFD1C9",
  "wall2": "#EE7A68",
  "floorA": "#C9C3B2",
  "floorB": "#B8B2A0",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "CITY HALL",
  "egg": "GIANT STAMP",
  "owner": "grandpa",
  "name_pt": "Câmara Municipal (gabinete do presidente)",
  "back": [
   "banner",
   "window",
   "poster"
  ],
  "side": [
   "banner",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "desk",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "crates",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "lamp",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "fan",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «CITY HALL», bandeiras, retrato do presidente",
   "L2 paredes laterais: banner, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: desk, crates, table, sofa",
   "L6 primeiro plano (parallax): lamp + plant",
   "L7 atmosfera: fan, dust"
  ],
  "ambient": [
   "ventoinha do teto",
   "papéis a voar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "correios",
  "name": "Post Office",
  "district": "Centro",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#B8D9A0",
  "floorB": "#9CC785",
  "floor": "tiles",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "POST OFFICE",
  "egg": "PARCEL THAT NEVER ARRIVES",
  "owner": "grandpa",
  "name_pt": "Correios",
  "back": [
   "locker",
   "window",
   "poster"
  ],
  "side": [
   "locker",
   "board",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "counter",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "locker",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "crates",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «POST OFFICE», cacifos numerados",
   "L2 paredes laterais: locker, board, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: counter, locker, table, desk",
   "L6 primeiro plano (parallax): crates + plant",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "senha a mudar",
   "tapete rolante",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "banco",
  "name": "Stickville Bank",
  "district": "Centro",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#F3E3C3",
  "wall2": "#C9A06A",
  "floorA": "#9C6E45",
  "floorB": "#8A5E39",
  "floor": "tiles",
  "accent": "#4FA3D9",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "STICKVILLE BANK",
  "egg": "ATM THAT EATS CARDS",
  "owner": "lexi",
  "name_pt": "Banco de Stickville",
  "back": [
   "clock",
   "window",
   "poster"
  ],
  "side": [
   "clock",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "crates",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "flicker",
   "fan",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «STICKVILLE BANK», cofre redondo, relógio",
   "L2 paredes laterais: clock, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: crates, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: flicker, fan, dust"
  ],
  "ambient": [
   "luz fria a piscar",
   "câmaras de segurança a rodar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "esquadra",
  "name": "Police Station",
  "district": "Centro",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#E8FFC7",
  "wall2": "#B3E05B",
  "floorA": "#E9E4D3",
  "floorB": "#D5CEB8",
  "floor": "tiles",
  "accent": "#B3261E",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "POLICE STATION",
  "egg": "WALL OF FRIEND PHOTOS",
  "owner": "stickbot",
  "name_pt": "Esquadra da Polícia",
  "back": [
   "board",
   "window",
   "poster"
  ],
  "side": [
   "board",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "desk",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "board",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "machine",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «POLICE STATION», quadro de suspeitos com fio vermelho",
   "L2 paredes laterais: board, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: desk, board, table, sofa",
   "L6 primeiro plano (parallax): machine + plant",
   "L7 atmosfera: flicker, dust"
  ],
  "ambient": [
   "luz fluorescente a falhar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "tribunal",
  "name": "Courthouse",
  "district": "Centro",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#FFD1C9",
  "wall2": "#EE7A68",
  "floorA": "#C9C3B2",
  "floorB": "#B8B2A0",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "COURTHOUSE",
  "egg": "GOLDEN GAVEL",
  "owner": "grandpa",
  "name_pt": "Tribunal",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "stool",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «COURTHOUSE», brasão, cadeira do juiz",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, stool, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "pó no raio de luz",
   "martelo a bater",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "museu",
  "name": "Stickville Museum",
  "district": "Centro",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#CFEFFF",
  "wall2": "#7FC4E8",
  "floorA": "#EDE6D6",
  "floorB": "#C9C3B2",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "STICKVILLE MUSEUM",
  "egg": "PAINTING WITH A MOUSTACHE",
  "owner": "olive",
  "name_pt": "Museu de Stickville",
  "back": [
   "board",
   "trophy",
   "window"
  ],
  "side": [
   "board",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "board",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "trophy",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "statue",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "rgb",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «STICKVILLE MUSEUM», esqueleto de dinossauro palito",
   "L2 paredes laterais: board, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: board, trophy, statue, table",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: rgb, dust"
  ],
  "ambient": [
   "alarme laser",
   "holofotes",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "biblioteca_arquivo",
  "name": "Secret Archive",
  "district": "Centro",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#E6E0D0",
  "floorB": "#D2CBB8",
  "floor": "tiles",
  "accent": "#FF8A3D",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "SECRET ARCHIVE",
  "egg": "THE FORBIDDEN BOOK",
  "owner": "stickbot",
  "name_pt": "Arquivo secreto da biblioteca",
  "back": [
   "shelf",
   "window",
   "poster"
  ],
  "side": [
   "shelf",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "shelf",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.1
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «SECRET ARCHIVE», estantes até ao infinito",
   "L2 paredes laterais: shelf, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: shelf, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "pó denso",
   "lanterna a varrer",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "estatua_fundador",
  "name": "Founder Monument",
  "district": "Centro",
  "light": "LIGHT_SUNSET",
  "exterior": true,
  "night": false,
  "wall": "#FFF3C4",
  "wall2": "#E8C34A",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#E2402F",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "FOUNDER MONUMENT",
  "egg": "STATUE CHANGES POSE EVERY EPISODE",
  "owner": "matchy",
  "name_pt": "Monumento do Fundador",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "city",
  "mid": [
   {
    "k": "statue",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "tree",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "bench",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "fountain",
    "x": 960,
    "z": -380,
    "s": 1.1
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «FOUNDER MONUMENT», estátua gigante de um fósforo",
   "L2 laterais: prédios a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: statue, tree, bench, fountain",
   "L6 primeiro plano (parallax): plant + bush",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "pássaros",
   "folhas a cair",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "sala_aula",
  "name": "Classroom",
  "district": "Escola",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#D5E3FF",
  "wall2": "#6C94E8",
  "floorA": "#E6E0D0",
  "floorB": "#D2CBB8",
  "floor": "tiles",
  "accent": "#FF8A3D",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "CLASSROOM",
  "egg": "MAP: STICKVILLE IN RED",
  "owner": "olive",
  "name_pt": "Sala de aula",
  "back": [
   "board",
   "window",
   "poster"
  ],
  "side": [
   "board",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "desk",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "board",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "fan",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «CLASSROOM», quadro, mapa-mundo",
   "L2 paredes laterais: board, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: desk, board, table, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: fan, dust"
  ],
  "ambient": [
   "giz no ar",
   "ventoinha",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "cantina",
  "name": "Cafeteria",
  "district": "Escola",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFE0C2",
  "wall2": "#F59A52",
  "floorA": "#D9B48A",
  "floorB": "#C99F72",
  "floor": "tiles",
  "accent": "#3B6BD9",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "CAFETERIA",
  "egg": "MYSTERY GREEN PUDDING",
  "owner": "gus",
  "name_pt": "Cantina",
  "back": [
   "board",
   "window",
   "poster"
  ],
  "side": [
   "board",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "board",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "stove",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «CAFETERIA», menu do dia, janela da cozinha",
   "L2 paredes laterais: board, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: board, stove, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: steam, dust"
  ],
  "ambient": [
   "vapor dos tachos",
   "pudim a tremer",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "corredor_cacifos",
  "name": "Locker Hall",
  "district": "Escola",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFE0C2",
  "wall2": "#F59A52",
  "floorA": "#D9B48A",
  "floorB": "#C99F72",
  "floor": "tiles",
  "accent": "#3B6BD9",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "LOCKER HALL",
  "egg": "LOCKER 404 (NEVER OPENS)",
  "owner": "lagzilla",
  "name_pt": "Corredor dos cacifos",
  "back": [
   "locker",
   "board",
   "trophy"
  ],
  "side": [
   "locker",
   "board",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "locker",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "board",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "trophy",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "locker",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «LOCKER HALL», cacifos em fuga, troféus",
   "L2 paredes laterais: locker, board, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: locker, board, trophy, table",
   "L6 primeiro plano (parallax): locker + plant",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "papéis a voar",
   "porta a bater",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "ginasio",
  "name": "School Gym",
  "district": "Escola",
  "light": "LIGHT_SPOTLIGHT",
  "exterior": false,
  "night": false,
  "wall": "#CFEFFF",
  "wall2": "#7FC4E8",
  "floorA": "#EDE6D6",
  "floorB": "#C9C3B2",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "SCHOOL GYM",
  "egg": "ROPE NOBODY CLIMBS",
  "owner": "matchy",
  "name_pt": "Ginásio",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "ball",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "rgb",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «SCHOOL GYM», bancadas, cesto de basquete",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, table, desk, sofa",
   "L6 primeiro plano (parallax): ball + plant",
   "L7 atmosfera: rgb, dust"
  ],
  "ambient": [
   "bola a saltar",
   "luz de holofote",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "laboratorio",
  "name": "Science Lab",
  "district": "Escola",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#FFF3C4",
  "wall2": "#E8C34A",
  "floorA": "#8FB6C9",
  "floorB": "#7AA3B8",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "SCIENCE LAB",
  "egg": "FLASK THAT ALWAYS EXPLODES",
  "owner": "stickbot",
  "name_pt": "Laboratório de ciências",
  "back": [
   "board",
   "window",
   "poster"
  ],
  "side": [
   "board",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "board",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "tank",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "bubbles",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «SCIENCE LAB», tabela periódica, quadro",
   "L2 paredes laterais: board, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, board, tank, table",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: steam, bubbles, dust"
  ],
  "ambient": [
   "bolhas",
   "fumo colorido",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "sala_professores",
  "name": "Staff Room",
  "district": "Escola",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#CDEBE3",
  "wall2": "#5FBFA8",
  "floorA": "#E8E2D4",
  "floorB": "#D6CFBC",
  "floor": "tiles",
  "accent": "#FF5BA8",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "STAFF ROOM",
  "egg": "MUG: BEST TEACHER",
  "owner": "grandpa",
  "name_pt": "Sala dos professores",
  "back": [
   "poster",
   "window",
   "clock"
  ],
  "side": [
   "poster",
   "window",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "sofa",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "machine",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «STAFF ROOM», máquina de café, cartaz SILENCE",
   "L2 paredes laterais: poster, window, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: sofa, machine, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: steam, dust"
  ],
  "ambient": [
   "vapor do café",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "recreio",
  "name": "Playground",
  "district": "Escola",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#CFEFFF",
  "wall2": "#7FC4E8",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "PLAYGROUND",
  "egg": "TREE WITH CARVED NAMES",
  "owner": "todos",
  "name_pt": "Recreio",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «PLAYGROUND», muro com graffiti, árvore",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "folhas",
   "baloiço a mexer",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "autocarro_escolar",
  "name": "School Bus",
  "district": "Escola",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#D5E3FF",
  "wall2": "#6C94E8",
  "floorA": "#E6E0D0",
  "floorB": "#D2CBB8",
  "floor": "tiles",
  "accent": "#FF8A3D",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "SCHOOL BUS",
  "egg": "BACK SEAT: GUS'S SPOT",
  "owner": "gus, lagzilla",
  "name_pt": "Autocarro escolar",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «SCHOOL BUS», janelas com paisagem a passar",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "paisagem a deslizar",
   "solavancos",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "gabinete_diretor",
  "name": "Principal's Office",
  "district": "Escola",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#B8D9A0",
  "floorB": "#9CC785",
  "floor": "tiles",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "PRINCIPAL'S OFFICE",
  "egg": "THE PUNISHMENT CHAIR",
  "owner": "grandpa",
  "name_pt": "Gabinete do diretor",
  "back": [
   "clock",
   "window",
   "poster"
  ],
  "side": [
   "clock",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "desk",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "stool",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "stool",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "fan",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «PRINCIPAL'S OFFICE», diplomas, relógio",
   "L2 paredes laterais: clock, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: desk, stool, table, sofa",
   "L6 primeiro plano (parallax): stool + plant",
   "L7 atmosfera: fan, dust"
  ],
  "ambient": [
   "ventoinha",
   "relógio",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "casa_matchy_cozinha",
  "name": "Matchy's Kitchen",
  "district": "Bairro",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#D5E3FF",
  "wall2": "#6C94E8",
  "floorA": "#E6E0D0",
  "floorB": "#D2CBB8",
  "floor": "parquet",
  "accent": "#FF8A3D",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "MATCHY'S KITCHEN",
  "egg": "SMOKE ALARM THAT NEVER STOPS",
  "owner": "matchy",
  "name_pt": "Casa do Matchy — cozinha",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "stove",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "stove",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «MATCHY'S KITCHEN», detetor de fumo, azulejos",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (parquet) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: stove, table, desk, sofa",
   "L6 primeiro plano (parallax): stove + plant",
   "L7 atmosfera: steam, flicker, dust"
  ],
  "ambient": [
   "fumo",
   "detetor a piscar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "casa_olive",
  "name": "Olive's Living Room",
  "district": "Bairro",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#D5E3FF",
  "wall2": "#6C94E8",
  "floorA": "#E6E0D0",
  "floorB": "#D2CBB8",
  "floor": "parquet",
  "accent": "#FF8A3D",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "OLIVE'S LIVING ROOM",
  "egg": "PLANT NAMED CARLOS",
  "owner": "olive",
  "name_pt": "Casa da Olive — sala",
  "back": [
   "board",
   "shelf",
   "window"
  ],
  "side": [
   "board",
   "shelf",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "sofa",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "board",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "plant",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "shelf",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «OLIVE'S LIVING ROOM», estante organizada, quadro minimalista",
   "L2 paredes laterais: board, shelf, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (parquet) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: sofa, board, plant, shelf",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: steam, dust"
  ],
  "ambient": [
   "vapor do chá",
   "gato a passar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "casa_gus_wc",
  "name": "Gus's Bathroom",
  "district": "Bairro",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFE9A8",
  "wall2": "#F2B84B",
  "floorA": "#C48B52",
  "floorB": "#B67D46",
  "floor": "parquet",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "GUS'S BATHROOM",
  "egg": "USED-UP AIR FRESHENER",
  "owner": "gus",
  "name_pt": "Casa do Gus — casa de banho",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tank",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «GUS'S BATHROOM», azulejos, ambientador",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (parquet) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tank, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "nuvem verde",
   "ambientador a disparar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "casa_gus_quarto",
  "name": "Gus's Bedroom",
  "district": "Bairro",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#C48B52",
  "floorB": "#B67D46",
  "floor": "parquet",
  "accent": "#E2402F",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "GUS'S BEDROOM",
  "egg": "WHOOPEE CUSHION",
  "owner": "gus",
  "name_pt": "Casa do Gus — quarto",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bed",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "lamp",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «GUS'S BEDROOM», janela com lua, posters",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (parquet) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bed, lamp, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "lua",
   "cortinado a mexer",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "quarto_lagzilla",
  "name": "Lagzilla's Gaming Room",
  "district": "Bairro",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#B8D9A0",
  "floorB": "#9CC785",
  "floor": "parquet",
  "accent": "#E2882F",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "LAGZILLA'S GAMING ROOM",
  "egg": "LAG 999 ms",
  "owner": "lagzilla",
  "name_pt": "Quarto gamer do Lagzilla",
  "back": [
   "screen",
   "poster",
   "window"
  ],
  "side": [
   "screen",
   "poster",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "desk",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "screen",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "stool",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "barrel",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "rgb",
   "fan",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «LAGZILLA'S GAMING ROOM», 3 monitores RGB, posters de jogos",
   "L2 paredes laterais: screen, poster, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (parquet) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: desk, screen, stool, lamp",
   "L6 primeiro plano (parallax): barrel + plant",
   "L7 atmosfera: rgb, fan, dust"
  ],
  "ambient": [
   "luzes RGB a ciclar",
   "ventoinhas",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "lab_stickbot",
  "name": "Stickbot's Garage Lab",
  "district": "Bairro",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#FFD6E8",
  "wall2": "#F58FB8",
  "floorA": "#F4EFE0",
  "floorB": "#E2D9C4",
  "floor": "parquet",
  "accent": "#B388FF",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "STICKBOT'S GARAGE LAB",
  "egg": "STICKBOT'S CHARGER",
  "owner": "stickbot",
  "name_pt": "Laboratório do StickBot (garagem)",
  "back": [
   "screen",
   "board",
   "window"
  ],
  "side": [
   "screen",
   "board",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "screen",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "board",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "sparks",
   "rgb",
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «STICKBOT'S GARAGE LAB», quadro com equações, ecrãs",
   "L2 paredes laterais: screen, board, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (parquet) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, screen, board, table",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: sparks, rgb, flicker, dust"
  ],
  "ambient": [
   "faíscas",
   "LEDs a piscar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "jardim_vizinhos",
  "name": "Neighbours' Gardens",
  "district": "Bairro",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#CFEFFF",
  "wall2": "#7FC4E8",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "NEIGHBOURS' GARDENS",
  "egg": "GNOME THAT KEEPS MOVING",
  "owner": "todos",
  "name_pt": "Jardins dos vizinhos",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "building",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "tree",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "bench",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "fountain",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «NEIGHBOURS' GARDENS», casas, sebe",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: building, tree, bench, fountain",
   "L6 primeiro plano (parallax): plant + bush",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "aspersor",
   "borboletas",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "rua_bairro",
  "name": "Neighbourhood Street",
  "district": "Bairro",
  "light": "LIGHT_SUNSET",
  "exterior": true,
  "night": false,
  "wall": "#FFD1C9",
  "wall2": "#EE7A68",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#2E7D4F",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "NEIGHBOURHOOD STREET",
  "egg": "ORANGE CAT WATCHING EVERYTHING",
  "owner": "todos",
  "name_pt": "Rua do bairro",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "building",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "car",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "lamp",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "tree",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «NEIGHBOURHOOD STREET», casas coloridas, postes",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: building, car, lamp, tree",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "folhas",
   "gato",
   "candeeiros a acender",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "garagem_avo",
  "name": "Grandpa's Garage",
  "district": "Bairro",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#E5DCFF",
  "wall2": "#A890F0",
  "floorA": "#D8D2EA",
  "floorB": "#C2BBDD",
  "floor": "parquet",
  "accent": "#FFD23F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "GRANDPA'S GARAGE",
  "egg": "OLD CAR THAT WON'T START",
  "owner": "grandpa",
  "name_pt": "Garagem do Avô",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "car",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.1
   }
  ],
  "fg": [
   {
    "k": "car",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «GRANDPA'S GARAGE», ferramentas na parede",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (parquet) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: car, table, desk, sofa",
   "L6 primeiro plano (parallax): car + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "pó",
   "lâmpada a balançar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "supermercado",
  "name": "Supermarket",
  "district": "Avenida",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#CFEFFF",
  "wall2": "#7FC4E8",
  "floorA": "#EDE6D6",
  "floorB": "#C9C3B2",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "SUPERMARKET",
  "egg": "REBEL SELF-CHECKOUT",
  "owner": "matchy",
  "name_pt": "Supermercado",
  "back": [
   "shelf",
   "window",
   "poster"
  ],
  "side": [
   "shelf",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "cart",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "shelf",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "barrel",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «SUPERMARKET», prateleiras em fuga, placas de corredor",
   "L2 paredes laterais: shelf, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: cart, shelf, table, desk",
   "L6 primeiro plano (parallax): barrel + plant",
   "L7 atmosfera: flicker, dust"
  ],
  "ambient": [
   "luz fluorescente",
   "carrinho a rolar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "cafe",
  "name": "Corner Cafe",
  "district": "Avenida",
  "light": "LIGHT_SUNSET",
  "exterior": false,
  "night": false,
  "wall": "#FFD1C9",
  "wall2": "#EE7A68",
  "floorA": "#C9C3B2",
  "floorB": "#B8B2A0",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "CORNER CAFE",
  "egg": "BARISTA MISSPELLS NAMES",
  "owner": "olive",
  "name_pt": "Café da esquina",
  "back": [
   "board",
   "window",
   "poster"
  ],
  "side": [
   "board",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "counter",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "machine",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "board",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "fan",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «CORNER CAFE», menu de giz, máquina de café",
   "L2 paredes laterais: board, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: counter, machine, board, table",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: steam, fan, dust"
  ],
  "ambient": [
   "vapor",
   "ventoinha",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "restaurante_chique",
  "name": "Fancy Restaurant",
  "district": "Avenida",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#F4EFE0",
  "floorB": "#E2D9C4",
  "floor": "tiles",
  "accent": "#B388FF",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "FANCY RESTAURANT",
  "egg": "SNOBBY WAITER",
  "owner": "lexi",
  "name_pt": "Restaurante chique",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "table",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "desk",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "sofa",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "plant",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «FANCY RESTAURANT», candelabro, janelas altas",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: table, desk, sofa, plant",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "velas a tremeluzir",
   "piano",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "pizzaria",
  "name": "Pizza Place",
  "district": "Avenida",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFE9A8",
  "wall2": "#F2B84B",
  "floorA": "#C48B52",
  "floorB": "#B67D46",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "PIZZA PLACE",
  "egg": "FORBIDDEN PINEAPPLE",
  "owner": "lagzilla",
  "name_pt": "Pizzaria",
  "back": [
   "board",
   "window",
   "poster"
  ],
  "side": [
   "board",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "counter",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "board",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «PIZZA PLACE», forno a lenha, menu",
   "L2 paredes laterais: board, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: counter, board, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "chamas do forno",
   "queijo a esticar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "loja_telemoveis",
  "name": "Phone Shop",
  "district": "Avenida",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFF3C4",
  "wall2": "#E8C34A",
  "floorA": "#8FB6C9",
  "floorB": "#7AA3B8",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "PHONE SHOP",
  "egg": "SAME 'NEW' MODEL EVERY YEAR",
  "owner": "lexi",
  "name_pt": "Loja de telemóveis",
  "back": [
   "screen",
   "window",
   "poster"
  ],
  "side": [
   "screen",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "counter",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "screen",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "rgb",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «PHONE SHOP», parede de ecrãs",
   "L2 paredes laterais: screen, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: counter, screen, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: rgb, dust"
  ],
  "ambient": [
   "ecrãs a ciclar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "ginasio_fitness",
  "name": "Fitness Gym",
  "district": "Avenida",
  "light": "LIGHT_SPOTLIGHT",
  "exterior": false,
  "night": false,
  "wall": "#FFD1C9",
  "wall2": "#EE7A68",
  "floorA": "#C9C3B2",
  "floorB": "#B8B2A0",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "FITNESS GYM",
  "egg": "BROKEN MACHINE",
  "owner": "matchy",
  "name_pt": "Ginásio fitness",
  "back": [
   "mirror",
   "window",
   "poster"
  ],
  "side": [
   "mirror",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "mirror",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «FITNESS GYM», espelhos, logo",
   "L2 paredes laterais: mirror, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: mirror, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "passadeira a correr",
   "suor",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "barbearia",
  "name": "Barber Shop",
  "district": "Avenida",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFD6E8",
  "wall2": "#F58FB8",
  "floorA": "#F4EFE0",
  "floorB": "#E2D9C4",
  "floor": "tiles",
  "accent": "#B388FF",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "BARBER SHOP",
  "egg": "CHAIR THAT RISES BY ITSELF",
  "owner": "grandpa",
  "name_pt": "Barbearia",
  "back": [
   "mirror",
   "window",
   "poster"
  ],
  "side": [
   "mirror",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "mirror",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "stool",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "lamp",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "fan",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «BARBER SHOP», espelhos, poste listrado",
   "L2 paredes laterais: mirror, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: mirror, stool, lamp, table",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: fan, dust"
  ],
  "ambient": [
   "poste a rodar",
   "cabelo a cair",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "centro_comercial",
  "name": "Stickville Mall",
  "district": "Avenida",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFD6E8",
  "wall2": "#F58FB8",
  "floorA": "#F4EFE0",
  "floorB": "#E2D9C4",
  "floor": "tiles",
  "accent": "#B388FF",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "STICKVILLE MALL",
  "egg": "STICK STATUE TAKING A SELFIE",
  "owner": "lexi",
  "name_pt": "Centro comercial",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "fountain",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «STICKVILLE MALL», escadas rolantes, montras",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, fountain, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "escadas rolantes",
   "fonte",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "loja_jogos",
  "name": "Game Shop",
  "district": "Avenida",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#9C6E45",
  "floorB": "#8A5E39",
  "floor": "tiles",
  "accent": "#4FA3D9",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "GAME SHOP",
  "egg": "SOLD-OUT COLLECTOR'S EDITION",
  "owner": "lagzilla",
  "name_pt": "Loja de jogos",
  "back": [
   "neon",
   "shelf",
   "window"
  ],
  "side": [
   "screen",
   "shelf",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "shelf",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.1
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "rgb",
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «GAME SHOP», prateleiras de jogos, néon",
   "L2 paredes laterais: screen, shelf, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: shelf, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: rgb, flicker, dust"
  ],
  "ambient": [
   "néon a piscar",
   "ecrãs",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "lavandaria",
  "name": "Laundromat",
  "district": "Avenida",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#B8D9A0",
  "floorB": "#9CC785",
  "floor": "tiles",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "LAUNDROMAT",
  "egg": "THE LONELY SOCK",
  "owner": "olive",
  "name_pt": "Lavandaria",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "machine",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "stool",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "bubbles",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «LAUNDROMAT», máquinas em fila",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: machine, stool, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: bubbles, dust"
  ],
  "ambient": [
   "tambores a girar",
   "espuma",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "farmacia",
  "name": "Pharmacy",
  "district": "Avenida",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#B8D9A0",
  "floorB": "#9CC785",
  "floor": "tiles",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "PHARMACY",
  "egg": "ANTI-GAS POSTER (ALWAYS GUS)",
  "owner": "gus",
  "name_pt": "Farmácia",
  "back": [
   "board",
   "shelf",
   "window"
  ],
  "side": [
   "board",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "counter",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "board",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "shelf",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «PHARMACY», cruz verde, prateleiras",
   "L2 paredes laterais: board, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: counter, board, shelf, table",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: flicker, dust"
  ],
  "ambient": [
   "cruz a piscar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "estadio",
  "name": "Stickville Stadium",
  "district": "Arena",
  "light": "LIGHT_SPOTLIGHT",
  "exterior": true,
  "night": false,
  "wall": "#D5E3FF",
  "wall2": "#6C94E8",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#FF8A3D",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "STICKVILLE STADIUM",
  "egg": "STADIUM MASCOT",
  "owner": "matchy",
  "name_pt": "Estádio de Stickville",
  "back": [
   "screen",
   "window",
   "poster"
  ],
  "side": [
   "screen",
   "banner",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "screen",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "ball",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "ball",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «STICKVILLE STADIUM», bancadas cheias, ecrã gigante",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, screen, ball, table",
   "L6 primeiro plano (parallax): ball + bush",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "bandeiras",
   "ola do público",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "bowling",
  "name": "Bowling Alley",
  "district": "Arena",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#D9B48A",
  "floorB": "#C99F72",
  "floor": "tiles",
  "accent": "#3B6BD9",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "BOWLING ALLEY",
  "egg": "THE PIN THAT NEVER FALLS",
  "owner": "lagzilla",
  "name_pt": "Bowling",
  "back": [
   "neon",
   "window",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "stage",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "ball",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «BOWLING ALLEY», pistas em fuga, néon",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, stage, table, desk",
   "L6 primeiro plano (parallax): ball + plant",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "bola a rolar",
   "pinos a cair",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "karaoke",
  "name": "Karaoke Bar",
  "district": "Arena",
  "light": "LIGHT_SPOTLIGHT",
  "exterior": false,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#B8D9A0",
  "floorB": "#9CC785",
  "floor": "tiles",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "KARAOKE BAR",
  "egg": "MIC WITH FEEDBACK",
  "owner": "lexi",
  "name_pt": "Bar de karaoke",
  "back": [
   "screen",
   "window",
   "poster"
  ],
  "side": [
   "screen",
   "mirror",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "screen",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "stage",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «KARAOKE BAR», ecrã de letras, palco pequeno",
   "L2 paredes laterais: screen, mirror, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: screen, stage, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "bola de espelhos",
   "letras a passar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "parque_diversoes",
  "name": "Funfair",
  "district": "Arena",
  "light": "LIGHT_SUNSET",
  "exterior": true,
  "night": false,
  "wall": "#CFEFFF",
  "wall2": "#7FC4E8",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#2E7D4F",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "FUNFAIR",
  "egg": "IMPOSSIBLE PLUSH TOY",
  "owner": "todos",
  "name_pt": "Parque de diversões",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «FUNFAIR», roda gigante, montanha-russa",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "roda a girar",
   "luzes",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "casa_assombrada",
  "name": "Haunted House",
  "district": "Arena",
  "light": "LIGHT_HORROR",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#E8E2D4",
  "floorB": "#D6CFBC",
  "floor": "parquet",
  "accent": "#FF5BA8",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "HAUNTED HOUSE",
  "egg": "CARDBOARD GHOST",
  "owner": "gus",
  "name_pt": "Casa assombrada do parque",
  "back": [
   "mirror",
   "window",
   "poster"
  ],
  "side": [
   "mirror",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "mirror",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "statue",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «HAUNTED HOUSE», corredor de espelhos",
   "L2 paredes laterais: mirror, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (parquet) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: mirror, statue, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: steam, flicker, dust"
  ],
  "ambient": [
   "névoa",
   "morcegos",
   "luz a falhar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "piscina",
  "name": "City Pool",
  "district": "Arena",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#E8FFC7",
  "wall2": "#B3E05B",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#B3261E",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "CITY POOL",
  "egg": "MATCHY CAN'T GET WET",
  "owner": "matchy",
  "name_pt": "Piscina municipal",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "tank",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "tree",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "bubbles",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «CITY POOL», prancha, bancadas",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, tank, table, tree",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: bubbles, leaves"
  ],
  "ambient": [
   "reflexos da água",
   "ondas",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "cinema_drive_in",
  "name": "Drive-In Cinema",
  "district": "Arena",
  "light": "LIGHT_NIGHT",
  "exterior": true,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#E2402F",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "DRIVE-IN CINEMA",
  "egg": "GRANDPA'S CAR",
  "owner": "lexi",
  "name_pt": "Cinema drive-in",
  "back": [
   "screen",
   "window",
   "poster"
  ],
  "side": [
   "screen",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "screen",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "car",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "tree",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "bench",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «DRIVE-IN CINEMA», ecrã gigante, estrelas",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: screen, car, tree, bench",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "feixe",
   "estrelas",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "salao_jogos",
  "name": "Arcade",
  "district": "Arena",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#EDE6D6",
  "floorB": "#C9C3B2",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "ARCADE",
  "egg": "ADDICTIVE CLAW MACHINE",
  "owner": "lagzilla",
  "name_pt": "Salão de jogos arcade",
  "back": [
   "neon",
   "window",
   "poster"
  ],
  "side": [
   "screen",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "machine",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "machine",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «ARCADE», máquinas arcade em fila, néon",
   "L2 paredes laterais: screen, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: machine, table, desk, sofa",
   "L6 primeiro plano (parallax): machine + plant",
   "L7 atmosfera: flicker, dust"
  ],
  "ambient": [
   "ecrãs a piscar",
   "garra",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "mini_golfe",
  "name": "Mini Golf",
  "district": "Arena",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "MINI GOLF",
  "egg": "IMPOSSIBLE HOLE 18",
  "owner": "grandpa",
  "name_pt": "Mini-golfe",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "building",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "tree",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "bench",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "fountain",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "ball",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "fan",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «MINI GOLF», moinho, castelo",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: building, tree, bench, fountain",
   "L6 primeiro plano (parallax): ball + bush",
   "L7 atmosfera: fan, leaves"
  ],
  "ambient": [
   "moinho a rodar",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "escritorio_startup",
  "name": "Startup Office",
  "district": "Tech Park",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFD1C9",
  "wall2": "#EE7A68",
  "floorA": "#C9C3B2",
  "floorB": "#B8B2A0",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "STARTUP OFFICE",
  "egg": "POST-IT: DISRUPT",
  "owner": "lexi",
  "name_pt": "Escritório da startup",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "screen",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "desk",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "sofa",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "plant",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "fan",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «STARTUP OFFICE», janelas de vidro, logo",
   "L2 paredes laterais: screen, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: desk, table, sofa, plant",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: fan, dust"
  ],
  "ambient": [
   "ecrãs",
   "cadeira a rodar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "data_center",
  "name": "Data Center",
  "district": "Tech Park",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#F4EFE0",
  "floorB": "#E2D9C4",
  "floor": "tiles",
  "accent": "#B388FF",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "DATA CENTER",
  "egg": "SERVER: DO NOT TURN OFF",
  "owner": "stickbot",
  "name_pt": "Centro de dados",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "table",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "desk",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "sofa",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "rgb",
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «DATA CENTER», corredores de servidores",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: table, desk, sofa, plant",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: rgb, flicker, dust"
  ],
  "ambient": [
   "LEDs a piscar",
   "ar frio",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "sala_reunioes",
  "name": "Meeting Room",
  "district": "Tech Park",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#E5DCFF",
  "wall2": "#A890F0",
  "floorA": "#D8D2EA",
  "floorB": "#C2BBDD",
  "floor": "tiles",
  "accent": "#FFD23F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "MEETING ROOM",
  "egg": "CHART ALWAYS GOING UP",
  "owner": "lexi",
  "name_pt": "Sala de reuniões",
  "back": [
   "screen",
   "window",
   "poster"
  ],
  "side": [
   "screen",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "screen",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "stool",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 1.1
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «MEETING ROOM», ecrã de apresentação",
   "L2 paredes laterais: screen, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: screen, stool, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "slides a passar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "estudio_podcast",
  "name": "Podcast Studio",
  "district": "Tech Park",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#F4EFE0",
  "floorB": "#E2D9C4",
  "floor": "tiles",
  "accent": "#B388FF",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "PODCAST STUDIO",
  "egg": "PODCAST WITH 3 LISTENERS",
  "owner": "lexi, lagzilla",
  "name_pt": "Estúdio de podcast",
  "back": [
   "neon",
   "window",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "table",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "desk",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "sofa",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "plant",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "bubbles",
   "rgb",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «PODCAST STUDIO», espuma acústica, néon ON AIR",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: table, desk, sofa, plant",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: bubbles, rgb, dust"
  ],
  "ambient": [
   "néon",
   "ondas sonoras",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "loja_robotica",
  "name": "Robot Shop",
  "district": "Tech Park",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#FFE9A8",
  "wall2": "#F2B84B",
  "floorA": "#C48B52",
  "floorB": "#B67D46",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "ROBOT SHOP",
  "egg": "STICKBOT'S 'COUSIN'",
  "owner": "stickbot",
  "name_pt": "Loja de robótica",
  "back": [
   "trophy",
   "window",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "counter",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "trophy",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "rgb",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «ROBOT SHOP», robôs em vitrines",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: counter, trophy, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: rgb, dust"
  ],
  "ambient": [
   "LEDs",
   "robôs a acenar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "centro_esports",
  "name": "Esports Arena",
  "district": "Tech Park",
  "light": "LIGHT_SPOTLIGHT",
  "exterior": false,
  "night": false,
  "wall": "#FFE9A8",
  "wall2": "#F2B84B",
  "floorA": "#C48B52",
  "floorB": "#B67D46",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "ESPORTS ARENA",
  "egg": "LAGZILLA'S 2ND-PLACE TROPHY",
  "owner": "lagzilla",
  "name_pt": "Arena de eSports",
  "back": [
   "screen",
   "board",
   "window"
  ],
  "side": [
   "screen",
   "board",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "screen",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "board",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "stage",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "trophy",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "confetti",
   "rgb",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «ESPORTS ARENA», ecrã gigante, placard",
   "L2 paredes laterais: screen, board, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: screen, board, stage, table",
   "L6 primeiro plano (parallax): trophy + plant",
   "L7 atmosfera: confetti, rgb, dust"
  ],
  "ambient": [
   "luzes RGB",
   "confettis",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "fabrica_robos",
  "name": "Robot Factory",
  "district": "Tech Park",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#FFE9A8",
  "wall2": "#F2B84B",
  "floorA": "#C48B52",
  "floorB": "#B67D46",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "ROBOT FACTORY",
  "egg": "DEFECTIVE STICKBOT #2",
  "owner": "stickbot",
  "name_pt": "Fábrica de robôs",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "table",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "sofa",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "plant",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "crates",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "sparks",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «ROBOT FACTORY», linha de montagem em fuga",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: table, desk, sofa, plant",
   "L6 primeiro plano (parallax): crates + plant",
   "L7 atmosfera: sparks, dust"
  ],
  "ambient": [
   "tapete rolante",
   "faíscas",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "cowork",
  "name": "Coworking Space",
  "district": "Tech Park",
  "light": "LIGHT_SUNSET",
  "exterior": false,
  "night": false,
  "wall": "#E8FFC7",
  "wall2": "#B3E05B",
  "floorA": "#E9E4D3",
  "floorB": "#D5CEB8",
  "floor": "tiles",
  "accent": "#B3261E",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "COWORKING SPACE",
  "egg": "PLANT ALWAYS DYING",
  "owner": "olive",
  "name_pt": "Espaço cowork",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "plant",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «COWORKING SPACE», parede de tijolo, plantas",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: plant, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: steam, dust"
  ],
  "ambient": [
   "luz pela janela",
   "vapor",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "cabine_vr",
  "name": "Vr Booth",
  "district": "Tech Park",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#E8E2D4",
  "floorB": "#D6CFBC",
  "floor": "tiles",
  "accent": "#FF5BA8",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "VR BOOTH",
  "egg": "LAGZILLA WON'T LEAVE THE GAME",
  "owner": "lagzilla",
  "name_pt": "Cabine de realidade virtual",
  "back": [
   "neon",
   "window",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "barrel",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.1
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «VR BOOTH», grelha de néon",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: barrel, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "grelha a pulsar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "consultorio",
  "name": "Doctor's Office",
  "district": "Serviços",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#E5DCFF",
  "wall2": "#A890F0",
  "floorA": "#D8D2EA",
  "floorB": "#C2BBDD",
  "floor": "tiles",
  "accent": "#FFD23F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "DOCTOR'S OFFICE",
  "egg": "SKELETON CHANGES POSE",
  "owner": "gus",
  "name_pt": "Consultório médico",
  "back": [
   "board",
   "window",
   "poster"
  ],
  "side": [
   "board",
   "clock",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "desk",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "bed",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "board",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "statue",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «DOCTOR'S OFFICE», esqueleto, tabela de visão",
   "L2 paredes laterais: board, clock, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: desk, bed, board, statue",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "relógio",
   "papel da marquesa",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "sala_espera",
  "name": "Waiting Room",
  "district": "Serviços",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#CFEFFF",
  "wall2": "#7FC4E8",
  "floorA": "#EDE6D6",
  "floorB": "#C9C3B2",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "WAITING ROOM",
  "egg": "MAGAZINE FROM 1998",
  "owner": "grandpa",
  "name_pt": "Sala de espera",
  "back": [
   "screen",
   "board",
   "clock"
  ],
  "side": [
   "screen",
   "board",
   "clock"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "screen",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "board",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "stool",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «WAITING ROOM», ecrã de senhas, relógio",
   "L2 paredes laterais: screen, board, clock",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: screen, board, stool, table",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "senha a mudar",
   "relógio",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "dentista",
  "name": "Dentist",
  "district": "Serviços",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#FFE9A8",
  "wall2": "#F2B84B",
  "floorA": "#C48B52",
  "floorB": "#B67D46",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "DENTIST",
  "egg": "THE DRILL",
  "owner": "matchy",
  "name_pt": "Dentista",
  "back": [
   "board",
   "window",
   "poster"
  ],
  "side": [
   "board",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "board",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "stool",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «DENTIST», raio-X, quadro de dentes",
   "L2 paredes laterais: board, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: board, stool, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "candeeiro",
   "broca a zumbir",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "hospital_corredor",
  "name": "Hospital Hall",
  "district": "Serviços",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#FFF3C4",
  "wall2": "#E8C34A",
  "floorA": "#8FB6C9",
  "floorB": "#7AA3B8",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "HOSPITAL HALL",
  "egg": "GURNEY WITHOUT BRAKES",
  "owner": "todos",
  "name_pt": "Corredor do hospital",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "stool",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.1
   }
  ],
  "fg": [
   {
    "k": "machine",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «HOSPITAL HALL», corredor em fuga, sinais",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: stool, table, desk, sofa",
   "L6 primeiro plano (parallax): machine + plant",
   "L7 atmosfera: flicker, dust"
  ],
  "ambient": [
   "luz a falhar",
   "maca a passar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "veterinario",
  "name": "Vet Clinic",
  "district": "Serviços",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#B8D9A0",
  "floorB": "#9CC785",
  "floor": "tiles",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "VET CLINIC",
  "egg": "THE NEIGHBOURHOOD ORANGE CAT",
  "owner": "olive",
  "name_pt": "Veterinário",
  "back": [
   "poster",
   "window",
   "clock"
  ],
  "side": [
   "poster",
   "window",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bed",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «VET CLINIC», cartazes de animais",
   "L2 paredes laterais: poster, window, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bed, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "rabo a abanar",
   "gato a fugir",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "oficina",
  "name": "Car Garage",
  "district": "Serviços",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#E8FFC7",
  "wall2": "#B3E05B",
  "floorA": "#E9E4D3",
  "floorB": "#D5CEB8",
  "floor": "tiles",
  "accent": "#B3261E",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "CAR GARAGE",
  "egg": "GRANDPA'S CAR (AGAIN)",
  "owner": "grandpa",
  "name_pt": "Oficina de carros",
  "back": [
   "door",
   "window",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "car",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "door",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "barrel",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "sparks",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «CAR GARAGE», ferramentas, pneus",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: car, door, table, desk",
   "L6 primeiro plano (parallax): barrel + plant",
   "L7 atmosfera: sparks, dust"
  ],
  "ambient": [
   "faíscas",
   "elevador a subir",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "cabeleireiro",
  "name": "Beauty Salon",
  "district": "Serviços",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#E5DCFF",
  "wall2": "#A890F0",
  "floorA": "#D8D2EA",
  "floorB": "#C2BBDD",
  "floor": "tiles",
  "accent": "#FFD23F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "BEAUTY SALON",
  "egg": "IMPOSSIBLE HAIRDO",
  "owner": "lexi",
  "name_pt": "Salão de beleza",
  "back": [
   "mirror",
   "window",
   "poster"
  ],
  "side": [
   "mirror",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "mirror",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "stool",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "bubbles",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «BEAUTY SALON», espelhos com lâmpadas",
   "L2 paredes laterais: mirror, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: mirror, stool, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: bubbles, dust"
  ],
  "ambient": [
   "secador a soprar",
   "espuma",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "parque",
  "name": "City Park",
  "district": "Natureza",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#FFD1C9",
  "wall2": "#EE7A68",
  "floorA": "#7FBF5F",
  "floorB": "#6BAA4D",
  "floor": "grass",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "CITY PARK",
  "egg": "GRUMPY DUCK",
  "owner": "olive",
  "name_pt": "Parque da cidade",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bed",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "tree",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "fountain",
    "x": 960,
    "z": -380,
    "s": 1.1
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «CITY PARK», árvores em camadas, lago",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (grass) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bed, bench, tree, fountain",
   "L6 primeiro plano (parallax): plant + bush",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "folhas",
   "patos",
   "nuvens",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "praia",
  "name": "Stickville Beach",
  "district": "Natureza",
  "light": "LIGHT_SUNSET",
  "exterior": true,
  "night": false,
  "wall": "#E8FFC7",
  "wall2": "#B3E05B",
  "floorA": "#F0D9A0",
  "floorB": "#E3C887",
  "floor": "sand",
  "accent": "#B3261E",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "STICKVILLE BEACH",
  "egg": "SANDCASTLE THAT ALWAYS FALLS",
  "owner": "lexi",
  "name_pt": "Praia de Stickville",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "barrel",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "bubbles",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «STICKVILLE BEACH», mar, horizonte, sol",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (sand) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): barrel + bush",
   "L7 atmosfera: bubbles, leaves"
  ],
  "ambient": [
   "ondas",
   "gaivotas",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "lago",
  "name": "Duck Lake",
  "district": "Natureza",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#FFF3C4",
  "wall2": "#E8C34A",
  "floorA": "#7FBF5F",
  "floorB": "#6BAA4D",
  "floor": "grass",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "DUCK LAKE",
  "egg": "THE GRUMPY DUCK",
  "owner": "grandpa",
  "name_pt": "Lago dos patos",
  "back": [
   "arch",
   "window",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "bubbles",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «DUCK LAKE», montanhas, nuvens",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (grass) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: bubbles, leaves"
  ],
  "ambient": [
   "água a ondular",
   "patos",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "floresta",
  "name": "Forest",
  "district": "Natureza",
  "light": "LIGHT_TENSION",
  "exterior": true,
  "night": false,
  "wall": "#FFD6E8",
  "wall2": "#F58FB8",
  "floorA": "#7FBF5F",
  "floorB": "#6BAA4D",
  "floor": "grass",
  "accent": "#B388FF",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "FOREST",
  "egg": "SIGN: DO NOT ENTER",
  "owner": "todos",
  "name_pt": "Floresta",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «FOREST», árvores em várias profundidades",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (grass) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: dust, leaves"
  ],
  "ambient": [
   "raios de luz",
   "folhas",
   "pássaros",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "montanha",
  "name": "Mountain Top",
  "district": "Natureza",
  "light": "LIGHT_SUNSET",
  "exterior": true,
  "night": false,
  "wall": "#FFD6E8",
  "wall2": "#F58FB8",
  "floorA": "#7FBF5F",
  "floorB": "#6BAA4D",
  "floor": "grass",
  "accent": "#B388FF",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "MOUNTAIN TOP",
  "egg": "STICKVILLE FLAG",
  "owner": "matchy",
  "name_pt": "Topo da montanha",
  "back": [
   "banner",
   "window",
   "poster"
  ],
  "side": [
   "banner",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «MOUNTAIN TOP», vale e cidade lá em baixo",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (grass) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "vento",
   "nuvens a passar",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "quinta",
  "name": "Uncle's Farm",
  "district": "Natureza",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#7FBF5F",
  "floorB": "#6BAA4D",
  "floor": "grass",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "UNCLE'S FARM",
  "egg": "ROOSTER WHO WAKES UP LATE",
  "owner": "grandpa",
  "name_pt": "Quinta do tio",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "building",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "tree",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "bench",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "fountain",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "barrel",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "fan",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «UNCLE'S FARM», celeiro, moinho",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (grass) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: building, tree, bench, fountain",
   "L6 primeiro plano (parallax): barrel + bush",
   "L7 atmosfera: fan, leaves"
  ],
  "ambient": [
   "galinhas",
   "moinho",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "jardim_botanico",
  "name": "Botanic Greenhouse",
  "district": "Natureza",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFF3C4",
  "wall2": "#E8C34A",
  "floorA": "#8FB6C9",
  "floorB": "#7AA3B8",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "BOTANIC GREENHOUSE",
  "egg": "HUNGRY CARNIVOROUS PLANT",
  "owner": "olive",
  "name_pt": "Estufa botânica",
  "back": [
   "arch",
   "window",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "plant",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «BOTANIC GREENHOUSE», vidro em arco, plantas gigantes",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: plant, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: steam, dust"
  ],
  "ambient": [
   "vapor",
   "gotas",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "cascata",
  "name": "Waterfall",
  "district": "Natureza",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#E8FFC7",
  "wall2": "#B3E05B",
  "floorA": "#7FBF5F",
  "floorB": "#6BAA4D",
  "floor": "grass",
  "accent": "#B3261E",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "WATERFALL",
  "egg": "RAINBOW FOR SELFIES",
  "owner": "lexi",
  "name_pt": "Cascata",
  "back": [
   "arch",
   "window",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "bubbles",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «WATERFALL», cascata, arco-íris",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (grass) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): plant + bush",
   "L7 atmosfera: steam, bubbles, leaves"
  ],
  "ambient": [
   "água a cair",
   "névoa",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "ilha_deserta",
  "name": "Desert Island",
  "district": "Natureza",
  "light": "LIGHT_SUNSET",
  "exterior": true,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#F0D9A0",
  "floorB": "#E3C887",
  "floor": "sand",
  "accent": "#E2882F",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "DESERT ISLAND",
  "egg": "VOLLEYBALL WITH A FACE",
  "owner": "todos",
  "name_pt": "Ilha deserta",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "bubbles",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «DESERT ISLAND», mar sem fim",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (sand) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: bubbles, leaves"
  ],
  "ambient": [
   "ondas",
   "coqueiros",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "estacao_comboio",
  "name": "Train Station",
  "district": "Transportes",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFD6E8",
  "wall2": "#F58FB8",
  "floorA": "#F4EFE0",
  "floorB": "#E2D9C4",
  "floor": "tiles",
  "accent": "#B388FF",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "TRAIN STATION",
  "egg": "TRAIN ALWAYS LATE",
  "owner": "grandpa",
  "name_pt": "Estação de comboio",
  "back": [
   "screen",
   "clock",
   "window"
  ],
  "side": [
   "screen",
   "clock",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "screen",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "barrel",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "fan",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «TRAIN STATION», painel de partidas, relógio",
   "L2 paredes laterais: screen, clock, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, screen, barrel, table",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: fan, dust"
  ],
  "ambient": [
   "comboio a passar",
   "painel a rodar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "comboio",
  "name": "Inside The Train",
  "district": "Transportes",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFE0C2",
  "wall2": "#F59A52",
  "floorA": "#D9B48A",
  "floorB": "#C99F72",
  "floor": "tiles",
  "accent": "#3B6BD9",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "INSIDE THE TRAIN",
  "egg": "SUSPICIOUS CONDUCTOR",
  "owner": "todos",
  "name_pt": "Dentro do comboio",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «INSIDE THE TRAIN», janelas com paisagem",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "paisagem a deslizar",
   "abanões",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "aeroporto",
  "name": "Airport Security",
  "district": "Transportes",
  "light": "LIGHT_TENSION",
  "exterior": false,
  "night": false,
  "wall": "#E8FFC7",
  "wall2": "#B3E05B",
  "floorA": "#E9E4D3",
  "floorB": "#D5CEB8",
  "floor": "tiles",
  "accent": "#B3261E",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "AIRPORT SECURITY",
  "egg": "DETECTOR BEEPS AT STICKBOT",
  "owner": "stickbot",
  "name_pt": "Aeroporto — controlo de segurança",
  "back": [
   "screen",
   "window",
   "poster"
  ],
  "side": [
   "screen",
   "window",
   "poster"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "screen",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «AIRPORT SECURITY», painel de voos, janela com avião",
   "L2 paredes laterais: screen, window, poster",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: screen, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "luz do detetor",
   "tapete a rolar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "aviao",
  "name": "Inside The Plane",
  "district": "Transportes",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#EDE6D6",
  "floorB": "#C9C3B2",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "INSIDE THE PLANE",
  "egg": "GUS IN THE MIDDLE SEAT",
  "owner": "gus",
  "name_pt": "Dentro do avião",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.1
   }
  ],
  "fg": [
   {
    "k": "cart",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «INSIDE THE PLANE», janelas ovais, nuvens",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, table, desk, sofa",
   "L6 primeiro plano (parallax): cart + plant",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "nuvens a passar",
   "turbulência",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "autocarro",
  "name": "City Bus",
  "district": "Transportes",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#E5DCFF",
  "wall2": "#A890F0",
  "floorA": "#D8D2EA",
  "floorB": "#C2BBDD",
  "floor": "tiles",
  "accent": "#FFD23F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "CITY BUS",
  "egg": "DRIVER IN A HURRY",
  "owner": "olive",
  "name_pt": "Autocarro da cidade",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "bench",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «CITY BUS», janelas, rua a passar",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: bench, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "rua a deslizar",
   "travagens",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "elevador",
  "name": "Elevator",
  "district": "Transportes",
  "light": "LIGHT_COMEDY",
  "exterior": false,
  "night": false,
  "wall": "#FFE9A8",
  "wall2": "#F2B84B",
  "floorA": "#C48B52",
  "floorB": "#B67D46",
  "floor": "tiles",
  "accent": "#E2402F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "ELEVATOR",
  "egg": "ELEVATOR MUSIC",
  "owner": "matchy",
  "name_pt": "Elevador",
  "back": [
   "screen",
   "mirror",
   "window"
  ],
  "side": [
   "screen",
   "mirror",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "screen",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "mirror",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «ELEVATOR», painel de andares, espelho",
   "L2 paredes laterais: screen, mirror, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: screen, mirror, table, desk",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "números a mudar",
   "música de elevador",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "parque_estacionamento",
  "name": "Parking Lot",
  "district": "Transportes",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#F4EFE0",
  "floorB": "#E2D9C4",
  "floor": "tiles",
  "accent": "#B388FF",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "PARKING LOT",
  "egg": "SPOT ALWAYS TAKEN",
  "owner": "lexi",
  "name_pt": "Parque de estacionamento",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "car",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "cone",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "plant",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "flicker",
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «PARKING LOT», pilares numerados, rampas",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: car, table, desk, sofa",
   "L6 primeiro plano (parallax): cone + plant",
   "L7 atmosfera: flicker, dust"
  ],
  "ambient": [
   "luzes a falhar",
   "eco",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "bomba_gasolina",
  "name": "Gas Station",
  "district": "Transportes",
  "light": "LIGHT_NIGHT",
  "exterior": true,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#6A6F7C",
  "floorB": "#595E6B",
  "floor": "asphalt",
  "accent": "#B388FF",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "GAS STATION",
  "egg": "NO MATCHES (MATCHY!)",
  "owner": "matchy",
  "name_pt": "Bomba de gasolina",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "city",
  "mid": [
   {
    "k": "car",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "tree",
    "x": 400,
    "z": -330,
    "s": 1.0
   },
   {
    "k": "bench",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "fountain",
    "x": 960,
    "z": -380,
    "s": 1.2
   }
  ],
  "fg": [
   {
    "k": "barrel",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "bush",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "rgb",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «GAS STATION», loja de conveniência",
   "L2 laterais: prédios a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (asphalt) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: car, tree, bench, fountain",
   "L6 primeiro plano (parallax): barrel + bush",
   "L7 atmosfera: rgb, leaves"
  ],
  "ambient": [
   "néon",
   "mosquitos",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "telhado_noite",
  "name": "Rooftop At Night",
  "district": "Especiais",
  "light": "LIGHT_NIGHT",
  "exterior": true,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#FF8A3D",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "ROOFTOP AT NIGHT",
  "egg": "GRANDPA'S ANTENNA",
  "owner": "olive",
  "name_pt": "Telhado à noite",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «ROOFTOP AT NIGHT», skyline com janelas acesas, lua",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "estrelas",
   "janelas a acender",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "discoteca",
  "name": "Nightclub",
  "district": "Especiais",
  "light": "LIGHT_SPOTLIGHT",
  "exterior": false,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#B8D9A0",
  "floorB": "#9CC785",
  "floor": "tiles",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "NIGHTCLUB",
  "egg": "THE DJ IS STICKBOT",
  "owner": "lexi",
  "name_pt": "Discoteca",
  "back": [
   "screen",
   "mirror",
   "window"
  ],
  "side": [
   "screen",
   "mirror",
   "window"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "screen",
    "x": 120,
    "z": -520,
    "s": 0.8
   },
   {
    "k": "stage",
    "x": 400,
    "z": -330,
    "s": 0.9
   },
   {
    "k": "mirror",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "ball",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «NIGHTCLUB», DJ, ecrã LED",
   "L2 paredes laterais: screen, mirror, window",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: screen, stage, mirror, ball",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "lasers",
   "luzes a pulsar",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "casamento",
  "name": "Wedding Hall",
  "district": "Especiais",
  "light": "LIGHT_SUNSET",
  "exterior": false,
  "night": false,
  "wall": "#E5DCFF",
  "wall2": "#A890F0",
  "floorA": "#D8D2EA",
  "floorB": "#C2BBDD",
  "floor": "parquet",
  "accent": "#FFD23F",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "WEDDING HALL",
  "egg": "7-TIER CAKE",
  "owner": "todos",
  "name_pt": "Salão de casamento",
  "back": [
   "window",
   "arch",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "plant",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "table",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "desk",
    "x": 700,
    "z": -560,
    "s": 1.1
   },
   {
    "k": "sofa",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «WEDDING HALL», arco de flores, janelas",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (parquet) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: plant, table, desk, sofa",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "pétalas a cair",
   "velas",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "funeral_planta",
  "name": "Carlos's Funeral",
  "district": "Especiais",
  "light": "LIGHT_NIGHT",
  "exterior": true,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#FF5BA8",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "CARLOS'S FUNERAL",
  "egg": "CARLOS (THE PLANT)",
  "owner": "olive",
  "name_pt": "Funeral do Carlos (a planta)",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "plant",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "tree",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "bench",
    "x": 700,
    "z": -560,
    "s": 0.9
   },
   {
    "k": "fountain",
    "x": 960,
    "z": -380,
    "s": 0.8
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "bubbles",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «CARLOS'S FUNERAL», cemitério de vasos",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: plant, tree, bench, fountain",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: bubbles, leaves"
  ],
  "ambient": [
   "chuva",
   "folhas",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "espaco",
  "name": "Space Station",
  "district": "Especiais",
  "light": "LIGHT_NIGHT",
  "exterior": false,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#E8E2D4",
  "floorB": "#D6CFBC",
  "floor": "tiles",
  "accent": "#FF5BA8",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "SPACE STATION",
  "egg": "STICKBOT IN SPACE",
  "owner": "stickbot",
  "name_pt": "Estação espacial",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "table",
    "x": 120,
    "z": -520,
    "s": 1.1
   },
   {
    "k": "desk",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "sofa",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "plant",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «SPACE STATION», janela para a Terra",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: table, desk, sofa, plant",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "estrelas",
   "objetos sem gravidade",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "sonho",
  "name": "Dreamland",
  "district": "Especiais",
  "light": "LIGHT_SUNSET",
  "exterior": true,
  "night": false,
  "wall": "#FFF3C4",
  "wall2": "#E8C34A",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#E2402F",
  "sky": [
   "#FF9A5C",
   "#FFD9A0"
  ],
  "sign": "DREAMLAND",
  "egg": "COUNTING SHEEP",
  "owner": "gus",
  "name_pt": "Mundo dos sonhos",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «DREAMLAND», nuvens de algodão, ilhas a flutuar",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: leaves"
  ],
  "ambient": [
   "nuvens a deslizar",
   "brilhos",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "videojogo",
  "name": "Inside The Video Game",
  "district": "Especiais",
  "light": "LIGHT_COMEDY",
  "exterior": true,
  "night": false,
  "wall": "#D8F5C8",
  "wall2": "#8BCB6B",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#E2882F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "INSIDE THE VIDEO GAME",
  "egg": "HEALTH BAR",
  "owner": "lagzilla",
  "name_pt": "Dentro do videojogo",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "barrel",
    "x": 120,
    "z": -520,
    "s": 0.9
   },
   {
    "k": "tree",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "bench",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "fountain",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "fan",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «INSIDE THE VIDEO GAME», céu pixelizado",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: barrel, tree, bench, fountain",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: fan, leaves"
  ],
  "ambient": [
   "moedas a rodar",
   "inimigos",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "natal_praca",
  "name": "Christmas Square",
  "district": "Especiais",
  "light": "LIGHT_NIGHT",
  "exterior": true,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#FF8A3D",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "CHRISTMAS SQUARE",
  "egg": "TREE MATCHY BURNS EVERY YEAR",
  "owner": "todos",
  "name_pt": "Praça no Natal",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "tree",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "bench",
    "x": 400,
    "z": -330,
    "s": 1.2
   },
   {
    "k": "fountain",
    "x": 700,
    "z": -560,
    "s": 1.0
   },
   {
    "k": "lamp",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "snow",
   "rgb",
   "flicker",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «CHRISTMAS SQUARE», árvore gigante, luzes",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: tree, bench, fountain, lamp",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: snow, rgb, flicker, leaves"
  ],
  "ambient": [
   "neve a cair",
   "luzes a piscar",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "halloween_rua",
  "name": "Halloween Street",
  "district": "Especiais",
  "light": "LIGHT_HORROR",
  "exterior": true,
  "night": true,
  "wall": "#3A4272",
  "wall2": "#2A3160",
  "floorA": "#C9C3B2",
  "floorB": "#B5AE9B",
  "floor": "stone",
  "accent": "#FF5BA8",
  "sky": [
   "#141B3D",
   "#2C3B7A"
  ],
  "sign": "HALLOWEEN STREET",
  "egg": "PUMPKIN WITH GUS'S FACE",
  "owner": "gus",
  "name_pt": "Rua no Halloween",
  "back": [
   "door",
   "window",
   "poster"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "building",
    "x": 120,
    "z": -520,
    "s": 1.2
   },
   {
    "k": "door",
    "x": 400,
    "z": -330,
    "s": 1.1
   },
   {
    "k": "tree",
    "x": 700,
    "z": -560,
    "s": 1.2
   },
   {
    "k": "bench",
    "x": 960,
    "z": -380,
    "s": 1.0
   }
  ],
  "fg": [
   {
    "k": "bush",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "cone",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "steam",
   "leaves"
  ],
  "layers": [
   "L1 fundo: letreiro «HALLOWEEN STREET», casas decoradas, lua cheia",
   "L2 laterais: árvores a recuar em perspetiva",
   "L3 céu com nuvens em movimento",
   "L4 chão (stone) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: building, door, tree, bench",
   "L6 primeiro plano (parallax): bush + cone",
   "L7 atmosfera: steam, leaves"
  ],
  "ambient": [
   "névoa",
   "morcegos",
   "nuvens a passar",
   "ponteiro/sinal a mexer"
  ]
 },
 {
  "id": "tribunal_internet",
  "name": "Internet Court",
  "district": "Especiais",
  "light": "LIGHT_SPOTLIGHT",
  "exterior": false,
  "night": false,
  "wall": "#CFEFFF",
  "wall2": "#7FC4E8",
  "floorA": "#EDE6D6",
  "floorB": "#C9C3B2",
  "floor": "tiles",
  "accent": "#2E7D4F",
  "sky": [
   "#7EC8F2",
   "#CDEBFF"
  ],
  "sign": "INTERNET COURT",
  "egg": "JUDGE IS A 'LIKE'",
  "owner": "lexi",
  "name_pt": "Tribunal da Internet",
  "back": [
   "window",
   "poster",
   "clock"
  ],
  "side": [
   "window",
   "poster",
   "shelf"
  ],
  "far": "trees",
  "mid": [
   {
    "k": "table",
    "x": 120,
    "z": -520,
    "s": 1.0
   },
   {
    "k": "desk",
    "x": 400,
    "z": -330,
    "s": 0.8
   },
   {
    "k": "sofa",
    "x": 700,
    "z": -560,
    "s": 0.8
   },
   {
    "k": "plant",
    "x": 960,
    "z": -380,
    "s": 0.9
   }
  ],
  "fg": [
   {
    "k": "plant",
    "x": 130,
    "s": 1.0
   },
   {
    "k": "crates",
    "x": 990,
    "s": 0.9
   }
  ],
  "amb": [
   "dust"
  ],
  "layers": [
   "L1 fundo: letreiro «INTERNET COURT», comentários gigantes a passar",
   "L2 paredes laterais: window, poster, shelf",
   "L3 teto com vigas e candeeiros a balançar",
   "L4 chão (tiles) + tapete + sombras de contacto sob cada adereço",
   "L5 meio: table, desk, sofa, plant",
   "L6 primeiro plano (parallax): plant + crates",
   "L7 atmosfera: dust"
  ],
  "ambient": [
   "comentários a cair",
   "likes",
   "candeeiros a balançar",
   "ponteiro/sinal a mexer"
  ]
 }
];
