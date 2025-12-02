t = int(input())

is_prime = [True] * 10**6

def sieve():
    is_prime[0] = is_prime[1] = False
    for i in range(10**6):
        if is_prime[i]:
            for j in range(i * i, 10**6, i):
                if is_prime[j]:
                    is_prime[j] = False
sieve()

while t > 0:
    n = int(input())
    ans = 0
    for i in range(0, n):
        if is_prime[i]:
            if is_prime[i] and is_prime[i + 2] and is_prime[i + 6] and i + 2 < n and i + 6 < n:
                ans += 1
            elif is_prime[i] and is_prime[i + 4] and is_prime[i + 6] and i + 2 < n and i + 6 < n:
                ans += 1
    print(ans)
    t -= 1