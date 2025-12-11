import re

n = int(input())

a = []

while len(a) < n:
    a.extend(map(int, input().split()))

chan = sorted([x for x in a if x % 2 == 0])
le = sorted([x for x in a if x % 2 != 0], reverse=True)

c = 0
l = 0
for i in range(n):
    if a[i] % 2 != 0:
        print(le[l], end=' ')
        l += 1
    else:
        print(chan[c], end=' ')
        c += 1