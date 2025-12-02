t = int(input())

while t > 0:
    p, q = input().split()
    x = input().split()
    if len(x) == 1:
        x1 = x[0]
        x2 = input()
    else:
        x1, x2 = x

    x1 = x1.replace(p, q)
    x2 = x2.replace(p, q)
    sum1 = int(x1) + int(x2)

    x1 = x1.replace(q, p)
    x2 = x2.replace(q, p)
    sum2 = int(x1) + int(x2)
    print(min(sum1, sum2), max(sum1, sum2))
    t -= 1

