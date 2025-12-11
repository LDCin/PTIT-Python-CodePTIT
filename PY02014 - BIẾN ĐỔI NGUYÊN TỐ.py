n = int(input())

a = list(map(int, input().split()))

is_prime = [True] * 10**6

def sieve():
    is_prime[0] = is_prime[1] = False
    for i in range(10**6):
        if is_prime[i]:
            for j in range(i * i, 10 ** 6, i):
                if is_prime[j]:
                    is_prime[j] = False

def solve(n):
    if is_prime[n]:
        return 0

    l = n - 1
    r = n + 1
    while True:
        if l >= 2 and is_prime[l]:
            return n - l
        if r < len(is_prime) and is_prime[r]:
            return r - n
        l -= 1
        r += 1

sieve()
ans = max(solve(x) for x in a)
print(ans)