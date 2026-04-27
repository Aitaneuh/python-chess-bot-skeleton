"""
main.py — UCI protocol loop
============================
You don't need to touch this file.
It handles all communication with chess GUIs (Arena, Cute Chess, etc.)
and calls your engine from engine.py to pick moves.

UCI works by reading commands from stdin and writing responses to stdout.
"""

import sys
import chess
from engine import pick_move, ENGINE_NAME, ENGINE_AUTHOR


def send(msg: str):
    """Send a message to the GUI."""
    print(msg, flush=True)


def uci_loop():
    board = chess.Board()

    while True:
        line = input().strip()

        if not line:
            continue

        if line == "uci":
            send(f"id name {ENGINE_NAME}")
            send(f"id author {ENGINE_AUTHOR}")
            send("uciok")

        elif line == "isready":
            send("readyok")

        elif line == "ucinewgame":
            board = chess.Board()

        elif line.startswith("position"):
            # Examples:
            #   position startpos
            #   position startpos moves e2e4 e7e5
            #   position fen <fen> moves ...
            board = parse_position(line)

        elif line.startswith("go"):
            # The GUI asks us to think and return a move.
            # A real engine would parse time controls here.
            # For simplicity, we just call pick_move immediately.
            move = pick_move(board)
            send(f"bestmove {move.uci()}")

        elif line == "quit":
            sys.exit(0)

        # Unknown commands are silently ignored (UCI spec allows this)


def parse_position(line: str) -> chess.Board:
    """
    Parse a 'position' command and return the resulting board.
    Handles both 'startpos' and 'fen <fen_string>' variants.
    """
    board = chess.Board()
    tokens = line.split()

    if "startpos" in tokens:
        move_start = tokens.index("startpos") + 1
    elif "fen" in tokens:
        fen_start = tokens.index("fen") + 1
        # FEN is 6 space-separated fields
        if "moves" in tokens:
            fen_end = tokens.index("moves")
        else:
            fen_end = len(tokens)
        fen = " ".join(tokens[fen_start:fen_end])
        board = chess.Board(fen)
        move_start = fen_end
    else:
        return board

    # Apply moves if any
    if "moves" in tokens:
        move_start = tokens.index("moves") + 1
        for uci_move in tokens[move_start:]:
            board.push_uci(uci_move)

    return board


if __name__ == "__main__":
    uci_loop()