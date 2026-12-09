
with open("1.in") as f:
    data = f.read()

buttons = [b.lstrip("[").rstrip("]") for b in data.split()]


def apply(num, btn):
    if btn.startswith("*"):
        op = int(btn[1:])
        return num * op

    elif btn.startswith("/"):
        op = int(btn[1:])
        return num // op

    elif btn == "oct":
        return int(oct(num)[2:])

    elif btn == "bksp":
        return num // 10

    elif "->" in btn:
        a, b = btn.split("->")
        return int(str(num).replace(a, b))

    else:
        op = int(btn)
        return num*10 + op


targets = {0}
Q = [(0, 0)]

while Q:
    num, depth = Q.pop(0)

    if depth >= 3:
        continue

    for btn in buttons:
        res = apply(num, btn)
        if res not in targets:
            targets.add(res)
            Q.append((res, depth+1))


print("Part 1:", sum(targets))

targets = {0}
Q = [(0, 0)]

while Q:
    num, depth = Q.pop(0)

    for btn in buttons:
        res = apply(num, btn)
        if res > 9999:
            res = num

        if res not in targets:
            targets.add(res)
            Q.append((res, depth+1))


print("Part 2:", sum(targets))
