#!/usr/bin/env python3
"""Gera os cenários procedurais de Stickville (rascunhos por aprovar) a partir do catálogo.
Uso (na raiz motor-pce):  python3 gen/gerar_cenarios.py
- lê remotion/src/pce/library/scenes_catalog.json
- escreve remotion/src/pce/scenes/procedural_specs.ts
- escreve scenes/index.ts (regista os cenários procedurais SEM substituir os construídos à mão)
- atualiza estado no catálogo JSON e o doc motor/pce/biblioteca/CENARIOS_STICKVILLE.md
"""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PCE = ROOT / "remotion/src/pce"
CAT = PCE / "library/scenes_catalog.json"
SPECS_TS = PCE / "scenes/procedural_specs.ts"
INDEX_TS = PCE / "scenes/index.ts"

HAND = {"biblioteca", "cinema", "campeonato", "casa_avo", "casa_avo_b", "casa_matchy_sala", "parque_campismo",
        "bombeiros", "cozinha", "fundo_mar"}                      # construídos à mão (não tocar)

# (wall, wall2, floorA, floorB, accent) — pares saturados, cor dominante diferente por cenário
PALETTES = [
    ("#FFE9A8", "#F2B84B", "#C48B52", "#B67D46", "#E2402F"), ("#CFEFFF", "#7FC4E8", "#EDE6D6", "#C9C3B2", "#2E7D4F"),
    ("#FFD6E8", "#F58FB8", "#F4EFE0", "#E2D9C4", "#B388FF"), ("#D8F5C8", "#8BCB6B", "#B8D9A0", "#9CC785", "#E2882F"),
    ("#FFE0C2", "#F59A52", "#D9B48A", "#C99F72", "#3B6BD9"), ("#E5DCFF", "#A890F0", "#D8D2EA", "#C2BBDD", "#FFD23F"),
    ("#FFF3C4", "#E8C34A", "#8FB6C9", "#7AA3B8", "#E2402F"), ("#CDEBE3", "#5FBFA8", "#E8E2D4", "#D6CFBC", "#FF5BA8"),
    ("#FFD1C9", "#EE7A68", "#C9C3B2", "#B8B2A0", "#2E7D4F"), ("#D5E3FF", "#6C94E8", "#E6E0D0", "#D2CBB8", "#FF8A3D"),
    ("#F3E3C3", "#C9A06A", "#9C6E45", "#8A5E39", "#4FA3D9"), ("#E8FFC7", "#B3E05B", "#E9E4D3", "#D5CEB8", "#B3261E"),
]
SKIES = {"day": ("#7EC8F2", "#CDEBFF"), "sunset": ("#FF9A5C", "#FFD9A0"), "night": ("#141B3D", "#2C3B7A"), "dusk": ("#6C7FD8", "#F5B8A0")}
FLOOR_COL = {"grass": ("#7FBF5F", "#6BAA4D"), "asphalt": ("#6A6F7C", "#595E6B"), "sand": ("#F0D9A0", "#E3C887"), "stone": ("#C9C3B2", "#B5AE9B")}

PROP_KW = [  # (regex, kind)
    (r"balc[aã]o", "counter"), (r"secret[aá]ria|escrit[oó]rio", "desk"), (r"sof[aá]", "sofa"), (r"cama|marquesa|ber[cç]o", "bed"),
    (r"banc(o|os|ada)\b|bancadas", "bench"), (r"cacifo", "locker"), (r"m[aá]quina|arcade|multibanco|vending", "machine"),
    (r"ecr[aã]|monitor|painel|tv\b|televis", "screen"), (r"quadro|placard|tabela|menu|senha", "board"),
    (r"aqu[aá]rio|tanque|frasco|piscina|banheira", "tank"), (r"planta|flores|jardim|erva", "plant"), (r"[aá]rvore", "tree"),
    (r"edif[ií]cio|casas|moinho|pr[eé]dio", "building"), (r"carros?\b|autocarro|t[aá]xi|comboio|bicicleta", "car"),
    (r"carrinho|trolley|carrinhos", "cart"), (r"caixas|cofre|malas|embalagens", "crates"), (r"palco|ringue|pista|passerelle", "stage"),
    (r"trof[eé]u|vitrine", "trophy"), (r"espelho", "mirror"), (r"fog[aã]o|cozinha|panela|fritadeira", "stove"), (r"fonte", "fountain"),
    (r"porta|elevador|cabine", "door"), (r"janela", "window"), (r"cadeira|banco\b", "stool"), (r"cone|obras", "cone"),
    (r"barril|balde|lata", "barrel"), (r"est[aá]tua|esqueleto|manequim", "statue"), (r"rel[oó]gio", "clock"),
    (r"cartaz|poster", "poster"), (r"n[eé]on", "neon"), (r"bandeira|estandarte", "banner"), (r"estante|prateleira|livros", "shelf"),
    (r"arco|port[aã]o", "arch"), (r"bola|baliza", "ball"), (r"candeeiro|poste", "lamp"), (r"mesa|bancada", "table"),
]
AMB_KW = [(r"p[oó]\b|raio", "dust"), (r"vapor|fumo|nuvem de|n[eé]voa", "steam"), (r"bolha|espuma|[aá]gua|ondas|chuva", "bubbles"),
          (r"folha|p[aá]ssaros|pombos", "leaves"), (r"fa[ií]sca|fogo|soldadura", "sparks"), (r"confet|serpentina|balões|balao", "confetti"),
          (r"neve|flocos", "snow"), (r"rgb|n[eé]on|led|luzes a (ciclar|piscar)|holofote|ciclar", "rgb"),
          (r"fluorescente|piscar|falhar|luz fria", "flicker"), (r"ventoinha|h[eé]lice|rodar|moinho", "fan")]


