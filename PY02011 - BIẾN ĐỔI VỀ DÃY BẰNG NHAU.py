n = int(input())

a = list(map(int, input().split()))

ans1 = 10**9
ans2 = 0
s = sum(a)
for i in range(n):
    tmp = sum(abs(a[i] - x) for x in a)
    if tmp < ans1:
        ans1 = tmp
        ans2 = a[i]

print(ans1, ans2)