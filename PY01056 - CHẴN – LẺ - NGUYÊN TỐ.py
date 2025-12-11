from math import isqrt

t = int(input())

def checkNT(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

def check(s):
    for i in range(0, len(s)):
        if i % 2 == 1:
            if int(s[i]) % 2 == 0:
                return False
        else:
            if int(s[i]) % 2 == 1:
                return False
    return True

while t > 0:
    s = input()
    if check(s) and checkNT(sum(map(int, s))):
        print('YES')
    else:
        print('NO')
    t -= 1
