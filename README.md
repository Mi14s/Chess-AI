# ♟ Chess AI

A chess game for your terminal, written in Python. You play one side and a bot plays the other. The bot comes in different versions that each think in a different way, from "picks any move at random" to (planned) "looks ahead before it moves".

> **Work in progress.** It isn't finished yet. See [Status](#status) for what works and what doesn't.

## How the files work

Every version is its own file, and **the files don't use each other**. Each one is a complete game by itself, so you can run any one of them without the rest. Some code is repeated between files on purpose. It keeps each version easy to read from top to bottom and easy to compare with the others.

The file name tells you what you're getting:

```
v<level>_<how it thinks>_<which side the bot plays>.py
```

| File | Bot plays | How it thinks | Status |
|---|---|---|---|
| `v1_random_white.py` | White | Picks any move it can make, at random | In progress |
| `v1_random_black.py` | Black | Picks any move it can make, at random | Planned |
| `v2_greedy_white.py` | White | Goes for the best capture it can find | Planned |
| `v2_greedy_black.py` | Black | Goes for the best capture it can find | Planned |
| `v3_minimax_white.py` | White | Looks a few moves ahead | Planned |
| `v3_minimax_black.py` | Black | Looks a few moves ahead | Planned |

More levels will be added after these.

## Quick start

You need **Python 3**. There is nothing to install, because the only import is the built-in `random`.

1. Download or copy the folder.
2. Open a terminal inside it.
3. Run a version:

```
python v1_random_white.py
```

On Windows you can use `py v1_random_white.py` instead.

The pieces are drawn with Unicode chess symbols. If they show up as boxes or question marks, try Windows Terminal or a different terminal font.

## The board

You always see the board from your own side. In the `_white` files the bot is White, so you're Black and the board is drawn like this, with rank 1 at the top and the files running from h to a. It's shown here as a table so it lines up on GitHub. In the game it's drawn with a `+---+` grid.

| | h | g | f | e | d | c | b | a |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **1** | ♖ | ♘ | ♗ | ♔ | ♕ | ♗ | ♘ | ♖ |
| **2** | ♙ | ♙ | ♙ | ♙ | ♙ | ♙ | ♙ | ♙ |
| **3** | | | | | | | | |
| **4** | | | | | | | | |
| **5** | | | | | | | | |
| **6** | | | | | | | | |
| **7** | ♟︎ | ♟︎ | ♟︎ | ♟︎ | ♟︎ | ♟︎ | ♟︎ | ♟︎ |
| **8** | ♜ | ♞ | ♝ | ♚ | ♛ | ♝ | ♞ | ♜ |

Hollow symbols (♔ ♕ ♖ ♗ ♘ ♙) are White. Filled symbols (♚ ♛ ♜ ♝ ♞ ♟) are Black.

## Entering moves

Moves use standard chess notation, the same as in chess books and on chess websites.

| Move | Example |
|---|---|
| Pawn move | `e5` |
| Pawn capture | `exd5` |
| Piece move | `Nf6` |
| Piece capture | `Bxe5` |
| Two of your pieces can reach the square | `Rad1` or `R1d1` (add the file or rank of the one you mean) |
| Castling | `O-O` and `O-O-O` |

Piece letters: `K` king, `Q` queen, `R` rook, `B` bishop, `N` knight. A pawn has no letter. The `x`, `+` and `#` are optional, because the game ignores them.

## How the bots think

1. **Random** (v1): looks at every move it can make and picks one at random.
2. **Greedy** (v2, planned): prefers captures, and takes the most valuable piece it can.
3. **Minimax** (v3, planned): imagines its move, your reply, its next move and so on a few steps ahead, then picks the move that leads to the best result.
4. **Later ideas:** alpha-beta pruning, which gives the same answers as minimax but faster, so the bot can look further ahead.

## Status

**Works so far (`v1_random_white.py`)**
- Setting up and drawing the board
- The bot finds its possible moves for pawns, knights, bishops, rooks and queens, and writes them in standard notation, including the "Rad1" style when two pieces can reach the same square

**Still to do**
- [ ] The bot's chosen move actually appears on the board
- [ ] King moves for the bot
- [ ] Your moves for every piece (pawns work so far, rooks only partly)
- [ ] Rejecting illegal or mistyped moves
- [ ] Castling, pawn promotion and en passant
- [ ] Check and checkmate
- [ ] `v1_random_black.py`
- [ ] The v2 and v3 bots

## Made by

**Mi14s**
