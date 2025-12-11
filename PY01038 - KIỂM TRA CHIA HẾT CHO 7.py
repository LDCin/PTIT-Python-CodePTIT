t = int(input())

while t > 0:
    n = int(input())
    m = int(str(n)[::-1])
    tmp = n
    cnt = 1
    while tmp % 7 != 0 and cnt <= 1000:
        n = tmp
        m = int(str(n)[::-1])
        tmp = n + m
    if cnt > 1000:
        print(-1)
    else:
        print(tmp)
    t -= 1