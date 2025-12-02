from math import gcd


def check(a, b):
    if gcd(a, b) == 1:
        return True
    return False

n, k = map(int, input().split())
cnt = 0
for i in range(10 ** (k - 1), 10 ** k):
    if check(i, n):
        print(i, end=' ')
        cnt += 1
        if cnt % 10 == 0:
            print()
