barcodes = []

with open("1.in") as f:
    for line in f:
        barcodes.append(line.strip())


problem_2 = True
if problem_2:
    barcode = "".join(barcodes)
    barcodes = [barcode]


def solve(barcode):
    for pat_len in range(1, len(barcode)):
        pat = list(barcode[:pat_len])

        found = True
        for i in range(len(barcode)):
            bc = barcode[i]
            pat_pos = i % pat_len
            if pat[pat_pos] == bc or bc == "?":
                continue
            elif pat[pat_pos] == "?":
                pat[pat_pos] = bc
            else:
                found = False

        if found:
            return len(pat)

    return len(barcode)


s = 0        
for bc in barcodes:
    s += solve(bc)


print(s)
