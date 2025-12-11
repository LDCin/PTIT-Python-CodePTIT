n = input()

a = list(map(int, input().split()))

m = max(a)
ans = 0
cnt = 0
for i in a:
    if i == m:
        cnt += 1
    else:
        ans = max(ans, cnt)
        cnt = 0

print(max(ans, cnt))