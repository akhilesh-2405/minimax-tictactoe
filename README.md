<h1 align="center">❌⭕ Minimax Tic-Tac-Toe</h1>
<p align="center"><b>An unbeatable AI opponent.</b> Minimax with alpha-beta pruning, three difficulty levels, and a live view of how the AI scores each move.</p>
<p align="center">![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white) ![License](https://img.shields.io/badge/license-MIT-green) [![CI](https://github.com/YOUR_USERNAME/minimax-tictactoe/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_USERNAME/minimax-tictactoe/actions)</p>

<!-- Add a screenshot or GIF of the app: save it as docs/demo.png, then uncomment the line below -->
<p align="center"><img src="docs/demo.png" width="800" alt="Demo"></p>

## ✨ Features

- 🤖 **Optimal AI**: on Hard it never loses. This is verified by a test that plays every possible human move sequence
- 🎚️ **Easy / Medium / Hard** by changing the search depth
- 🔍 **AI transparency**: overlay the AI's score for each square and see how many positions it explored
- 🏆 **Persistent scoreboard** (SQLite) with wins, losses and draws per difficulty
- ⌨️ Keyboard play (1–9), play as X or O, animated custom UI

## 🏗️ How it works

```mermaid
flowchart TD
  R[Current board] --> M1[Try move A] --> O1[Opponent replies...] --> S1[Score]
  R --> M2[Try move B] --> O2[Opponent replies...] --> S2[Score]
  S1 --> P[Pick the best score]
  S2 --> P
```

**Minimax:** the AI assumes you play your best, so it picks the move that maximises its worst-case outcome.
**Scoring:** `+(10 − depth)` for an AI win, `−(10 − depth)` for a loss, `0` for a draw, so the AI prefers quick wins and slow losses.
**Alpha-beta pruning:** branches that cannot change the final choice are skipped. This gives the same answer while exploring far fewer positions than the ~550,000-node game tree.

| Level  | Search depth | Behaviour                         |
| ------ | ------------ | --------------------------------- |
| Easy   | 1 ply        | Random most of the time           |
| Medium | 3 plies      | Blocks and wins, but misses forks |
| Hard   | Full         | Perfect play                      |

## 🚀 Quick start

```bash
git clone https://github.com/YOUR_USERNAME/REPO.git && cd REPO
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000**. Interactive API docs are at `/docs`.

## 🔌 API

| Method | Endpoint      | Description                                                                              |
| ------ | ------------- | ---------------------------------------------------------------------------------------- |
| POST   | `/api/move`   | `{board, ai, difficulty}` → AI move, new board, move scores, nodes explored, game status |
| POST   | `/api/result` | Record a finished game                                                                   |
| GET    | `/api/stats`  | Totals and per-difficulty record                                                         |

Boards are 9-character strings, e.g. `"X-O-X----"` (`-` is empty).

## 🗂️ Structure

```
app/engine.py    # minimax + alpha-beta (pure Python)
app/stats.py     # SQLite scoreboard
app/main.py      # FastAPI service
app/static/      # custom UI
tests/           # AI correctness, exhaustive no-loss proof, API tests
```

## 🧪 Tests

`pip install pytest httpx` then `python -m pytest`

## ⚠️ Next steps

Larger boards (4×4) with depth limits and heuristics, an online two-player mode, and move-ordering to prune even more.

## 📄 Licence

MIT
