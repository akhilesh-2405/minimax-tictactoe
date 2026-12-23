"""FastAPI service for the Tic-Tac-Toe AI."""
from __future__ import annotations

from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from . import stats
from .engine import choose_move, outcome

app = FastAPI(title="Minimax Tic-Tac-Toe")
Difficulty = Literal["easy", "medium", "hard"]


class MoveRequest(BaseModel):
    board: str = Field(pattern=r"^[XO-]{9}$")
    ai: Literal["X", "O"]
    difficulty: Difficulty = "hard"


class ResultRequest(BaseModel):
    difficulty: Difficulty
    outcome: Literal["win", "loss", "draw"]


@app.post("/api/move")
def move(req: MoveRequest):
    try:
        r = choose_move(req.board, req.ai, req.difficulty)
    except ValueError as e:
        raise HTTPException(422, str(e)) from e
    return {"move": r.move, "board": r.board, "scores": r.scores, "nodes": r.nodes, **outcome(r.board)}


@app.post("/api/result", status_code=201)
def result(req: ResultRequest):
    stats.record(req.difficulty, req.outcome)
    return stats.summary()


@app.get("/api/stats")
def get_stats():
    return stats.summary()


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True), name="static")
