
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
    neighs = [None, None, None, None]
    if r-1 >= 0:
        neighs[top] = grid[r-1][c]
    else:
        neighs[top] = "#"

    if c+1 < W:
        neighs[right] = grid[r][c+1]
    else:
        neighs[right] = "#"

    if r+1 < H:
        neighs[bottom] = grid[r+1][c]
    else:
        neighs[bottom] = "#"
    
    if c-1 >= 0:
        neighs[left] = grid[r][c-1]
    else:
        neighs[left] = "#"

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


while True:
    count = 0

    for r in range(H):
        for c in range(W):
            item = grid[r][c]
            if item != ".":
                continue

            # my_syms = list(syms)
            neighs = get_neigs(r, c)

            forced = set(list(syms))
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

            # if len(forced) == 0:
            #   forced = syms
            # add more
            no = set(no)
            #forced = set(forced)

            my_syms = list(forced-no)

            if len(my_syms) == 1:
                count += 1
                selected = my_syms[0]
                added.append(((r, c), selected))
                grid[r][c] = selected

    if count == 0:
        break
    # print("added", count)

print_grid(grid)

total = 0
for r in range(H):
    for c in range(W):
        item = grid[r][c]

        if item in ".#":
            continue

        score = cost[syms.index(item)]
        factor = 1 + r + c*1000

        total += score * factor

print("Part 1", total)


