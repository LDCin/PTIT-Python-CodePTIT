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

def check(n):
    tmp = int(str(n)[::-1])
    if is_prime[n] and is_prime[tmp] and tmp != n:
        return True
    return False

while t > 0:
    n = int(input())
    a = []
    for i in range(10, n):
        tmp = int(str(i)[::-1])
        l = i
        r = tmp
        if l > r:
            l, r = r, l

        if check(i) and (l, r) not in a and r < n:
            a.append((i, tmp))
    for i, j in a:
        print(i, j, end=' ')
    print()
    t -= 1