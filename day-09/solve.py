from itertools import product

grid = []

with open("1.in") as f:
    for line in f:
        line = line.strip()
        grid.append(list(line))

H = len(grid)
W = len(grid[0])

dirs = "trbl"
# neighs = [top, right, bottom, left]
top = 0
right = 1
bottom = 2
left = 3

def get_neigs(r, c):
    neighs = ["#"]*4
    if r-1 >= 0:
        neighs[top] = grid[r-1][c]

    if c+1 < W:
        neighs[right] = grid[r][c+1]

    if r+1 < H:
        neighs[bottom] = grid[r+1][c]
    
    if c-1 >= 0:
        neighs[left] = grid[r][c-1]

    return neighs


def remove_all(syms, keys):
    for k in keys:
        if k in syms:
            syms.remove(k)


    return syms


def print_grid(grid):
    for row in grid:
        print("".join(row))


syms = "|-F7LJ"
cost = [2, 3, 5, 7, 11, 13]

added = []
valids = {}


def valid_syms_for_pos(pos, update=True):
    r, c = pos
    neighs = get_neigs(r, c)

    if pos not in valids:
        forced = set(list(syms))
    else:
        forced = valids[pos]

    no = ""

    if neighs[top] in "#-LJ":
        no += "|LJ"
    elif neighs[top] != ".":
        forced.intersection_update(set(list("|LJ")))


    if neighs[bottom] in "#-F7":
        no += "|F7"
    elif neighs[bottom] != ".":
        forced.intersection_update(set(list("|F7")))

    if neighs[right] in "#|FL":
        no += "-FL"
    elif neighs[right] != ".":
        forced.intersection_update(set(list("-FL")))

    if neighs[left] in "#|7J":
        no += "-7J"
    elif neighs[left] != ".":
        forced.intersection_update(set(list("-7J")))

    no = set(no)
    if update:
        valids[pos] = forced-no

    return list(forced-no)


def fill_forced():
    while True:
        count = 0

        for r, c in product(range(H), range(W)):
            item = grid[r][c]
            if item != ".":
                continue
            my_syms = valid_syms_for_pos((r, c))

            if len(my_syms) == 1:
                count += 1
                selected = my_syms[0]
                added.append(((r, c), selected))
                grid[r][c] = selected

        if count == 0:
            break


fill_forced()
print_grid(grid)


def compute_score():
    total = 0
    for r, c in product(range(H), range(W)):
        item = grid[r][c]

        if item in ".#":
            continue

        score = cost[syms.index(item)]
        factor = 1 + r + c*1000

        total += score * factor

    return total


print()
print("Part 1", compute_score())

# find top-left placed start
start = (-1, -1)
for r, c in product(range(H), range(W)):
    item = grid[r][c]

    if item not in ".#":
        start = (r, c)
        break



syms = "|-F7LJ"
DIRS = [
    (bottom, top),
    (right, left),
    (right, bottom),
    (bottom, left),
    (right, top),
    (left, top),
]

def syms_for_dir(dir):
    r = []
    for i in range(len(syms)):
        if dir in DIRS[i]:
            r.append(syms[i])

    return r

def dir_from_offset(off):
    if off == (1, 0):
        return bottom
    elif off == (-1, 0):
        return top
    elif off == (0, 1):
        return right
    else:
        return left

def syms_for_offset(off):
    return syms_for_dir(dir_from_offset(off))


def get_dirs(s):
    return list(DIRS[syms.index(s)])

def is_valid(p):
    return p[0] >= 0 and p[0] < H and p[1] >= 0 and p[1] < W

def apply_dir(p, dir):
    if dir == top:
        return (p[0]-1, p[1])
    elif dir == bottom:
        return (p[0]+1, p[1])
    elif dir == right:
        return (p[0], p[1]+1)
    else:
        return (p[0], p[1]-1)


def opposite(d):
    return (d+2)%4


def all_filled():
    for row in grid:
        if "." in row:
            return False

    return True


S = [
    # checkpoint: [(r, c), frm, remaining]
]
start_item = grid[start[0]][start[1]]
start_dirs = get_dirs(start_item)
prev_dir = opposite(start_dirs[1])
cursor = start



