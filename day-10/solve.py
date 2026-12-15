
from itertools import product
grids = []

with open("1.in") as f:
    grid = []
    for line in f:
        line = line.strip()
        if not line:
            grids.append(grid.copy())
            grid = []
        
        else:
            grid.append(line)

    grids.append(grid.copy())


DIRS = (
    ( 0, 1),
    ( 0,-1),
    ( 1, 0),
    (-1, 0),
)

def solve_grid_1(grid):
    H = len(grid)
    W = len(grid[0])
    robots = []
    shelters = []

    for r, c in product(range(H), range(W)):
        item = grid[r][c]
        if item == "@":
            robots.append((r,c))
        elif item == "S":
            shelters.append((r,c))


    res = 0
    for robot in robots:
        steps_sh = {}
        costs = {p: -1 for p in product(range(H), range(W))}
        
        cur = robot
        Q = [cur]
        costs[cur] = 0

        while Q:
            cur = Q.pop()
            r, c = cur

            cost = costs[cur]

            for dr, dc in DIRS:
                nxt = (r+dr, c+dc)
                nxt_item = grid[nxt[0]][nxt[1]]
                if nxt_item == "#":
                    continue
                if costs[nxt] == -1:
                    costs[nxt] = cost+1
                    Q.append(nxt)

        for sh in shelters:
            if costs[sh] != -1:
                steps_sh[sh] = costs[sh]

        # todo: fix
        res += min(steps_sh.values())

    return res


part1 = 1
for grid in grids:
    part1 *= solve_grid_1(grid)

print("Part 1:", part1)


# ------------------------

def solve_grid_2(grid):
    H = len(grid)
    W = len(grid[0])
    robots = []
    shelters = []

    for r, c in product(range(H), range(W)):
        item = grid[r][c]
        if item == "@":
            robots.append((r,c))
        elif item == "S":
            shelters.append((r,c))


    visited = set() # ((pos_n, ...))
    cur = (tuple(p for p in robots), 0)
    Q = [cur]

    mxd = 0
    while Q:
        positions, depth = Q.pop(0)
        if depth > mxd:
            mxd = depth
            print(depth)
        
        if all(p in shelters for p in positions):
            return depth

        for dr, dc in DIRS:
            nxt = []
            for r, c in positions:
                n = (r+dr, c+dc)
                n_item = grid[n[0]][n[1]]
                if n_item == "#":
                    n = (r, c)
                nxt.append(n)

            nxt = tuple(nxt)
            next_state = (nxt, depth+1)
            if nxt not in visited:
                visited.add(nxt)
                Q.append(next_state)


    return res


part2 = 1
for i, grid in enumerate(grids):
    if i != 1:
        continue
    r = solve_grid_2(grid)
    print(i, "=>", r)
    part2 *= r

print("Part 2:", part2)
