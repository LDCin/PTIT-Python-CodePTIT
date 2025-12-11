t = int(input())

while t > 0:
    n = int(input())
    a = []
    b = []
    for i in range(n):
        x, y = map(float, input().split())
        a.append(x)
        b.append(y)
    dp = [1] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if a[i] < a[j] and b[i] > b[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    print(max(dp))
    t -= 1