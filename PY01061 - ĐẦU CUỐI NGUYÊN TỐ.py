from math import isqrt

t = int(input())

def checkNT(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

while t > 0:
    s = input()
    a = int(s[0] + s[1] + s[2])
    b = int(s[len(s) - 3] + s[len(s) - 2] + s[len(s) - 1])
    if checkNT(a) and checkNT(b):
        print('YES')
    else:
        print('NO')
    t -= 1
