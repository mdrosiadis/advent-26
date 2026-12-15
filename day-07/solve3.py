import numpy as np

# A = np.array([
#     #  A B  C  D  E  F  G  H  S
#     [ 1, 0, 0, 0, 0, 0, 0, 0, 0],
#     [-1, 1, 0, 0, 0, 0, 0, 0, 0],
#     [ 0, 0, 1,-1, 0, 0, 0, 0, 0],
#     [ 0, 0, 0, 0, 1, 0, 0, 0, 0],
#     [ 0, 0, 0, 0, 0, 0, 1,-1, 0],
#     [ 0, 0, 1, 0, 0, 1, 0, 0,-2],
#     [ 0, 0, 0, 0, 0, 1, 0, 0, 0],
#     [ 0, 1, 0,-2, 1, 0, 0, 0, 0],
# ])
A = np.array([
    #  A B  C  D  E  F   S
    [ 1, 0, 0, 0, 0, 0,  0],
    [-1, 1, 0, 0, 0, 0,  0],
    [ 0, 0, 1,-1, 0, 0,  0],
    [ 0, 0, 0, 0, 1, 0,  0],
    [ 0, 0, 1, 0, 0, 1, -2],
    [ 0, 0, 0, 0, 0, 1,  0],
    [ 0, 1, 0,-2, 1, 0,  0],
])

b = np.array([
    complex(10606, 13707),  # A
    complex(+17, -161),     # B
    complex(-91, +60),      # C
    complex(10379, 13888),  # D
    # complex(0, 0),          # E
    complex(0, 0),          # F
    complex(9960, 13817),   # G
    complex(0, 0),          # H
])

print(A.shape)
print(b.shape)
print(A)

print(np.linalg.matrix_rank(A))

vars = ["A", "B", "C", "D", "E", "F", "S",]
sol = np.linalg.solve(A, b)

print(A[:,0])
# print(sol)

for node, pos in zip(vars, sol):
    print(f"{node:10s}: ({int(pos.real)}, {int(pos.imag)})")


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






uniq_nodes = set()

equs = [
    # ({var: coeff}, b)
]

for line in lines:
    line = line.strip()
    node, _, *rest = line.split()

    uniq_nodes.add(node)
    
    if rest[0] == "at":
        pos = tuple(map(int, rest[1].split(",")))
        pos = complex(*pos)
        equs.append(({node: 1}, pos))
        # positions[node] = pos

    elif rest[0] == "between":
        # (a, m, b)
        a = rest[1]
        b = rest[3]
        uniq_nodes.add(a)
        uniq_nodes.add(b)
        equs.append(({a: 1, b: 1, node: -2}, 0))
        # push_dependency(Between(nodes))

    else:
        off = tuple(map(int, rest[0].split(",")))
        off = complex(*off)
        from_node = rest[2]
        uniq_nodes.add(from_node)
        equs.append(({node: -1, from_node: 1}, off))
        # push_dependency(Offset((from_node, node), off))

print("Variables:", len(uniq_nodes))
print("Equs:", len(equs))

vars = list(uniq_nodes)
var_idx = {var: i for i, var in enumerate(vars)}

A = np.zeros((len(equs), len(vars)))
b = np.zeros(len(vars), dtype=complex)
print(b.shape)

# build the matrices
for equ_i, equ in enumerate(equs):
    params, bias = equ
    for node, coeff in params.items():
        idx = var_idx[node]
        A[equ_i, idx] = coeff

    b[equ_i] = bias


rem_cols = []
for col_i in range(A.shape[1]):
    col = A[:, col_i]
    if np.count_nonzero(col) <= 1:
        rem_cols.append(col_i)


from pprint import pprint
rem_col_names = [vars[i] for i in rem_cols]
# pprint(rem_col_names)


print(len(rem_cols))
A2 = np.delete(A, rem_cols, 1)

print(A.shape)
print(A2.shape)

zero_rows = []
for row_i in range(A2.shape[0]):
    row = A2[row_i]
    zeros = np.count_nonzero(row==0)
    # print(row)
    # print(zeros)
    if zeros == A2.shape[1]:
        zero_rows.append(row_i)


print("Zero rows:", len(zero_rows))
print(np.linalg.matrix_rank(A2))
print(np.linalg.matrix_rank(A))

