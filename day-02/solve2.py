pat = "roygbv"
syms = {w: 0 for w in pat}

code = open("1.in").read().strip()
# code = "groovyyoyo"

for w in code:
    syms[w] += 1


pat2 = pat[1:] + pat[0]
res = 0
prev = 0

for step, w in reversed(list(enumerate(pat2, start=1))):
    c = syms[w]
    if c == 0:
        continue

    cur = pat.index(w)
    s = (cur-prev) % len(pat)
    if s == 0:
        s = len(pat)

    res += s
    prev = cur
    res += (c-1) * 6


print(res)
