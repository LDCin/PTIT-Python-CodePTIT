n, m = map(int, input().split())

def check(n, min, max):
    return n == max - min

a = [list(map(int, input().split())) for _ in range(n)]
pos = {}
ans = -1

mi = min(min(row) for row in a)
ma = max(max(row) for row in a)

for i in range(n):
    for j in range(m):
        if check(a[i][j], mi, ma):
            if a[i][j] > ans:
                ans = a[i][j]
            if a[i][j] not in pos:
                pos[a[i][j]] = []
            pos[a[i][j]].append(f"Vi tri [{i}][{j}]")

if ans != -1:
    print(ans)
    for i in pos[ans]:
        print(i)
else:
    print("NOT FOUND")