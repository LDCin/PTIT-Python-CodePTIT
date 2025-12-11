from math import isqrt

t = int(input())

def check(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

while t > 0:
    s = input()
    n = 0
    for i in range(len(s) - 4, len(s)):
        n = n * 10 + int(s[i])
    if check(n):
        print('YES')
    else:
        print('NO')
    t -= 1