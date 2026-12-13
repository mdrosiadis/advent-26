from math import sqrt, ceil

add = 100000000000000
with open("1.in") as f:
    seed = f.readline().split()[-1].strip()
    start = int(f.readline().split()[-1].strip())
    length = int(f.readline().split()[-1].strip())


final = start+length
s = seed

# naive
if False:
    n = 0
    while len(s) < final:
        n += 1
        idx = n-1
        s += s[idx:idx+n][::-1]


    start_idx = start-1
    print(s[start_idx:start_idx+length])

#---
# sn = (n/2) * (2*a1 + (n-1) * d) ===> (a1 = 1, d=1) =>
# sn = (n/2) * (2 + n - 1) => sn = (n/2) * (n+1) = (n^2) /2 + n /2

# needed = final - len(seed)
# need sn >= needed => (n^2)/2 + n/2 - needed >= 0 =>
# n^2 + n - 2*needed >= 0  ==>
# D = 1 + 4 * 2 * needed => D = 1 + 8*needed
#
# largest root: n_1 = (-1 + sqrt(D))/ 2
#
# => n = ceil(n_1)
# final length is
# len_s = len(seed) + sn
# len_s = len(seed) + n^2 /2 + n /2

def n_for_pos(pos):
    needed = pos - len(seed)
    D = 1 + 8*needed
    n1 = (-1 + sqrt(D))/2
    n = ceil(n1)
    return n


def len_from_n(n):
    return int(len(seed) + n**2/2 + n/2)


# n = n_for_pos(final)
# len_s = len_from_n(n)

"""
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
     12 3  4   5    6     7      8       9        0        B1     E
          ^^^^^^^^^^^                                       vvvvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
     |   B.........
        .B.
  .B
"""

# B: index -> region 10+10 -> new index -> 3:2 -> index until index in seed

def solve(start, length):
    final = start+length
    result = ""
    for pos in range(start, final):
        # print("--------------")
        # print(pos)
        while pos > len(seed):
            n = n_for_pos(pos)
            ln = len_from_n(n)
            n_start = ln-n 
            off = pos-n_start
            # print(f"{n=} {ln=} {off=}")

            new_pos = n + (n-off)

            pos = new_pos

        result += seed[pos-1]

    return result


part1 = solve(start, length)
part2 = solve(start+add, length)

print("Part 1:", part1)
print("Part 2:", part2)
