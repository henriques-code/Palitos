"""Correlation Report (arq. 38; diretriz 21): que notas do PCE preveem o desempenho real?

Compara, por plataforma, as notas (Hook, Curiosity, Payoff, Retention, PRI e os 3 indicadores)
com as métricas reais registadas (`pce platform`): retenção real (% visto ou duração média),
likes, comentários, partilhas e rewatch estimado (views ÷ espetadores únicos, quando existir).

Spearman (ordens) porque é robusto com poucos dados. Só calcula com n ≥ MIN_N episódios que
tenham o mesmo dado na mesma plataforma; abaixo disso diz "insuficiente" e não inventa nada.
"""
from __future__ import annotations

import datetime as _dt
import glob
import json
import os
from typing import Optional

from ..story.card import KNOWLEDGE_DIR

MIN_N = 5
SCORES = ["hook", "curiosity", "payoff", "retention", "PRI", "viral_potential", "story_strength", "production_quality"]
TARGETS = {
    "retencao_real": "retenção real (% visto)",
    "avg_view_duration_s": "duração média vista (s)",
    "likes_por_1k": "likes por 1000 views",
    "comments_por_1k": "comentários por 1000 views",
    "shares_por_1k": "partilhas por 1000 views",
    "rewatch_estimado": "rewatch estimado (views ÷ espetadores)",
    "views": "views",
}


def _rank(xs: list[float]) -> list[float]:
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a: list[float], b: list[float]) -> Optional[float]:
    if len(a) < 3:
        return None
    ra, rb = _rank(a), _rank(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    va = sum((x - ma) ** 2 for x in ra) ** 0.5
    vb = sum((y - mb) ** 2 for y in rb) ** 0.5
    return None if va == 0 or vb == 0 else cov / (va * vb)


def _latest_by_platform(readings: list[dict]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for r in sorted(readings, key=lambda r: r.get("date") or ""):
        out[r["platform"]] = r
    return out


def _targets(r: dict) -> dict[str, Optional[float]]:
    v = r.get("views")
    per1k = lambda x: None if (x is None or not v) else 1000.0 * x / v
    uniq = r.get("unique_viewers")
    return {
        "retencao_real": r.get("pct_viewed"),
        "avg_view_duration_s": r.get("avg_view_duration_s"),
        "likes_por_1k": per1k(r.get("likes")),
        "comments_por_1k": per1k(r.get("comments")),
        "shares_por_1k": per1k(r.get("shares")),
        "rewatch_estimado": None if (not v or not uniq) else v / uniq,
        "views": v,
    }


def collect(knowledge_dir: str = KNOWLEDGE_DIR) -> list[dict]:
    rows = []
    for d in sorted(glob.glob(os.path.join(knowledge_dir, "episodes", "*"))):
        sp, pp = os.path.join(d, "scores.json"), os.path.join(d, "platform.json")
        if not (os.path.exists(sp) and os.path.exists(pp)):
            continue
        sc = json.load(open(sp, encoding="utf-8"))
        ind = sc.get("indicators", {})
        scores = {k: (sc[k]["value"] if isinstance(sc.get(k), dict) else sc.get(k)) for k in ("hook", "curiosity", "payoff", "retention")}
        scores["PRI"] = sc.get("PRI")
        scores.update({k: ind.get(k) for k in ("viral_potential", "story_strength", "production_quality")})
        for plat, r in _latest_by_platform(json.load(open(pp, encoding="utf-8")).get("readings", [])).items():
            rows.append({"id": os.path.basename(d), "platform": plat, "date": r.get("date"), "scores": scores,
                         "targets": _targets(r)})
    return rows


def build_report(knowledge_dir: str = KNOWLEDGE_DIR) -> str:
    rows = collect(knowledge_dir)
    L = ["# CORRELATION REPORT — que notas preveem o desempenho real?", "",
         f"> Gerado pelo Growth Director · {_dt.date.today().isoformat()} · Spearman, só com n ≥ {MIN_N} "
         "episódios com o mesmo dado na mesma plataforma. Nada é estimado nem inventado.", ""]
    plats = sorted({r["platform"] for r in rows})
    if not plats:
        L += ["Ainda não há leituras de plataformas na base. Registar com `python -m pce platform …`.", ""]
    for plat in plats:
        pr = [r for r in rows if r["platform"] == plat]
        L += [f"## {plat}", "", "| Métrica real | n com dado | " + " | ".join(SCORES) + " |",
              "|---|---|" + "---|" * len(SCORES)]
        for t, label in TARGETS.items():
            have = [r for r in pr if r["targets"][t] is not None]
            cells = []
            for s in SCORES:
                pairs = [(r["scores"][s], r["targets"][t]) for r in have if r["scores"].get(s) is not None]
                if len(pairs) < MIN_N:
                    cells.append("—")
                else:
                    rho = spearman([p[0] for p in pairs], [p[1] for p in pairs])
                    cells.append("—" if rho is None else f"{rho:+.2f}")
            L.append(f"| {label} | {len(have)} | " + " | ".join(cells) + " |")
        n_any = max((sum(r["targets"][t] is not None for r in pr) for t in TARGETS), default=0)
        if n_any < MIN_N:
            L += ["", f"⚠️ **Insuficiente:** no máximo {n_any} episódio(s) com dados em {plat} (mínimo {MIN_N}). "
                  "Sem correlações calculadas."]
        L.append("")
    L += ["## Como ler (quando houver dados)",
          "- **ρ ≥ +0,5**: a nota acompanha bem o desempenho real → mantém ou sobe o peso.",
          "- **ρ entre −0,3 e +0,3**: a nota não prevê nada → candidata a mudar ou sair dos indicadores.",
          "- **ρ ≤ −0,3**: a nota engana → rever com urgência.",
          "- Com n < 15 qualquer correlação é frágil: só muda pesos com o OK do João.", "",
          "---", "Registar dados reais: `python -m pce platform S0006 youtube --date 2026-11-24 --views 1234 --pct-viewed 71 --likes 40 --comments 5`"]
    out = "\n".join(L) + "\n"
    with open(os.path.join(knowledge_dir, "CORRELATION_REPORT.md"), "w", encoding="utf-8") as f:
        f.write(out)
    return out


def add_reading(ep_id: str, platform: str, date: str, source: str, knowledge_dir: str = KNOWLEDGE_DIR, **vals) -> dict:
    """Acrescenta uma leitura real (os campos não dados ficam null = "sem dado")."""
    path = os.path.join(knowledge_dir, "episodes", ep_id, "platform.json")
    data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"readings": []}
    rec = {"date": date, "platform": platform, "views": None, "unique_viewers": None, "avg_view_duration_s": None,
           "pct_viewed": None, "likes": None, "comments": None, "shares": None, "source": source}
    rec.update({k: v for k, v in vals.items() if v is not None})
    data["readings"].append(rec)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return rec
