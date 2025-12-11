while True:
    a = list(map(int, input().split()))

    if a == [0, 0, 0, 0]:
        break

    ans = 0
    while a.count(a[0]) != len(a):
        tmp = a[0]
        for i in range(0, len(a)):
            if i != 3:
                a[i] = abs(a[i] - a[i + 1])
            else:
                a[i] = abs(a[i] - tmp)
        ans += 1
    print(ans)