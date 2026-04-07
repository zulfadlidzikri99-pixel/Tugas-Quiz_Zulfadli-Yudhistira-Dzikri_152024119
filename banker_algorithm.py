def is_safe(avail, max_need, alloc):
    n = len(max_need)
    need = [[max_need[i][j] - alloc[i][j] for j in range(len(avail))] for i in range(n)]

    finish = [False] * n
    work = avail[:]
    safe_seq = []

    for _ in range(n):
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(len(avail))):
                work = [work[j] + alloc[i][j] for j in range(len(avail))]
                finish[i] = True
                safe_seq.append(i)

    return all(finish), safe_seq

avail = [1, 1, 9]

max_need = [
    [1, 1, 9],
    [1, 1, 1]
]

alloc = [
    [0, 1, 1],
    [1, 0, 1]
]

aman, urutan = is_safe(avail, max_need, alloc)

print("Aman:", aman)
print("Urutan proses:", urutan)