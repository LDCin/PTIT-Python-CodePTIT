t = int(input())

while t > 0:
    n = int(input())
    a = list(map(int, input().split()))

    l = min(a)
    r = max(a)

    ans = 0
    for i in range(l, r):
        if i not in a:
            ans += 1
    print(ans)

    t -= 1