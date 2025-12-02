t = int(input())

while t > 0:
    n = int(input())
    ans = 0
    if n % 2 == 0:
        for i in range(2, n + 1, 2):
            ans += 1 / i
    else:
        for i in range(1, n + 1, 2):
            ans += 1 / i
    print("%.6f" % ans)
    t -= 1