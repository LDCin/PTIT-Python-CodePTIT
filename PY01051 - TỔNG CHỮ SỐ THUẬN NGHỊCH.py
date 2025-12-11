from math import isqrt

t = int(input())

def check(n):
    if len(str(n)) < 2:
        return False
    s = str(n)
    return s == s[::-1]

while t > 0:
    n = input()
    if check(sum(map(int, n))):
        print('YES')
    else:
        print('NO')
    t -= 1