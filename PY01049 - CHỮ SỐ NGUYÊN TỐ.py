from math import isqrt

t = int(input())

a = ['2', '3', '5', '7']

def checkNT(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

def check(s):
    if not checkNT(len(s)):
        return False
    cntNT = 0
    cntT = 0
    for i in range(0, len(s)):
        if s[i] in a:
            cntNT += 1
        else:
            cntT += 1
    return cntNT > cntT

while t > 0:
    s = input()
    if check(s):
        print('YES')
    else:
        print('NO')
    t -= 1
