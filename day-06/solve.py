
edges = {}

with open("1.in") as f:
    for line in f:
        line = line.strip()
        src, others = line.split("-")
        src = int(src)

        neighs = list(map(int, others.split(",")))

        if src not in edges:
            edges[src] = list()

        for n in neighs:
            if n not in edges[src]:
                edges[src].append(n)

            if n not in edges:
                edges[n] = list()

            if src not in edges[n]:
                edges[n].append(src)



corners = [n for n in edges if len(edges[n]) == 2]

E = round(len(edges) ** 0.5)

distances = {n: list() for n in edges}

def bfs(start):
    visited = {n: False for n in edges}
    distances = {n: 0 for n in edges}
    distances[start] = 0
    Q = [(start, 0)]

    while Q:
        cur, dist = Q.pop(0)

        visited[cur] = True

        for neigh in edges[cur]:
            if not visited[neigh]:
                visited[neigh] = True
                distances[neigh] = dist+1
                Q.append((neigh, dist+1))



    return distances


distances = [bfs(start) for start in corners]
center = -1

for n in edges:
    all_eq = True
    for dlist in distances:
        if dlist[n] != distances[0][n]:
            all_eq = 0
            break

    if all_eq:
        center = n
        break

print("Part 1:", center)
        
pos = [
    (47,30),
    (29,59),
    (56,35),
]

# print(corners)
bc = bfs(corners[0])
bc2 = bfs(corners[2])
corn_d = [bc[c] for c in corners]
# print(corn_d)
cd1 = [bc[1], bc[2]]
cd2 = [bc2[1], bc2[2]]

c1 = ()
c2 = ()
for x in range(-100, 100):
    for y in range(-100, 100):
        d11 = abs(x-pos[0][0]) + abs(y-pos[0][1])
        d12 = abs(x-pos[1][0]) + abs(y-pos[1][1])

        c2x = x + E-1
        c2y = y # + E-1

        d21 = abs(c2x-pos[0][0]) + abs(c2y-pos[0][1])
        d22 = abs(c2x-pos[1][0]) + abs(c2y-pos[1][1])

        if [d11, d12] == cd1 and [d21, d22] == cd2:
            c1 = (x, y)
            c2 = (c2x, c2y)
            # print("Corners: 0", (x, y))
            # print("Corners: 3", (c2x, c2y))
        
        c2x = x # + E-1
        c2y = y + E-1

        d21 = abs(c2x-pos[0][0]) + abs(c2y-pos[0][1])
        d22 = abs(c2x-pos[1][0]) + abs(c2y-pos[1][1])

        if [d11, d12] == cd1 and [d21, d22] == cd2:
            c1 = (x, y)
            c2 = (c2x, c2y)
            # print("Corners: 0", (x, y))
            # print("Corners: 3", (c2x, c2y))

# bs = [bfs(1), bfs(2), bfs(3)]

dc1 = bc[2026]
dc2 = bc2[2026]

# x + y = dc1
# E-1 - x + y = dc2 
#
#  x + y = dc1
# -x + y = dc2 - E+1 
#
#  2y = dc1 + dc2 - E+1 => y = (dc1 + dc2 - E+1) / 2
#
#  x = dc1 - y

y = (dc1 + dc2 - E+1) // 2
x = dc1 - y

x += c1[0]
y += c1[1]
        
# b2026 = bfs(2026)
# target_dists = [b2026[1], b2026[2], b2026[3]]
# print(target_dists)
#
# dists = [abs(x-px) + abs(y-py) for px, py in pos]
# print(dists)
print(f"Part2: {x},{y}")

# b2026 = bfs(2026)
#
# target_dists = [b2026[1], b2026[2], b2026[3]]
# minx = min(pos[i][0]-target_dists[i] for i in range(len(pos)))
# maxx = max(pos[i][0]+target_dists[i] for i in range(len(pos)))
#
# miny = min(pos[i][1]-target_dists[i] for i in range(len(pos)))
# maxy = max(pos[i][1]+target_dists[i] for i in range(len(pos)))
#
# print(target_dists)
# print(f"x: ({minx}, {maxx})")
# print(f"y: ({miny}, {maxy})")
#
# for x in range(minx, maxx+1):
#     for y in range(miny, maxy+1):
#         dists = [abs(x-px) + abs(y-py) for px, py in pos]
#         if dists == target_dists:
#             print(dists)
#             print("Part 2:", (x, y))
#             break

# (xoff, yoff)
#
# (x, y) = (p1x + xoff, p1y + yoff)
#
# abs(xoff) + abs(yoff) = d1
# 29-47+xoff
#
# abs(x - 47) + abs(y - 30) = d1
# abs(x - 29) + abs(y - 59) = d2
#
# 29 <= x <= 47 ==>
#
#
# 27 - x + abs(y - 30) = d1  |
# x - 29 + abs(y - 59) = d2  |
#
# -2 + abs(y-30)
