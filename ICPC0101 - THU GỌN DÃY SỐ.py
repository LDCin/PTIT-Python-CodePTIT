n = int(input())

a = list(map(int, input().split()))

while True:
    ok = False
    i = 0
    while i < len(a) - 1:
        if (a[i] + a[i + 1]) % 2 == 0:
            ok = True
            a.pop(i + 1)
            a.pop(i)
        else:
            i += 1
    if not ok:
        break

print(len(a))