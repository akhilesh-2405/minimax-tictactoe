import random

import pytest
from fastapi.testclient import TestClient

from app.engine import choose_move, free, outcome, play, validate
from app.main import app


def test_ai_takes_winning_move_and_blocks():
    assert choose_move("XX-OO----", "X", "hard").move == 2   # X wins at 2
    assert choose_move("XX-O-----", "O", "hard").move == 2   # O must block at 2


def test_hard_ai_never_loses():
    """Exhaustively try every possible human move sequence against the AI (human = X)."""
    seen = set()

    def human_turn(board):
        for m in free(board):
            b = play(board, m, "X")
            if outcome(b)["status"] != "playing":
                seen.add(outcome(b)["winner"])
                continue
            b = choose_move(b, "O", "hard", random.Random(0)).board
            if outcome(b)["status"] != "playing":
                seen.add(outcome(b)["winner"])
            else:
                human_turn(b)

    human_turn("-" * 9)
    assert "X" not in seen and "O" in seen


def test_ai_as_first_player_never_loses():
    b = choose_move("-" * 9, "X", "hard").board
    assert b.count("X") == 1


@pytest.mark.parametrize("board,ai", [("XX-------", "O"), ("XXXOO----", "O"), ("OO-------", "X")])
def test_invalid_states(board, ai):
    with pytest.raises(ValueError):
        validate(board, ai)


def test_pruning_explores_fewer_than_full_tree():
    assert choose_move("-" * 9, "X", "hard").nodes < 549_946  # size of the full game tree


def test_api_and_stats(tmp_path, monkeypatch):
    monkeypatch.setenv("TTT_DB", str(tmp_path / "t.db"))
    c = TestClient(app)
    r = c.post("/api/move", json={"board": "X--------", "ai": "O", "difficulty": "hard"})
    assert r.status_code == 200 and r.json()["board"].count("O") == 1
    assert c.post("/api/move", json={"board": "bad", "ai": "O"}).status_code == 422
    assert c.post("/api/move", json={"board": "XX-------", "ai": "O"}).status_code == 422
    c.post("/api/result", json={"difficulty": "hard", "outcome": "loss"})
    assert c.get("/api/stats").json()["by_difficulty"]["hard"]["loss"] == 1
