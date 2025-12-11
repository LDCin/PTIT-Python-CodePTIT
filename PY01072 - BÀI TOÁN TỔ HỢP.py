def Try(i, start):
    if i == k:
        for j in ans:
            print(j, end = ' ')
        print()
        return
    for j in range(start, len(a) - k + i + 1):
        ans[i] = a[j]
        Try(i + 1, j + 1)

n, k = map(int, input().split())
tmp = list(map(int, input().split()))

a = sorted(set(tmp))

ans = [0] * k

Try(0, 0)