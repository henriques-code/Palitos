"""Growth Director + WINNERS REPORT (arq. 35; diretrizes 10 e 11).

Lê o catálogo e produz knowledge/WINNERS_REPORT.md:
  episódios mais fortes · elementos comuns · tendências · hipóteses e testes sugeridos.
Regras: diz sempre o n; nunca inventa números ("sem dado"); hipóteses com nível de confiança;
cada teste muda UMA variável.
"""
from __future__ import annotations

import datetime as _dt
import os
import sqlite3
from collections import defaultdict
from statistics import mean

from ..story.card import KNOWLEDGE_DIR
from .catalog import rebuild

SCORE_COLS = ["PRI", "hook", "curiosity", "retention", "payoff", "rewatch", "emotion", "quality"]
ATTRS = {
    "hook_type": "tipo de gancho", "device": "dispositivo de curiosidade", "twist_type": "tipo de twist",
    "final_type": "tipo de final", "face_frame0": "rosto no fotograma 0", "dur_bucket": "duração",
    "cuts_bucket": "cortes secos", "device_present": "dispositivo de progresso visível",
    "static_end": "cartão final parado",
}
WINNER_PRI = 80.0     # "mais fortes" = PRI ≥ 80 (verde/amarelo alto); se ninguém ou todos passarem, usa a metade de cima
TESTS = {
    "device": "Manter tudo igual e mudar só o dispositivo: um episódio com contador/temporizador visível vs. um sem",
    "final_type": "Mesmo tipo de história, finais diferentes: `loop_reset` vs `in_world_cta`",
    "twist_type": "Testar `reveal_recontextualize` (twist que muda o início) noutra dupla de personagens",
    "hook_type": "Mesma premissa, gancho diferente: `demand_impossible` vs `stakes_rule`",
    "face_frame0": "Confirmar com dados reais: abrir sempre com rosto + conflito no fotograma 0",
    "dur_bucket": "Duas versões do mesmo episódio: 16 s vs 19 s (Trial Reel no Instagram, se disponível)",
    "device_present": "Próximos 2 episódios com contador/temporizador visível; medir a janela 2–5 s e a retenção real",
    "static_end": "Nunca mais cartão final parado; comparar a retenção dos últimos 3 s",
    "cuts_bucket": "Cortes entre planos permitidos (OK cortes, 29/11): medir se mais cortes = mais retenção real",
}


def confidence(n_min: int) -> str:
    return "fraca" if n_min < 5 else "média" if n_min < 15 else "forte"


def _bucket_dur(d: float) -> str:
    return "15–19 s" if d <= 19 else "19–22 s" if d <= 22 else "> 22 s (fora da regra)"


KNOWLEDGE_DIR_FOR_ROWS = [KNOWLEDGE_DIR]


def _rows(con: sqlite3.Connection) -> list[dict]:
    con.row_factory = sqlite3.Row
    eps = [dict(r) for r in con.execute("SELECT * FROM episodes ORDER BY id")]
    for e in eps:
        for r in con.execute("SELECT name, value FROM scores WHERE id=?", (e["id"],)):
            e[r["name"]] = r["value"]
        e["windows"] = {r["window"]: r["score"] for r in con.execute("SELECT window, score FROM windows WHERE id=?", (e["id"],))}
        e["exits"] = [dict(r) for r in con.execute("SELECT * FROM early_exits WHERE id=? ORDER BY t_s", (e["id"],))]
        e["platform"] = [dict(r) for r in con.execute("SELECT * FROM platform WHERE id=? ORDER BY date", (e["id"],))]
        e["dur_bucket"] = _bucket_dur(e["duration_s"])
        sp = os.path.join(KNOWLEDGE_DIR_FOR_ROWS[0], "episodes", e["id"], "scores.json")
        if os.path.exists(sp):
            import json as _json
            e["indicators"] = _json.load(open(sp, encoding="utf-8")).get("indicators", {})
        e["cuts_bucket"] = "0" if e["hard_cuts"] == 0 else "≥ 1"
        e["face_frame0"] = "sim" if e["face_frame0"] else "não"
        e["device_present"] = "não" if e["device"] == "none" else "sim"
        e["static_end"] = "sim" if e["final_type"] == "static_end_card" else "não"
    return eps


def _fmt(v, nd=0):
    return "sem dado" if v is None else (f"{v:.{nd}f}" if isinstance(v, float) else str(v))


