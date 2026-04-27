# Python Chess Bot Skeleton — Starter Template

A minimal skeleton for building a UCI-compatible chess engine in Python.
Designed for friendly competitions — fork it, edit one file, and battle.

---

## How it works

This project implements the **UCI protocol** (Universal Chess Interface), the standard way chess engines communicate with GUIs like [Cute Chess](https://cutechess.com/) or [Arena](http://www.playwitharena.de/). Your engine is just a process that reads commands from stdin and writes moves to stdout — the skeleton handles all of that for you.

**The only file you need to edit is `engine.py`.**

```text
chess_bot/
├── main.py        ← UCI loop — don't touch this
├── engine.py      ← Your bot's brain — edit this
└── requirements.txt
```

---

## Getting started

**1. Clone and install dependencies**

```bash
git clone https://github.com/Aitaneuh/python-chess-bot-skeleton.git
cd python-chess-bot-skeleton
pip install -r requirements.txt
```

**2. Open `engine.py` and make it yours**

Change the name and author at the top:

```python
ENGINE_NAME = "MyChessBot"
ENGINE_AUTHOR = "Your Name"
```

Then replace the body of `pick_move()` with your strategy:

```python
def pick_move(board: chess.Board) -> chess.Move:
    # Your logic here. Default is a random legal move.
    return random.choice(list(board.legal_moves))
```

That's it. `main.py` will handle the rest.

---

## Build a standalone `.exe`

To register your bot in a GUI tournament, you need a single executable:

```bash
pyinstaller --onefile main.py
```

Your bot will be at `dist/main.exe` (or `dist/main` on Linux/macOS).
Point Cute Chess at that file to add it as an engine.

---

## Running a tournament

1. Download [Cute Chess](https://cutechess.com/)
2. Go to **Tools → Engines → Add engine**, and point it to each `.exe`
3. Go to **Tools → New Tournament**, pick Round Robin, set time controls, and start

Cute Chess handles pairings, results, and rankings automatically.

---

## Ideas for your bot

Listed roughly by difficulty:

| Level | Idea |
|-------|------|
| 🟢 Beginner | Always capture if possible, else play random |
| 🟢 Beginner | Prefer moves that give check |
| 🟡 Intermediate | 1-ply search — pick the move that maximises your material score |
| 🟡 Intermediate | Minimax search with a depth of 2–3 |
| 🔴 Advanced | Minimax + alpha-beta pruning (much faster, same result) |
| 🔴 Advanced | Add positional evaluation (center control, king safety, pawn structure) |
| ⚫ Unhinged | Ask an LLM what to play. Train a neural net. Use a random forest. Go wild. |

A `material_score()` helper and a `PIECE_VALUES` dict are already provided in `engine.py` to give you a head start on evaluation.

---

## Useful `python-chess` snippets

```python
board.legal_moves          # all legal moves in the position
board.turn                 # chess.WHITE or chess.BLACK
board.is_check()           # True if the current side is in check
board.is_checkmate()       # True if it's checkmate
board.piece_at(square)     # piece on a square, or None

board.copy()               # copy the board before experimenting
board.push(move)           # apply a move in place
board.pop()                # undo the last move
```

Full docs: [python-chess.readthedocs.io](https://python-chess.readthedocs.io/)

---

## Rules for the contest

- Only `engine.py` may be modified
- No external API calls during a game (no querying Stockfish, no cloud calls)
- Time control: classic 10 minutes games

---

## Project structure at a glance

```text
main.py
  └─ reads UCI commands from stdin
  └─ calls pick_move(board) from engine.py
  └─ writes bestmove to stdout

engine.py
  └─ pick_move(board) → your strategy lives here
  └─ material_score(board) → helper for evaluation
  └─ PIECE_VALUES → standard centipawn values
```
