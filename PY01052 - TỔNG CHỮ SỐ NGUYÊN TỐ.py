from math import isqrt

t = int(input())

def check(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

while t > 0:
    n = sum(map(int, input()))
    if check(n):
        print('YES')
    else:
        print('NO')
    t -= 1