def build_report(knowledge_dir: str = KNOWLEDGE_DIR) -> str:
    db = rebuild(knowledge_dir)
    KNOWLEDGE_DIR_FOR_ROWS[0] = knowledge_dir
    con = sqlite3.connect(db)
    eps = _rows(con)
    con.close()
    if not eps:
        raise RuntimeError("catálogo vazio: correr `python -m pce learn <ID>` primeiro")
    n = len(eps)
    ranked = sorted(eps, key=lambda e: e["PRI"], reverse=True)
    top = [e for e in ranked if e["PRI"] >= WINNER_PRI]
    if not top or len(top) == n:
        top = ranked[: max(1, n // 2)] if n > 1 else ranked
    rest = [e for e in ranked if e not in top]
    L: list[str] = []
    today = _dt.date.today().isoformat()
    L += [f"# WINNERS REPORT — Palitoons", "",
          f"> Gerado automaticamente pelo Growth Director · {today} · **{n} episódios na base** "
          f"({sum(e['status'] == 'published' for e in eps)} publicados).",
          "> Notas do PCE = modelo do motor (PRI). Dados reais = leituras das plataformas. "
          "Nada é inventado: o que não existe aparece como \"sem dado\".", ""]
    if n < 5:
        L += [f"⚠️ **Amostra pequena (n = {n}).** Tudo o que se segue são **hipóteses**, não conclusões. "
              "A confiança só sobe para \"média\" com ≥ 5 episódios por categoria.", ""]

    # 0. os 3 indicadores do João (diretriz 15)
    L += ["## Os 3 indicadores", "", "| Episódio | Viral Potential | Story Strength | Production Quality |",
          "|---|---|---|---|"]
    for e in ranked:
        ind = e.get("indicators", {})
        L.append(f"| **{e['id']}** {e['title']} | {_fmt(ind.get('viral_potential'))} | {_fmt(ind.get('story_strength'))} | "
                 f"{_fmt(ind.get('production_quality'))} |")
    L += ["", "_Tudo o que vem a seguir é detalhe interno do motor (para o Growth Director e para diagnóstico)._", ""]

    # 1. ranking
    L += ["## 1. Episódios mais fortes (detalhe interno)", "",
          "| # | Episódio | Estado | PRI | Hook | Curiosity | Retention | Payoff | Rewatch | Emotion | Quality | Veto da história |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, e in enumerate(ranked, 1):
        L.append(f"| {i} | **{e['id']}** {e['title']} | {e['status']} | **{_fmt(e['PRI'])}** | " +
                 " | ".join(_fmt(e.get(k)) for k in SCORE_COLS[1:]) + f" | {'⛔ sim' if e['veto'] else 'não'} |")
    L += ["", "**Dados reais (última leitura por plataforma):**", "",
          "| Episódio | YouTube | Instagram | TikTok | Facebook | Data |", "|---|---|---|---|---|---|"]
    for e in ranked:
        last = {}
        for r in e["platform"]:
            last[r["platform"]] = r
        cell = lambda p: _fmt(last.get(p, {}).get("views")) if p in last else "sem dado"
        dates = sorted({r["date"] for r in e["platform"] if r.get("date")})
        L.append(f"| {e['id']} | {cell('youtube')} | {cell('instagram')} | {cell('tiktok')} | {cell('facebook')} | {', '.join(dates) or '—'} |")
    comparable = [e for e in eps if any(r.get("pct_viewed") is not None for r in e["platform"])]
    L += ["", f"Episódios com % visto ou duração média real: **{len(comparable)}**. "
          + ("Ainda não é possível validar o PRI contra a retenção real." if len(comparable) < 5 else ""), ""]

    # 2. janelas do Audience Director
    L += ["## 2. Audience Director: onde se ganha e onde se perde", "",
          "| Episódio | 0–2 s | 2–5 s | 5–10 s | Recompensa final | Atenção ao fim (modelo) |", "|---|---|---|---|---|---|"]
    for e in ranked:
        w = e["windows"]
        L.append(f"| {e['id']} | {_fmt(w.get('0-2s'))} | {_fmt(w.get('2-5s'))} | {_fmt(w.get('5-10s'))} | "
                 f"{_fmt(w.get('recompensa final'))} | {_fmt(w.get('atenção ao fim (modelo)'))} |")
    kinds = defaultdict(list)
    for e in eps:
        for x in e["exits"]:
            kinds[x["kind"]].append(e["id"])
    if kinds:
        L += ["", "**Riscos de abandono mais frequentes (Early Exit Detector):**", ""]
        for k, ids in sorted(kinds.items(), key=lambda kv: -len(set(kv[1]))):
            L.append(f"- **{k}**: {len(set(ids))} de {n} episódios ({', '.join(sorted(set(ids)))})")
    L.append("")

    # 3. elementos comuns
    L += ["## 3. Elementos comuns", "",
          f"**Mais fortes** = PRI ≥ {WINNER_PRI:.0f}. Comparação **mais fortes** ({', '.join(e['id'] for e in top)}) vs **restantes** "
          f"({', '.join(e['id'] for e in rest) or '—'}), e média do PRI por categoria.", "",
          "| Atributo | Categoria | n | PRI médio | Nos mais fortes |", "|---|---|---|---|---|"]
    diffs = []
    for attr, label in ATTRS.items():
        groups = defaultdict(list)
        for e in eps:
            groups[e[attr]].append(e["PRI"])
        top_vals = {e[attr] for e in top}
        rest_vals = {e[attr] for e in rest}
        for cat, vals in sorted(groups.items(), key=lambda kv: -mean(kv[1])):
            L.append(f"| {label} | `{cat}` | {len(vals)} | {mean(vals):.0f} | {'✅' if cat in top_vals else ''} |")
        if rest and top_vals.isdisjoint(rest_vals):
            t_mean = mean(e["PRI"] for e in top)
            r_mean = mean(e["PRI"] for e in rest)
            diffs.append((attr, label, sorted(top_vals), sorted(rest_vals), t_mean - r_mean,
                          min(len(top), len(rest))))
    shared = [ATTRS[a] + f" = `{next(iter({e[a] for e in top}))}`" for a in ATTRS if len({e[a] for e in top}) == 1 and len(top) > 1]
    L += ["", "**Partilhado por todos os mais fortes:** " + ("; ".join(shared) if shared else "nada em comum ainda (ou só 1 episódio no topo)."), ""]

    # 4. tendências
    L += ["## 4. Tendências", "", "| Episódio (ordem) | PRI | Duração | Palavras | Cortes secos | Tempo parado máx. |",
          "|---|---|---|---|---|---|"]
    for e in eps:
        L.append(f"| {e['id']} | {_fmt(e['PRI'])} | {e['duration_s']:.1f} s | {e['words']} | {e['hard_cuts']} | {e['longest_quiet_s']:.1f} s |")
    if n >= 2:
        delta = eps[-1]["PRI"] - eps[0]["PRI"]
        L += ["", f"Do primeiro ao último episódio da base, o PRI {'subiu' if delta > 0 else 'desceu'} {abs(delta):.0f} pontos "
              f"({eps[0]['id']} → {eps[-1]['id']})."]
    L.append("")

    # 5. hipóteses e testes
    L += ["## 5. Hipóteses para os próximos episódios", ""]
    if not diffs:
        L += ["Ainda não há diferenças claras entre os mais fortes e os restantes.", ""]
    for i, (attr, label, tv, rv, d, nmin) in enumerate(sorted(diffs, key=lambda x: -x[4]), 1):
        L += [f"**H{i} — {label}:** os mais fortes têm `{', '.join(map(str, tv))}`; os restantes `{', '.join(map(str, rv))}` "
              f"(diferença média de PRI: +{d:.0f}). Confiança: **{confidence(nmin)}** (n por grupo = {nmin}).",
              f"- Teste sugerido (muda só 1 variável): {TESTS.get(attr, 'repetir com outra história')}", ""]
    if len(diffs) > 2 and all(x[5] <= 2 for x in diffs):
        L += ["⚠️ **Hipóteses misturadas:** o grupo mais fraco difere em várias coisas ao mesmo tempo, por isso ainda não se "
              "sabe qual delas pesa mais. Só testes que mudam **uma variável de cada vez** as separam.", ""]
    weakest = defaultdict(list)
    for e in eps:
        for k in SCORE_COLS[1:6]:
            if e.get(k) is not None:
                weakest[k].append(e[k])
    if weakest:
        low = min(weakest.items(), key=lambda kv: mean(kv[1]))
        L += [f"**Ponto mais fraco da base:** `{low[0]}` (média {mean(low[1]):.0f}). "
              "É o primeiro sítio onde um teste pode dar mais ganho.", ""]
    L += ["---", "Regenerar: `python -m pce learn <ID>` depois de cada episódio · `python -m pce winners` para este relatório."]
    out = "\n".join(L) + "\n"
    with open(os.path.join(knowledge_dir, "WINNERS_REPORT.md"), "w", encoding="utf-8") as f:
        f.write(out)
    return out
