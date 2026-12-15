from pprint import pprint

class Dependency:

    def __init__(self, nodes):
        self.solved = False
        self.nodes = nodes


class Offset(Dependency):

    def __init__(self, nodes, offset):
        super().__init__(nodes)
        self.offset = offset # 0 -> 1

class Between(Dependency):

    def __init__(self, nodes):
        super().__init__(nodes)


nodes = {}

with open("1.in") as f:
    lines = [line.strip() for line in f]


# reduce duplicates
idgen = 0

renames = {}
passes = 0

REDUCE = True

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


def translate_name(name):
    while name in renames:
        name = renames[name]

    return name


#
# pprint(renames)
print("Passes", passes)
print(len(lines))

positions = {}
# dependencies = {}
#
# def push_dependency(dep):
#     for node in dep.nodes:
#         if node not in dependencies:
#             dependencies[node] = []
#
#         dependencies[node].append(dep)


dependencies = []

def push_dependency(dep):
    dependencies.append(dep)



for line in lines:
    line = line.strip()
    node, _, *rest = line.split()

    
    if rest[0] == "at":
        pos = tuple(map(int, rest[1].split(",")))
        positions[node] = pos

    elif rest[0] == "between":
        # (a, m, b)
        nodes = (rest[1], node, rest[3])
        push_dependency(Between(nodes))

    else:
        off = tuple(map(int, rest[0].split(",")))
        from_node = rest[2]
        push_dependency(Offset((from_node, node), off))



# Q = []
# for node, pos in positions.items():
#     dependents = dependencies[node]
#
#     for dep in dependents:
#         nodes = dep.nodes
        

print("Pos before", len(positions))
# ---- 
while True:
    count = 0
    for dep in dependencies:
        if dep.solved:
            continue

        # count nodes
        unsolved_nodes = [node for node in dep.nodes if node not in positions]
        if len(unsolved_nodes) != 1:
            continue

        count += 1

        unsolved = unsolved_nodes[0]
        unsolved_index = dep.nodes.index(unsolved)

        dep.solved = True

        if isinstance(dep, Offset):
            if unsolved_index == 1:
                # forward
                off = dep.offset
                st_pos = positions[dep.nodes[0]]
                new_pos = (st_pos[0]+off[0], st_pos[1]+off[1])
                positions[unsolved] = new_pos
            
            elif unsolved_index == 0:
                # backward
                off = dep.offset
                off = dep.offset
                st_pos = positions[dep.nodes[1]]
                new_pos = (st_pos[0]-off[0], st_pos[1]-off[1])
                positions[unsolved] = new_pos
            
        elif isinstance(dep, Between):
            if unsolved_index == 1:
                # middle
                pa = positions[dep.nodes[0]]
                pb = positions[dep.nodes[2]]

                new_pos = ((pa[0]+pb[0])/2, (pa[1]+pb[1])/2)
                positions[unsolved] = new_pos

            elif unsolved_index == 0:
                pa = positions[dep.nodes[1]]
                pb = positions[dep.nodes[2]]

                new_pos = (2*pa[0]-pb[0], 2*pa[1]-pb[1])
                positions[unsolved] = new_pos

            elif unsolved_index == 2:
                pa = positions[dep.nodes[1]]
                pb = positions[dep.nodes[0]]

                new_pos = (2*pa[0]-pb[0], 2*pa[1]-pb[1])
                positions[unsolved] = new_pos



    print(count)
    
    if count == 0:
        break

# print("data", len(ndata), len(set(ndata)))
# pprint(ndata)

print("Pos after", len(positions))
# ---- 

shovel = "SHOVEL"

print("Part 1:", "{},{}".format(*positions[shovel]))


for dep in dependencies:
    print(dep)
    for n in dep.nodes:
        print("\t", n, positions.get(n, None))


X = translate_name("X")
print("Part 2:", "{},{}".format(*positions[X].pos))

# LINEAR ALGEBRA

#
#
# while nodes[X].pos is None:
#     visited = {node: False for node in nodes}
#     solve(X)
# print("Part 2:", "{},{}".format(*nodes[X].pos))
