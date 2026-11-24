"""Catálogo SQLite (arq. 25.3, 34.1): gerado a partir dos ficheiros da base de conhecimento.

A fonte de verdade são os ficheiros em knowledge/episodes/<ID>/ (no Git). O .sqlite
pode ser apagado e regenerado a qualquer momento (`python -m pce catalog`).
"""
from __future__ import annotations

import glob
import json
import os
import sqlite3

import yaml

from ..story.card import KNOWLEDGE_DIR

SCHEMA = """
DROP TABLE IF EXISTS episodes; DROP TABLE IF EXISTS scores; DROP TABLE IF EXISTS windows;
DROP TABLE IF EXISTS early_exits; DROP TABLE IF EXISTS platform;
CREATE TABLE episodes (id TEXT PRIMARY KEY, title TEXT, status TEXT, published TEXT, duration_s REAL,
  hook_type TEXT, device TEXT, twist_type TEXT, final_type TEXT, environment TEXT, cast_list TEXT,
  escalation_steps INTEGER, gags INTEGER, hidden_details INTEGER, punch_words INTEGER, words INTEGER,
  shot_changes_per_10s REAL, hard_cuts INTEGER, longest_quiet_s REAL, face_frame0 INTEGER, veto INTEGER);
CREATE TABLE scores (id TEXT, name TEXT, value REAL, PRIMARY KEY (id, name));
CREATE TABLE windows (id TEXT, window TEXT, score REAL, PRIMARY KEY (id, window));
CREATE TABLE early_exits (id TEXT, t_s REAL, severity TEXT, kind TEXT);
CREATE TABLE platform (id TEXT, date TEXT, platform TEXT, views INTEGER, avg_view_duration_s REAL,
  pct_viewed REAL, likes INTEGER, comments INTEGER, source TEXT);
"""


def _j(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def rebuild(knowledge_dir: str = KNOWLEDGE_DIR, db_path: str | None = None) -> str:
    db_path = db_path or os.path.join(knowledge_dir, "catalog.sqlite")
    con = sqlite3.connect(db_path)
    con.executescript(SCHEMA)
    for d in sorted(glob.glob(os.path.join(knowledge_dir, "episodes", "*"))):
        ep = os.path.basename(d)
        if not os.path.exists(os.path.join(d, "scores.json")):
            continue
        card = yaml.safe_load(open(os.path.join(d, "card.yaml"), encoding="utf-8"))
        sc, st, au = _j(os.path.join(d, "scores.json")), _j(os.path.join(d, "story.json")), _j(os.path.join(d, "audience.json"))
        mt = _j(os.path.join(d, "metrics.json"))
        con.execute("INSERT INTO episodes VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            ep, card["title"], card["status"], str(card.get("published") or ""), st["duration_s"],
            card["hook"]["type"], card["curiosity"]["device"], card["twist"]["type"], card["final"]["type"],
            card.get("environment", ""), ",".join(card.get("cast", [])), st["escalation_steps"],
            card.get("gags", 0), card.get("hidden_details", 0), st["punch_words"], mt["logical"]["words"],
            mt["pixel"]["shot_changes_per_10s"], mt["pixel"]["hard_cuts"], mt["pixel"]["longest_quiet_s"],
            int(bool(card["hook"]["face_frame0"])), int(bool(st["veto"]))))
        for k, v in sc.items():
            if isinstance(v, dict) and "value" in v:
                con.execute("INSERT INTO scores VALUES (?,?,?)", (ep, k, v["value"]))
        con.execute("INSERT INTO scores VALUES (?,?,?)", (ep, "PRI", sc["PRI"]))
        for w in au["windows"]:
            con.execute("INSERT INTO windows VALUES (?,?,?)", (ep, w["window"], w["score"]))
        con.execute("INSERT INTO windows VALUES (?,?,?)", (ep, "atenção ao fim (modelo)", au["attention_end"]))
        for e in au["early_exits"]:
            con.execute("INSERT INTO early_exits VALUES (?,?,?,?)", (ep, e["t_s"], e["severity"], e["kind"]))
        pp = os.path.join(d, "platform.json")
        if os.path.exists(pp):
            for r in _j(pp).get("readings", []):
                con.execute("INSERT INTO platform VALUES (?,?,?,?,?,?,?,?,?)", (
                    ep, r.get("date"), r.get("platform"), r.get("views"), r.get("avg_view_duration_s"),
                    r.get("pct_viewed"), r.get("likes"), r.get("comments"), r.get("source")))
    con.commit()
    con.close()
    return db_path
