a, k, n = map(int, input().split())

check = False
i = k
while i <= n:
    if i > a:
        print(i - a, end = ' ')
        check = True
    i += k

if not check:
    print(-1)