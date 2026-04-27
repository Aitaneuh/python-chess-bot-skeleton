"""
engine.py — Your bot's brain
==============================
THIS is the file you should edit.

The only function that matters is `pick_move(board)`.
It receives the current board state and must return a legal move.

The default implementation plays a random legal move.
Replace the logic inside `pick_move` with whatever strategy you want!
"""

import random
import chess

# ── Identity ──────────────────────────────────────────────────────────────────
# Change these to your own name/bot name!
ENGINE_NAME = "MyChessBot"
ENGINE_AUTHOR = "Your Name"


# ── Entry point (don't rename this function) ──────────────────────────────────
def pick_move(board: chess.Board) -> chess.Move:
    """
    Given a chess board, return the move you want to play.

    Args:
        board: The current game state. See the python-chess docs for everything
               you can do with it: https://python-chess.readthedocs.io/

    Returns:
        A legal chess.Move. Returning an illegal move will crash the engine.

    Useful board attributes:
        board.legal_moves          → all legal moves in this position
        board.turn                 → chess.WHITE or chess.BLACK
        board.is_checkmate()       → True if current side is in checkmate
        board.is_check()           → True if current side is in check
        board.piece_at(square)     → piece on a given square (or None)
        board.push(move)           → apply a move (modifies board in place!)
        board.pop()                → undo the last move
        board.copy()               → get a copy you can freely modify
    """

    # ── REPLACE THIS WITH YOUR OWN LOGIC ─────────────────────────────────────
    #
    # Ideas to try (roughly increasing difficulty):
    #   1. Random move (current implementation — just to get started)
    #   2. Always capture if possible, else random
    #   3. Basic material evaluation + 1-ply search (pick the move that
    #      maximises your material after one move)
    #   4. Minimax with alpha-beta pruning
    #   5. Add positional evaluation (control center, king safety, etc.)
    #   6. Iterative deepening + move ordering
    #   7. Something completely unhinged (call an LLM? use a neural net?)
    #
    # ─────────────────────────────────────────────────────────────────────────

    return random.choice(list(board.legal_moves))


# ── Helper: material value of a piece type ───────────────────────────────────
# Feel free to use this in your evaluation function.
PIECE_VALUES = {
    chess.PAWN:   100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK:   500,
    chess.QUEEN:  900,
    chess.KING:   0,    # Kings aren't counted in material balance
}

def material_score(board: chess.Board) -> int:
    """
    Returns a score (in centipawns) from White's perspective.
    Positive = White is ahead, negative = Black is ahead.

    Useful as a starting point for an evaluation function.
    """
    score = 0
    for piece_type, value in PIECE_VALUES.items():
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value
    return score