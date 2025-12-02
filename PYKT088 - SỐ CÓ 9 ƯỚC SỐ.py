from math import isqrt

n = int(input())

limit = isqrt(n)
is_prime = [True] * (limit + 1)
is_prime[0] = is_prime[1] = False
primes = []

def sieve1():
    i = 2
    cnt = 0
    for i in primes:
        if i**8 <= n:
            cnt += 1
        else:
            break
    return cnt

def sieve2():
    for i in range(2, limit + 1):
        if is_prime[i]:
            primes.append(i)
            for j in range(i + i, limit + 1, i):
                if is_prime[j]:
                    is_prime[j] = False
    cnt = 0
    for i in range(len(primes) - 1):
        for j in range(i + 1, len(primes)):
            if primes[i]**2 * primes[j]**2 <= n:
                cnt += 1
            else:
                break
    return cnt

print(sieve2() + sieve1())