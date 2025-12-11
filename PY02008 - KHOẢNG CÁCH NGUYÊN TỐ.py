from math import isqrt

is_prime = [True] * 10**6

prime = [] * 10**6

def sieve():
    is_prime[0] = is_prime[1] = False
    for i in range (2, isqrt(10**6)):
        if is_prime[i]:
            for j in range(i + i, 10**6, i):
                if is_prime[j]:
                    is_prime[j] = False
    for i in range(2, 10**6):
        if is_prime[i]:
            prime.append(i)

sieve()

n, x = map(int, input().split())
print(x, end = ' ')
tmp = x
for i in range(0, n):
    tmp += prime[i]
    print(tmp, end = ' ')