EN = {}
for _l in (ROOT / "gen/ingles.txt").read_text(encoding="utf-8").splitlines():
    if _l.strip():
        _i, _n, _e = _l.split("|")
        EN[_i] = (_n, _e)


def h(s, n=1 << 30):
    return int(hashlib.md5(s.encode()).hexdigest(), 16) % n


def kinds_from(text, limit):
    out = []
    for rx, k in PROP_KW:
        if re.search(rx, text.lower()) and k not in out:
            out.append(k)
    return out[:limit]


def build(c):
    cid, ext = c["id"], c["tipo"] == "exterior"
    cam = c["camadas"]
    txt_back = cam["L1_fundo"]
    txt_mid = cam["L3_meio"]
    txt_fg = cam["L6_primeiro_plano"]
    txt_all = " ".join([txt_back, txt_mid, txt_fg, cam["L7_atmosfera"], " ".join(c["movimento_ambiente"])])
    night = c["luz"] in ("LIGHT_NIGHT", "LIGHT_HORROR", "LIGHT_CINEMA")
    pal = PALETTES[h(cid, len(PALETTES))]
    wall, wall2, fa, fb, accent = pal
    if night:                                                     # noite: paredes mais escuras, cor mantém-se saturada
        wall, wall2 = "#3A4272", "#2A3160"
    sky = SKIES["night"] if night else SKIES["sunset"] if c["luz"] == "LIGHT_SUNSET" else SKIES["day"]
    bairro = c["bairro"]
    floor = "tiles"
    if ext:
        floor = "grass" if bairro in ("Natureza",) else "asphalt" if bairro in ("Avenida", "Transportes") else "stone"
        if re.search(r"areia|praia|deserto", txt_all.lower()):
            floor = "sand"
        fa, fb = FLOOR_COL[floor]
    elif bairro == "Bairro" or re.search(r"soalho|casa", txt_all.lower() + c["nome"].lower()):
        floor = "parquet"
    far = "city" if ext and (bairro in ("Avenida", "Centro", "Transportes", "Tech Park") or re.search(r"edif[ií]cio", txt_all.lower())) else "trees"

    back = kinds_from(txt_back + " " + txt_mid, 6)
    back = [k for k in back if k in ("window", "board", "screen", "door", "clock", "poster", "neon", "banner", "shelf", "arch", "mirror", "trophy", "locker")]
    for k in ("window", "poster", "clock", "board"):
        if len(back) < 3 and k not in back:
            back.append(k)
    side = [k for k in kinds_from(txt_all, 8) if k in ("shelf", "window", "poster", "locker", "board", "banner", "mirror", "clock", "screen")]
    for k in ("window", "poster", "shelf"):
        if len(side) < 3 and k not in side:
            side.append(k)

    mid_k = [k for k in kinds_from(txt_mid + " " + txt_back, 8) if k not in ("window", "poster", "clock", "neon", "banner", "arch")]
    fallback = ["tree", "bench", "fountain", "lamp", "car"] if ext else ["table", "desk", "sofa", "plant", "crates", "stool"]
    for k in fallback:
        if len(mid_k) < 4 and k not in mid_k:
            mid_k.append(k)
    slots = [(120, -520), (400, -330), (700, -560), (960, -380), (560, -760), (240, -180)]
    mid = [{"k": k, "x": slots[i][0], "z": slots[i][1], "s": round(0.8 + 0.1 * (h(cid + k, 5)), 2)} for i, k in enumerate(mid_k[:5])]

    fg_k = [k for k in kinds_from(txt_fg, 4) if k not in ("window", "poster", "clock")]
    for k in (["bush", "cone"] if ext else ["plant", "crates", "cart"]):
        if len(fg_k) < 2 and k not in fg_k:
            fg_k.append(k)
    fg = [{"k": fg_k[0], "x": 130, "s": 1.0}, {"k": fg_k[1], "x": 990, "s": 0.9}]

    amb = []
    for rx, k in AMB_KW:
        if re.search(rx, " ".join(c["movimento_ambiente"]).lower() + " " + cam["L7_atmosfera"].lower()) and k not in amb:
            amb.append(k)
    if ext and "leaves" not in amb:
        amb.append("leaves")
    if not amb or not ext and "dust" not in amb:
        amb.append("dust")

    donos = c["donos"]
    layers = [f"L1 fundo: letreiro «{EN[cid][0]}», {txt_back}",
              f"L2 paredes laterais: {', '.join(side[:3])}" if not ext else "L2 laterais: " + ("prédios" if far == "city" else "árvores") + " a recuar em perspetiva",
              f"L3 {'céu com nuvens em movimento' if ext else 'teto com vigas e candeeiros a balançar'}",
              f"L4 chão ({floor}) + tapete + sombras de contacto sob cada adereço",
              f"L5 meio: {', '.join(m['k'] for m in mid)}",
              f"L6 primeiro plano (parallax): {fg[0]['k']} + {fg[1]['k']}",
              f"L7 atmosfera: {', '.join(amb)}"]
    ambient = c["movimento_ambiente"] + (["candeeiros a balançar"] if not ext else ["nuvens a passar"]) + ["ponteiro/sinal a mexer"]
    return {"id": cid, "name": EN[cid][0].title().replace("'S", "'s"), "district": bairro, "light": c["luz"], "exterior": ext, "night": night,
            "wall": wall, "wall2": wall2, "floorA": fa, "floorB": fb, "floor": floor, "accent": accent, "sky": list(sky),
            "sign": EN[cid][0], "egg": EN[cid][1], "owner": donos, "name_pt": c["nome"], "back": back[:3], "side": side[:3], "far": far,
            "mid": mid, "fg": fg, "amb": amb, "layers": layers, "ambient": ambient}


