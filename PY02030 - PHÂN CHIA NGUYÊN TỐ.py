from math import isqrt

n = input()

def is_prime(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

a = list(map(int, input().split()))
b = []
for i in a:
    if i not in b:
        b.append(i)

ans = "NOT FOUND"
for i in range(len(b)):
    tmp = sum(b[:i + 1])
    if is_prime(tmp) and is_prime(sum(b) - tmp):
        ans = i
        break

print(ans)