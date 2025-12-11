def Try(i):
    if i == n:
        out.append(''.join(ans))
        return
    for j in range(n):
        if not visited[j]:
            visited[j] = True
            ans[i] = s[j]
            Try(i + 1)
            visited[j] = False

s = input().strip()
n = len(s)

visited = [False] * n
ans = [''] * n
out = []

Try(0)

for i in out:
    print(i)