def main():
    cat = json.loads(CAT.read_text(encoding="utf-8"))
    specs = []
    for c in cat:
        if c["id"] in HAND:
            continue
        if c["estado"].startswith("construído"):      # inclui os 3 do PCE Python (estudio_lexi aprovado: por portar, não substituir)
            continue
        specs.append(build(c))
    SPECS_TS.write_text(
        "// GERADO por gen/gerar_cenarios.py — não editar à mão. Rascunhos por aprovar (\"OK cenário <nome>\").\n"
        "export const SPECS = " + json.dumps(specs, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    INDEX_TS.write_text(INDEX_TS.read_text(encoding="utf-8").split("// ── procedurais")[0].rstrip() + """

// ── procedurais (rascunhos por aprovar, gerados do catálogo: gen/gerar_cenarios.py) — NÃO substituem os construídos à mão
import { PROCEDURAL } from "./procedural";
for (const [id, def] of Object.entries(PROCEDURAL)) {
  if (!(id in SCENES)) SCENES[id] = def;
  if (SCENES[id].layers.length < 4) throw new Error(`cenário ${id} com ${SCENES[id].layers.length} camadas (mínimo 4)`);
}
""", encoding="utf-8")
    by = {s["id"]: s for s in specs}
    for c in cat:
        if c["id"] in by:
            c["estado"] = "rascunho (procedural, por aprovar)"
            c["camadas_geradas"] = by[c["id"]]["layers"]
            c["nome_en"], c["recorrente_en"] = EN[c["id"]]
        elif c["id"] in HAND:
            c["estado"] = "construído (Remotion)"
    CAT.write_text(json.dumps(cat, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(specs)} cenários procedurais gerados; {len(HAND)} construídos à mão")


if __name__ == "__main__":
    sys.exit(main())
