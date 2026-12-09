"""64 Maze Blitz: fastest exact solver.

Reads the batch of mazes from /input/<id>.in and writes one answer per
maze to /output/<id>.out: the fewest steps from 'S' to 'E', or -1 when
'E' cannot be reached.

Method: breadth-first search per maze over a flat grid padded with walls,
layer by layer.  Only the current frontier and a seen bytearray are kept:
no distance array, no (row, column) pairs, no sets or dicts in the hot
loop, so each cell is touched at most once.
"""

import os

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def validate_maze(nrows: int, ncols: int) -> None:
    """Reject mazes outside the brief's bounds instead of solving garbage."""
    if not 2 <= nrows <= 120:
        raise ValueError(f"rows out of bounds: {nrows}")
    if not 2 <= ncols <= 120:
        raise ValueError(f"columns out of bounds: {ncols}")


def pad_grid(rows, ncols):
    """Flat grid padded with one wall ring, so neighbours never wrap."""
    width = ncols + 2
    wall_row = b"#" * width
    grid = bytearray(wall_row)
    for row in rows:
        grid += b"#"
        grid += row
        grid += b"#"
    grid += wall_row
    return grid, width


def solve_maze(rows, nrows, ncols):
    """Fewest steps from 'S' to 'E' in one maze, or -1."""
    validate_maze(nrows, ncols)
    grid, width = pad_grid(rows, ncols)

    start = grid.index(START)
    exit_ = grid.index(EXIT)
    if grid.count(START) != 1 or grid.count(EXIT) != 1:
        raise ValueError("each maze needs exactly one S and one E")

    seen = bytearray(len(grid))
    seen[start] = 1
    frontier = [start]
    steps = 0
    while frontier:
        steps += 1
        nxt = []
        append = nxt.append
        for u in frontier:
            for v in (u - 1, u + 1, u - width, u + width):
                if seen[v] or grid[v] == WALL:
                    continue
                if v == exit_:
                    return steps
                seen[v] = 1
                append(v)
        frontier = nxt
    return -1


def solve() -> None:
    in_dir = "/input"
    out_dir = "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    in_name = names[0]
    case_id = in_name[:-3]
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()

    tokens = data.split()
    t = int(tokens[0])
    idx = 1
    answers = []
    for _ in range(t):
        nrows = int(tokens[idx])
        ncols = int(tokens[idx + 1])
        idx += 2
        rows = tokens[idx:idx + nrows]
        idx += nrows
        answers.append(solve_maze(rows, nrows, ncols))

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "w") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    solve()
