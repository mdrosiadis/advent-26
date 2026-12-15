from pprint import pprint

class Offset:
    __slots__ = ("offset", "from_node")

    def __init__(self, offset, from_node):
        self.offset = offset
        self.from_node = from_node

class Between:
    __slots__ = ("nodes")

    def __init__(self, nodes):
        self.nodes = nodes

class NodeData:
    __slots__ = ("pos", "offset", "between")

    def __init__(self, pos=None, offset=None, between=None):
        self.pos = pos
        self.offset = offset
        self.between = between

    # def __eq__(self, o):
    #     return hash(self) == hash(o)
    #
    # def __hash__(self):
    #     return hash(str(self.pos) + str(self.offset) + str(self.between))


nodes = {}

with open("1.in") as f:
    lines = [line.strip() for line in f]


# reduce duplicates
idgen = 0
c = 0
un = set()
at = 0
ndata = []

renames = {}
passes = 0

REDUCE = False

if REDUCE:
    while True:
        passes += 1
        u = {}
        print("Pass", passes)
        for line in lines:
            node, _, *rest = line.split()
            key = " ".join(rest)
            if key not in u:
                u[key] = []

            u[key].append(node)


        doubles = [lst for lst in u.values() if len(lst) >= 2]
        if len(doubles) == 0:
            break

        print("Doubles:", len(doubles))

        # generate ids
        for dble in doubles:
            new_id = f"NODE{idgen:06d}"
            idgen += 1
            for node in dble:
                renames[node] = new_id

        for i, line in enumerate(lines):
            toks = line.split()
            for j, tok in enumerate(toks):
                if tok in renames:
                    toks[j] = renames[tok]

            lines[i] = " ".join(toks)

        lines = list(set(lines))
        # pprint(lines)
#
# pprint(renames)
# print("Passes", passes)
# pprint(lines)

for line in lines:
    c += 1
    line = line.strip()
    node, _, *rest = line.split()

    
    if rest[0] == "at":
        pos = tuple(map(int, rest[1].split(",")))
        data = NodeData(pos=pos)
        if node not in nodes:
            nodes[node] = []
        nodes[node].append(data)

    elif rest[0] == "between":
        data = NodeData(between=Between((rest[1], rest[3])))
        if node not in nodes:
            nodes[node] = []
        nodes[node].append(data)

    else:
        off = tuple(map(int, rest[0].split(",")))
        from_node = rest[2]
        data = NodeData(offset=Offset(offset=off, from_node=from_node))
        nodes[node] = data

        if from_node not in nodes:
            nodes[from_node] = []
        other_data = NodeData(offset=Offset(offset=(-off[0], -off[1]), from_node=node))
        nodes[node].append(other_data)



# print("data", len(ndata), len(set(ndata)))
# pprint(ndata)


# print(len(u))
visited = {node: False for node in nodes}

def solve(node):
    if node not in visited or visited[node]:
        return

    visited[node] = True

    if nodes[node].pos is not None:
        return
    elif nodes[node].offset is not None:
        from_node = nodes[node].offset.from_node
        solve(from_node)
        # if from_node not in nodes:
        #     return
        offset = nodes[node].offset.offset
        other_pos = nodes[from_node].pos
        if other_pos is None:
            return

        nodes[node].pos = (other_pos[0] + offset[0], other_pos[1] + offset[1])


    elif nodes[node].between is not None:
        a, b = nodes[node].between.nodes
        solve(a)
        solve(b)

        pos_a = nodes[a].pos
        pos_b = nodes[b].pos

        # if pos_a or pos_b is None:
        #     return

        nodes[node].pos = ((pos_a[0]+pos_b[0])//2, (pos_a[1]+pos_b[1])//2)


shovel = "SHOVEL"
solve(shovel)
solve(shovel)
solve(shovel)
solve(shovel)

print("Part 1:", "{},{}".format(*nodes[shovel].pos))


X = "X"

while nodes[X].pos is None:
    visited = {node: False for node in nodes}
    solve(X)
print("Part 2:", "{},{}".format(*nodes[X].pos))
