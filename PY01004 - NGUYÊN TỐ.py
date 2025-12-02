from math import sqrt

t = int(input())

def checkSNT(n):
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return n > 1

def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)

def check(n, i):
    if gcd(n, i) == 1:
        return True
    else:
        return False

while t > 0:
    n = int(input())
    cnt = 0
    for i in range(0, n):
        if check(n, i):
            cnt += 1
    if checkSNT(cnt):
        print("YES")
    else:
        print("NO")
    t -= 1