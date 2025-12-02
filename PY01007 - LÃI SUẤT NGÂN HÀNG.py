t = int(input())

while t > 0:
    n, x, m = map(float, input().split())
    ans = 1
    while n * ((1 + x / 100) ** ans) < m:
        ans += 1
    print(ans)
    t -= 1