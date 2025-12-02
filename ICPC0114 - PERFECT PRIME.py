from math import sqrt

t = int(input())

def is_prime(x):
    if x < 2: return False
    if x == 2: return True
    if x % 2 == 0: return False
    for i in range(3, int(sqrt(x)) + 1, 2):
        if x % i == 0:
            return False
    return True

def check_prime(n):
    tmp = int(str(n)[::-1])
    if is_prime(n) and is_prime(tmp):
        return True
    return False

def check_sum(n):
    ans = 0
    m = str(n)
    for i in range(len(m)):
        tmp = int(m[i])
        if is_prime(tmp):
            ans += tmp
        else:
            return False
    if not is_prime(ans):
        return False
    return True

while t > 0:
    n = int(input())
    if check_sum(n) and check_prime(n):
        print('Yes')
    else:
        print('No')
    print()
    t -= 1