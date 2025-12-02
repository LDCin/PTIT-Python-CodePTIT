t = int(input())

while t > 0:
    n, m = map(int, input().split())
    a = list(map(int, input().split()))

    pos_max = a.index(max(a))
    a.insert(pos_max, m)

    a.sort(key=lambda x: 0 if x < 0 else 1)

    print(*a)

    t -= 1