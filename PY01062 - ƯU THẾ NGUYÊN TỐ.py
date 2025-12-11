from math import isqrt

t = int(input())

def checkNT(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

def check(s):
    if not checkNT(len(s)):
        return False
    scst = 0
    scsnt = 0
    for i in range(0, len(s)):
        if checkNT(int(s[i])):
            scsnt += 1
        else:
            scst += 1
    return scsnt > scst

while t > 0:
    s = input()
    if check(s):
        print('YES')
    else:
        print('NO')
    t -= 1