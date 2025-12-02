n = int(input())

a = []

while len(a) < n:
    k = list(map(int, input().split()))
    a.extend(k)

chan = sorted([x for x in a if x % 2 == 0])
le = sorted([x for x in a if x % 2 == 1], reverse=True)

ci = 0
li = 0
for i in range(n):
    if a[i] % 2 == 0:
        a[i] = chan[ci]
        ci += 1
    else:
        a[i] = le[li]
        li += 1

print(*a)
