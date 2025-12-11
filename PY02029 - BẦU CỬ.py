from collections import Counter

n, m = map(int, input().split())

a = list(map(int, input().split()))

cnt = Counter(a)
ans = "NONE"
if len(cnt) >= 2:
    b = sorted(cnt.items(), key = lambda x: (-x[1], x[0]))
    max = b[0][1]
    for i, j in b[1:]:
        if j < max:
            ans = i
            break
print(ans)