while not all_filled():
    # find conected regions 
    visited = {(r, c): False for r, c in product(range(H), range(W))}

    regions = [
        # [[terminal1, terminal2], [next1, next2], [positions]]
    ]
    for start in product(range(H), range(W)):
        item = grid[start[0]][start[1]]
        if item in "#.":
            continue

        if visited[start]:
            continue


        visited[start] = True
        region = []
        terminals = []
        nexts = []
        positions = [start]
        # walk both ways and find terminals
        dirs = get_dirs(item)
        for dir in dirs:
            cursor = start

            # find next
            while True:
                new_cursor = apply_dir(cursor, dir)
                nr, nc = new_cursor
                new_item = grid[nr][nc]

                if new_item == ".":
                    break

                visited[new_cursor] = True
                positions.append(new_cursor)
                new_dirs = get_dirs(new_item)
                new_dirs.remove(opposite(dir))
                dir = new_dirs[0]
                visited[new_cursor]
                cursor = new_cursor

            terminals.append(cursor)
            nexts.append(new_cursor)

        regions.append([terminals, nexts, positions])

    pos_region = {}
    for i, region in enumerate(regions):
        for pos in region[2]:
            pos_region[pos] = i

    from pprint import pprint

    print("Regions:", len(regions))

    def print_grid_colored(grid):
        colors = [31, 32, 33, 34, 35]
        for r, row in enumerate(grid):
            for c, item in enumerate(row):
                term = False
                if item in ".#":
                    cid = 39
                else:
                    reg_i = pos_region[(r, c)]
                    if (r, c) in regions[reg_i][0]:
                        term = True
                    cid = colors[reg_i % len(colors)]

                print(f"\033[{cid}m", end="")
                if term:
                    print("\033[1m", end="")
                print(item, end="")
                print("\033[0m", end="")
                print("\033[39m", end="")
                print("\033[49m", end="")
            print()

    print_grid_colored(grid)

    def dist(a, b):
        return abs(a[0]-b[0]) + abs(a[1] - b[1])

    # find regions with adjacent terminals
    for region in regions:
        terms, nexts, pp = region
        # if len(terms) == 2 and dist(*terms) in (1, 2, 3):
        #     print(terms)

        if dist(*nexts) == 1:
            a, b = nexts

            off1 = (b[0]-a[0], b[1]-a[1])
            d1 = dir_from_offset(off1)
            banned_a = syms_for_dir(d1)

            valids[a] -= set(banned_a)
            if len(valids[a]) == 1:
                symbol = list(valids[a])[0]
                grid[a[0]][a[1]] = symbol
                print(a, "->", symbol)

            d2 = opposite(d1)
            banned_b = syms_for_dir(d2)

            valids[b] -= set(banned_b)
            if len(valids[b]) == 1:
                symbol = list(valids[b])[0]
                grid[b[0]][b[1]] = symbol
                print(b, "->", symbol)
            
    print()
    fill_forced()
    # input("Next...")



print_grid(grid)
print()
print("Part 2", compute_score())


if False:
    while True:
        # print_grid(grid)
        while True:
            item = grid[cursor[0]][cursor[1]]
            # print(cursor, item)

            if item == "." or (cursor == start and len(S) > 0):
                break

            dirs = get_dirs(item)
            dirs.remove(opposite(prev_dir))

            cursor = apply_dir(cursor, dirs[0])
            prev_dir = dirs[0]


        if cursor == start:
            if all_filled():
                break
            else:
                cursor, prev_dir, valid_syms = S.pop()
        else:
            valid_syms = valid_syms_for_pos(cursor)

        while len(valid_syms) == 0:
            r, c = cursor
            if grid[r][c] != ".":
                push_cant(cursor, grid[r][c])
            grid[r][c] = "."
            cursor, prev_dir, valid_syms = S.pop()

        print(len(S))
        nxt = valid_syms[0]
        S.append([cursor, prev_dir, valid_syms[1:]])

        r, c = cursor
        grid[r][c] = valid_syms[0]


    print()
    print_grid(grid)
    print()
    # print("Part 2", compute_score())
