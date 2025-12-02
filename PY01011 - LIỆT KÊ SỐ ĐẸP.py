t = int(input())

def check(n):
    tmp = n
    m = 0
    cnt = 0
    while tmp > 0:
        if tmp % 2 != 0:
            return False
        m = m * 10 + tmp % 10
        tmp //= 10
        cnt += 1
    if m == n and cnt % 2 == 0:
        return True
    return False


while t > 0:
    n = int(input())
    for i in range(22, n):
        if check(i):
            print(i, end = ' ')
    print()
    t -= 1