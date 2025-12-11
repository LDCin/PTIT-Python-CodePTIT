n = int(input())

a = [[''] * n for _ in range(n)]

for i in range(n):
    s = input()
    for j in range(n):
        a[i][j] = s[j]

col = [0] * n
row = [0] * n

for i in range(n):
    for j in range(n):
        if a[i][j] == 'C':
            col[j] += 1
            row[i] += 1

ans = 0

for i in row:
    ans += (i - 1) * i / 2

for i in col:
    ans += (i - 1) * i / 2

print(int(ans))