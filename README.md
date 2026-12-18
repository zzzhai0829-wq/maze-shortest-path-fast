# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?ref=rp2gabr7)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/zzzhai0829-wq/maze-shortest-path-fast/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?ref=rp2gabr7)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/zzzhai0829-wq/maze-shortest-path-fast/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?ref=rp2gabr7)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?ref=rp2gabr7): for each maze in the input file, the number of moves in a shortest path from `S` to `E`, or `-1` when `E` cannot be reached.

## How it works

Bidirectional breadth-first search, one level at a time, always expanding the smaller frontier — so open grids are crossed from both ends at once, and a start shut in a tiny pocket fails fast without flooding the rest of the grid. The maze stays as raw bytes in a `bytearray`: rows keep their trailing newline (a wall byte) and a wall row is padded above and below, so the four neighbours of a cell are `v-stride`, `v+stride`, `v-1`, `v+1` with no bounds checks and no wrap-around. Open cells (`.`, `S`, `E`) are the only bytes above 35 (`#`); visited cells are overwritten in place with mark 1 (from `S`) or 2 (from `E`), so one byte comparison tells open from wall/visited and a second spots the two searches meeting. First touch is exact: before a level is expanded no meeting has been seen, which forces the true distance above `da+db`, and a meeting found while expanding that level gives a path of `da+db+1` moves.

## Run

`python3 -P -s main.py` — reads the one file in `/input` (or `$MAKEFUN_INPUT_DIR`), holding one or more mazes separated by a blank line, and writes one answer line per maze to the matching `.out` file in `/output` (or `$MAKEFUN_OUTPUT_DIR`).
