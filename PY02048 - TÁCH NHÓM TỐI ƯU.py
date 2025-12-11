n, k = map(int, input().split())

a = list(map(int, input().split()))
a.sort()
a.append(10**7)
ans = 0
b = []
for i in range(len(a) - 1):
    if abs(a[i] - a[i + 1]) > k:
        ans += 1
print(ans)