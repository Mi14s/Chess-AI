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

You always see the board from your own side. In the `_white` files the bot is White, so you're Black and the board looks like this:

```
  +---+---+---+---+---+---+---+---+
1 | ♖ | ♘ | ♗ | ♔ | ♕ | ♗ | ♘ | ♖ |
  +---+---+---+---+---+---+---+---+
2 | ♙ | ♙ | ♙ | ♙ | ♙ | ♙ | ♙ | ♙ |
  +---+---+---+---+---+---+---+---+
3 |   |   |   |   |   |   |   |   |
  +---+---+---+---+---+---+---+---+
4 |   |   |   |   |   |   |   |   |
  +---+---+---+---+---+---+---+---+
5 |   |   |   |   |   |   |   |   |
  +---+---+---+---+---+---+---+---+
6 |   |   |   |   |   |   |   |   |
  +---+---+---+---+---+---+---+---+
7 | ♟︎ | ♟︎ | ♟︎ | ♟︎ | ♟︎ | ♟︎ | ♟︎ | ♟︎ |
  +---+---+---+---+---+---+---+---+
8 | ♜ | ♞ | ♝ | ♚ | ♛ | ♝ |
