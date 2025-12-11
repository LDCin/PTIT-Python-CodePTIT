n = int(input())

a = list(map(int, input().split()))

ans = 0

for i in range(0, len(a) - 1):
    for j in range(i, len(a)):
        if a[i] > a[j]:
            ans += 1

print(ans)