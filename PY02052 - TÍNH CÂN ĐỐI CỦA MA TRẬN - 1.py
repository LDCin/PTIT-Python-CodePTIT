n = int(input())

a = [list(map(int, input().split())) for _ in range(n)]

t = 0
d = 0
for i in range(n):
    for j in range(n):
        if j > i:
            t += a[i][j]
        elif j < i:
            d += a[i][j]

k = int(input())
if t - d <= k:
    print("YES")
else:
    print("NO")
print(abs(t - d))