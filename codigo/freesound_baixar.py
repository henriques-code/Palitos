#!/usr/bin/env python3
"""Palitoons - lote curto de sons CC0 do Freesound (pre-visualizacoes HQ MP3).
Uso: python3 freesound_baixar.py listar   -> procura e grava freesound_lote.json
     python3 freesound_baixar.py baixar   -> descarrega, normaliza e regista no CSV
A chave le-se de PALITOS/.freeso/freesound_key.txt (fora do Git). Nunca a escrever aqui."""
import json, os, sys, time, csv, subprocess, urllib.request, urllib.parse, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SONS = os.path.join(RAIZ, "sons")
LOTE = os.path.join(RAIZ, "codigo", "freesound_lote.json")
CSV = os.path.join(SONS, "sons_licencas.csv")
KEY = open(os.path.join(RAIZ, ".freeso", "freesound_key.txt")).read().strip()
API = "https://freesound.org/apiv2/search/text/"
CC0 = 'license:"Creative Commons 0"'

# (categoria, pesquisa, quantos, duracao_max_s)
PEDIDOS = [
    ("cartoon", "cartoon boing", 3, 4), ("cartoon", "slide whistle", 3, 4),
    ("cartoon", "cartoon slip", 2, 4), ("cartoon", "cartoon pop", 2, 3),
    ("cartoon", "cartoon whoosh", 2, 3), ("cartoon", "cartoon spring", 2, 4),
    ("risos", "audience laugh", 3, 8), ("risos", "crowd laughing", 3, 8),
    ("multidao", "crowd applause", 3, 8), ("multidao", "crowd gasp", 2, 5),
    ("multidao", "crowd aww", 2, 5),
    ("vidros", "glass break", 4, 5),
    ("portas", "door knock", 3, 4), ("portas", "door slam", 3, 4), ("portas", "door creak", 3, 5),
    ("campainhas", "doorbell", 3, 5), ("campainhas", "bell ding", 2, 4),
    ("impactos_quedas", "body fall", 3, 4), ("impactos_quedas", "thud", 3, 3),
    ("ambiente_escritorio", "office ambience", 2, 30), ("ambiente_escritorio", "keyboard typing", 3, 10),
    ("ambiente_cozinha", "kitchen ambience", 2, 30), ("ambiente_cozinha", "frying pan sizzle", 2, 15),
    ("ambiente_cozinha", "microwave", 2, 10),
]

def get(url):
    req = urllib.request.Request(url, headers={"Authorization": "Token " + KEY})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read()

def listar():
    vistos, lote = set(), []
    for cat, q, n, dmax in PEDIDOS:
        params = {"query": q, "filter": f"{CC0} duration:[0.2 TO {dmax}]", "sort": "rating_desc",
                  "page_size": 15, "fields": "id,name,username,license,url,previews,duration,tags"}
        res = json.loads(get(API + "?" + urllib.parse.urlencode(params)))["results"]
        k = 0
        for s in res:
            if s["id"] in vistos or "zero" not in s["license"]:
                continue
            vistos.add(s["id"]); k += 1
            lote.append({"categoria": cat, "pesquisa": q, "id": s["id"], "nome": s["name"],
                         "autor": s["username"], "licenca": s["license"], "url": s["url"],
                         "preview": s["previews"]["preview-hq-mp3"], "duracao": s["duration"]})
            if k >= n: break
        print(f"{cat:22s} {q:20s} {k}/{n}")
        time.sleep(0.6)
    json.dump(lote, open(LOTE, "w"), ensure_ascii=False, indent=1)
    print("total:", len(lote))

def slug(t):
    t = re.sub(r"\.(wav|mp3|ogg|flac|aif+)$", "", t, flags=re.I)
    return re.sub(r"[^a-z0-9]+", "_", t.lower()).strip("_")[:40]

def baixar():
    lote = json.load(open(LOTE))
    ja = set(r["ficheiro"] for r in csv.DictReader(open(CSV, encoding="utf-8")))
    novos = []
    for s in lote:
        pasta = os.path.join(SONS, s["categoria"]); os.makedirs(pasta, exist_ok=True)
        rel = f"{s['categoria']}/fs{s['id']}_{slug(s['nome'])}.wav"
        if rel in ja: continue
        tmp = "/tmp/fs_%d.mp3" % s["id"]
        with urllib.request.urlopen(s["preview"], timeout=60) as r, open(tmp, "wb") as f:
            f.write(r.read())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-ac", "1", "-ar", "44100", "-af",
                        "loudnorm=I=-16:TP=-3:LRA=11", "-c:a", "pcm_s16le", os.path.join(SONS, rel)], check=True)
        novos.append([rel, s["categoria"], "Freesound (pré-visualização HQ)", s["autor"], "CC0 1.0",
                      s["url"], "Não", s["nome"]])
        print("ok", rel); time.sleep(0.4)
    with open(CSV, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(novos)
    print("novos:", len(novos))

if __name__ == "__main__":
    {"listar": listar, "baixar": baixar}[sys.argv[1]]()
