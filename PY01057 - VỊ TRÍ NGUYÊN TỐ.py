from math import isqrt

t = int(input())

def checkNT(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

def check(s):
    for i in range(0, len(s)):
        if (checkNT(i) and not checkNT(int(s[i]))) or (not checkNT(i) and checkNT(int(s[i]))):
            return False
    return True

while t > 0:
    s = input()
    if check(s):
        print('YES')
    else:
        print('NO')
    t -= 1
