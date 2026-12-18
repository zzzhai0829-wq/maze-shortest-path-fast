"""Fastest maze shortest-path solver.

Bidirectional breadth-first search, one level at a time, always expanding
the smaller frontier. The maze stays as raw bytes in a bytearray: rows keep
their trailing newline (a wall byte) and a wall row is padded above and
below, so the four neighbours of a cell are v-stride, v+stride, v-1, v+1
with no bounds checks and no wrap-around. Open cells ('.', 'S', 'E') are
the only bytes above 35 ('#'); visited cells are overwritten in place with
mark 1 (from S) or 2 (from E), so one byte comparison tells open from
wall/visited and a second spots the meeting of the two searches.

First touch is exact: before a level is expanded no meeting has been seen,
which forces the true distance above da+db, and a meeting found while
expanding that level gives a path of da+db+1 moves.

The smaller-frontier rule is what keeps the awkward cases cheap: when S or
E sits in a small sealed pocket, that side's frontier empties after a few
levels and the answer is -1, instead of flooding the other side's whole
open region first. On open grids the two searches meet in the middle, so
roughly half the cells are ever touched.
"""

import os


def solve(chunk):
    width = chunk.find(b"\n")
    if width < 0:
        width = len(chunk)
    stride = width + 1
    if chunk[-1] != 10:
        chunk += b"\n"
    pad = b"#" * stride
    grid = bytearray(pad + chunk + pad)
    start = grid.index(83)  # 'S'
    goal = grid.index(69)  # 'E'
    grid[start] = 1
    grid[goal] = 2
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    mark_a = 1
    mark_b = 2
    while front_a and front_b:
        if len(front_b) < len(front_a):
            front_a, front_b = front_b, front_a
            dist_a, dist_b = dist_b, dist_a
            mark_a, mark_b = mark_b, mark_a
        nxt = []
        append = nxt.append
        meet = dist_a + dist_b + 1
        for v in front_a:
            u = v - stride
            c = grid[u]
            if c > 35:
                grid[u] = mark_a
                append(u)
            elif c == mark_b:
                return meet
            u = v + stride
            c = grid[u]
            if c > 35:
                grid[u] = mark_a
                append(u)
            elif c == mark_b:
                return meet
            u = v - 1
            c = grid[u]
            if c > 35:
                grid[u] = mark_a
                append(u)
            elif c == mark_b:
                return meet
            u = v + 1
            c = grid[u]
            if c > 35:
                grid[u] = mark_a
                append(u)
            elif c == mark_b:
                return meet
        front_a = nxt
        dist_a += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(solve(chunk)) for chunk in data.split(b"\n\n") if chunk]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


main()
