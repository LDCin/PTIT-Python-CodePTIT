from math import isqrt

n = input()

def check(n):
    for i in range(2, isqrt(n)):
        if n % i == 0:
            return False
    return True

a = list(map(int, input().split()))
b = []
for i in a:
    if i not in b:
        b.append(i)

ans = "NOT FOUND"
for i in range(len(b)):
    s1 = sum(b[:i + 1])
    s2 = sum(b[i + 1:])
    if check(s1) and check(s2):
        ans = i
        break

print(ans)

