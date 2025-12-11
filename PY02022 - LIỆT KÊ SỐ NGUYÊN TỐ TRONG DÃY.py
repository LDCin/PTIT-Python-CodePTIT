from math import isqrt

def checkNT(n):
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return n > 1

n = int(input())

a = list(map(int, input().split()))

cnt = [0] * 10**6

ans = set()
for i in range(0, len(a)):
    cnt[a[i]] += 1
for i in range(0, len(a)):
    if checkNT(a[i]) and (a[i], cnt[a[i]]) not in ans:
        print(a[i], cnt[a[i]])
        ans.add((a[i], cnt[a[i]]))


