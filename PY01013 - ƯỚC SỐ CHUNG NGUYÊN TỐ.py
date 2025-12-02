from math import gcd, isqrt

def checkNT(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

def sum(n):
    ans = 0
    while n > 0:
        ans += n % 10
        n //= 10
    return ans

t = int(input())

while t > 0:
    a, b = map(int, input().split())
    if checkNT(sum(gcd(a, b))):
        print("YES")
    else:
        print("NO")
    t -= 1