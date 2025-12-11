from math import isqrt

n = input()

def is_prime(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

a = list(map(int, input().split()))
prime_idx = [x for x in range(len(a)) if is_prime(a[x])]
prime = sorted(a[x] for x in prime_idx)

for i, j in zip(prime_idx, prime):
    a[i] = j

print(*a)