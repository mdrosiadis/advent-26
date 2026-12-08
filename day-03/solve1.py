grid = []

with open("1.in") as f:
    for line in f:
        line = line.strip()
        grid.append(line)


H = len(grid)
W = len(grid[0])

rows: list[list] = []

for line in grid:
    idxs = []
    for i, c in enumerate(line):
        if c == "#":
            idxs.append(i)

    rows.append(idxs)


res_sq = 0
res_diag = 0

def has(r, c):
    return grid[r][c] == '#'


for r in range(H):
    row = rows[r]

    # axis aligned
    for L in range(len(row)):
        for R in range(L+1, len(row)):
            side = row[R] - row[L]
            r2 = r + side
            if r2 >= H:
                break

            if has(r2, row[L]) and has(r2, row[R]):
                res_sq += 1


    # diagonals
    for L in range(len(row)):
        x1 = row[L]
        for r2 in range(r+1, H):
            row2 = rows[r2]
            yoff = r2 - r
            for x2 in row2:
                if x2 >= x1:
                    break

                xoff = x1 - x2

                p3c = x1+yoff
                p3r = r + xoff

                if p3c >= W or p3r >= H:
                    continue

                p4c = x2 + yoff 
                p4r = r2 + xoff

                if p4c >= W or p4r >= H:
                    continue

                if has(p3r, p3c) and has(p4r, p4c):
                    res_diag += 1


total = res_sq + res_diag
print("Squares axis aligned:",res_sq)
print("Squares diagonal:", res_diag)
print("Squares total:", total)

