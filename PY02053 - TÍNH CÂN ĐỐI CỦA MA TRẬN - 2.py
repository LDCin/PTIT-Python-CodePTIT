n = int(input())

a = [list(map(int, input().split())) for _ in range(n)]

k = int(input())

sum_up = 0
sum_down = 0

for i in range(n):
    for j in range(n):
        if j < n - i - 1:
            sum_up += a[i][j]
        elif j > n - i - 1:
            sum_down += a[i][j]

res = abs(sum_up - sum_down)

if res <= k:
    print("YES")
else:
    print("NO")

print(res)
