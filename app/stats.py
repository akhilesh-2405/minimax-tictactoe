"""Win/loss/draw tracking, persisted in SQLite (standard library only)."""
from __future__ import annotations

import os
import sqlite3
from contextlib import closing
from pathlib import Path

DEFAULT_DB = Path(__file__).resolve().parent.parent / "data" / "stats.db"
OUTCOMES = ("win", "loss", "draw")
DIFFICULTIES = ("easy", "medium", "hard")


def _connect() -> sqlite3.Connection:
    path = Path(os.getenv("TTT_DB", DEFAULT_DB))  # read per call so tests can override it
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS games (id INTEGER PRIMARY KEY, "
                 "played_at TEXT DEFAULT CURRENT_TIMESTAMP, difficulty TEXT NOT NULL, outcome TEXT NOT NULL)")
    return conn


def record(difficulty: str, outcome: str) -> None:
    with closing(_connect()) as conn, conn:
        conn.execute("INSERT INTO games (difficulty, outcome) VALUES (?, ?)", (difficulty, outcome))


def summary() -> dict:
    with closing(_connect()) as conn:
        rows = conn.execute("SELECT difficulty, outcome, COUNT(*) FROM games GROUP BY 1, 2").fetchall()
    zero = lambda: dict.fromkeys(OUTCOMES, 0)
    out = {"total": zero(), "by_difficulty": {d: zero() for d in DIFFICULTIES}}
    for diff, res, n in rows:
        out["total"][res] += n
        out["by_difficulty"][diff][res] += n
    return out
