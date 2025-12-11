from math import isqrt


def checkNT(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

n, m = map(int, input().split())

a = [[0] * m for _ in range(n)]

for i in range(n):
    a[i] = list(map(int, input().split()))

for i in range(n):
    for j in range(m):
        if checkNT(a[i][j]):
            print(1, end = ' ')
        else:
            print(0, end = ' ')
    print()