n = int(input())

a = [list(input().strip()) for _ in range(n)]
row = [0] * n
col = [0] * n
for i in range(n):
    for j in range(n):
        if a[i][j] == 'C':
            row[i] += 1
            col[j] += 1

ans = 0
for i in range(n):
    ans += (row[i] - 1) * row[i] // 2
for i in range(n):
    ans += (col[i] - 1) * col[i] // 2

print(ans)