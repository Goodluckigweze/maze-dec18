import os
import sys

WALL = 35  # '#'


def shortest(rows):
    width = len(rows[0]) + 1  # one wall column joins each row to the next
    # Wall padding above and below makes every neighbour index safe, and
    # the joining wall stops left/right moves wrapping between rows.
    grid = bytearray(b"#" * width + b"#".join(rows) + b"#" * (width + 1))
    start = grid.index(83)  # 'S'
    target = grid.index(69)  # 'E'
    grid[start] = 0
    grid[target] = 1
    front_s = [start]
    front_e = [target]
    dist_s = 0
    dist_e = 0
    w = width
    # Bidirectional BFS, expanding one whole level at a time and alternating
    # sides. A neighbour carrying the other side's mark sits in that side's
    # latest frontier, so the meeting distance is dist_s + dist_e exactly.
    while front_s and front_e:
        dist_s += 1
        nxt = []
        append = nxt.append
        for pos in front_s:
            nb = pos - 1
            cell = grid[nb]
            if cell == 1:
                return dist_s + dist_e
            if cell != WALL and cell != 0:
                grid[nb] = 0
                append(nb)
            nb = pos + 1
            cell = grid[nb]
            if cell == 1:
                return dist_s + dist_e
            if cell != WALL and cell != 0:
                grid[nb] = 0
                append(nb)
            nb = pos - w
            cell = grid[nb]
            if cell == 1:
                return dist_s + dist_e
            if cell != WALL and cell != 0:
                grid[nb] = 0
                append(nb)
            nb = pos + w
            cell = grid[nb]
            if cell == 1:
                return dist_s + dist_e
            if cell != WALL and cell != 0:
                grid[nb] = 0
                append(nb)
        front_s = nxt
        if not front_s:
            break
        dist_e += 1
        nxt = []
        append = nxt.append
        for pos in front_e:
            nb = pos - 1
            cell = grid[nb]
            if cell == 0:
                return dist_s + dist_e
            if cell != WALL and cell != 1:
                grid[nb] = 1
                append(nb)
            nb = pos + 1
            cell = grid[nb]
            if cell == 0:
                return dist_s + dist_e
            if cell != WALL and cell != 1:
                grid[nb] = 1
                append(nb)
            nb = pos - w
            cell = grid[nb]
            if cell == 0:
                return dist_s + dist_e
            if cell != WALL and cell != 1:
                grid[nb] = 1
                append(nb)
            nb = pos + w
            cell = grid[nb]
            if cell == 0:
                return dist_s + dist_e
            if cell != WALL and cell != 1:
                grid[nb] = 1
                append(nb)
        front_e = nxt
    return -1


def solve(data):
    if data.endswith(b"\n"):
        data = data[:-1]
    if not data:
        return ""
    out = []
    for chunk in data.split(b"\n\n"):
        out.append(str(shortest(chunk.split(b"\n"))))
    return "\n".join(out) + "\n"


def main():
    try:
        name = os.listdir("/input")[0]
    except (FileNotFoundError, IndexError):
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as f:
        result = solve(f.read())
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write(result)


main()
