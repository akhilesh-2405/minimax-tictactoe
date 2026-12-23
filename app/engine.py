"""Tic-Tac-Toe engine: Minimax with alpha-beta pruning and three difficulty levels.

A board is a 9-character string of 'X', 'O' and '-' (empty), read left to right, top to bottom.
"""
from __future__ import annotations

import random
from dataclasses import dataclass

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
LIMITS = {"easy": 1, "medium": 3, "hard": 9}  # how many plies ahead the AI looks


def other(p: str) -> str:
    return "O" if p == "X" else "X"


def winning_line(board: str) -> tuple[int, int, int] | None:
    return next((l for l in LINES if board[l[0]] != "-" and board[l[0]] == board[l[1]] == board[l[2]]), None)


def free(board: str) -> list[int]:
    return [i for i, c in enumerate(board) if c == "-"]


def play(board: str, i: int, p: str) -> str:
    return board[:i] + p + board[i + 1:]


def outcome(board: str) -> dict:
    line = winning_line(board)
    if line:
        return {"status": "win", "winner": board[line[0]], "line": list(line)}
    return {"status": "draw" if "-" not in board else "playing", "winner": None, "line": []}


@dataclass
class Stats:
    nodes: int = 0


def _minimax(board: str, turn: str, ai: str, alpha: int, beta: int, depth: int, limit: int, st: Stats) -> int:
    """Score for the AI: +(10-depth) if it wins, -(10-depth) if it loses, 0 for a draw.

    Alpha-beta pruning skips branches that cannot change the final decision.
    """
    st.nodes += 1
    line = winning_line(board)
    if line:
        return 10 - depth if board[line[0]] == ai else depth - 10
    if "-" not in board or depth >= limit:
        return 0
    if turn == ai:
        best = -99
        for m in free(board):
            best = max(best, _minimax(play(board, m, turn), other(turn), ai, alpha, beta, depth + 1, limit, st))
            alpha = max(alpha, best)
            if alpha >= beta:
                break
        return best
    best = 99
    for m in free(board):
        best = min(best, _minimax(play(board, m, turn), other(turn), ai, alpha, beta, depth + 1, limit, st))
        beta = min(beta, best)
        if alpha >= beta:
            break
    return best


@dataclass
class MoveResult:
    move: int
    board: str
    scores: dict[int, int]
    nodes: int


def validate(board: str, ai: str) -> None:
    x, o = board.count("X"), board.count("O")
    if x - o not in (0, 1):
        raise ValueError("Impossible board: X always moves first and players alternate.")
    if winning_line(board) or "-" not in board:
        raise ValueError("The game is already over.")
    if ("X" if x == o else "O") != ai:
        raise ValueError("It is not the AI's turn.")


def choose_move(board: str, ai: str, difficulty: str = "hard", rng: random.Random | None = None) -> MoveResult:
    rng = rng or random.Random()
    validate(board, ai)
    st = Stats()
    limit = LIMITS[difficulty]
    scores = {m: _minimax(play(board, m, ai), other(ai), ai, -99, 99, 1, limit, st) for m in free(board)}
    if difficulty == "easy" and rng.random() < 0.7:
        move = rng.choice(list(scores))  # easy mode plays randomly most of the time
    else:
        top = max(scores.values())
        move = rng.choice([m for m, s in scores.items() if s == top])
    return MoveResult(move, play(board, move, ai), scores, st.nodes)
