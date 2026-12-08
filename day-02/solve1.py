pat = "roygbv"

code = open("1.in").read().strip()

prev = 0
res = 0

for w in code:
    cur = pat.index(w)
    step = (cur-prev) % len(pat)
    if step == 0:
        step = len(pat)

    res += step
    prev = cur

print(res)
