import sys

t = int(sys.stdin.readline())

while t > 0:
    p = sys.stdin.readline()
    l = sys.stdin.readline()
    n = len(l) // 3
    while l[n] != ' ':
        n -= 1

    tmp = map(int, l[:n].strip().split())
    l = l[n:]
    x = y = z = -10**9
    for i in tmp:
        if i >= x:
            z = y
            y = x
            x = i
        elif i >= y:
            z = y
            y = i
        elif i > z:
            z = i

    n = len(l) // 2
    while l[n] != ' ':
        n -= 1
    tmp = map(int, l[:n].split())
    for i in tmp:
        if i >= x:
            z = y
            y = x
            x = i
        elif i >= y:
            z = y
            y = i
        elif i > z:
            z = i

    tmp = map(int, l[n:].split())
    for i in tmp:
        if i >= x:
            z = y
            y = x
            x = i
        elif i >= y:
            z = y
            y = i
        elif i > z:
            z = i

    print(x + y + z)

    t -= 1