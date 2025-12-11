t = int(input())

while t > 0:
    n = int(input())
    a = []
    while len(a) < n:
        x1, x2 = map(int, input().split())
        a.append((x1, x2))
    a.sort(key=lambda x: x[1])
    tmp = a[0]
    ans = 1
    for i in range(1, len(a)):
        if a[i][0] >= tmp[1]:
            ans += 1
            tmp = a[i]
    print(ans)
    t -= 1
