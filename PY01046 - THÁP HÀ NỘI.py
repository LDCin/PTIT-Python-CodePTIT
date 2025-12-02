def HN_tower(n, st, ed, aux):
    if n == 0:
        return
    HN_tower(n - 1, st, aux, ed)
    print(f"{st} -> {ed}")
    HN_tower(n - 1, aux, ed, st)

n = int(input())
HN_tower(n, 'A', 'C', 'B')
