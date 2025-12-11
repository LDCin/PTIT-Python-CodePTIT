from math import isqrt

t = int(input())

def checkNT(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

while t > 0:
    s = input()
    ans = int(s[-4:])
    if checkNT(ans):
        print('YES')
    else:
        print('NO')
    t -= 1