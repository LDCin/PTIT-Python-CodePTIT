n = int(input())

a = [''] * n

for i in range(n):
    a[i] = input()

ans = 1e9
m = len(a[0])
s = a[0]

for i in range(m):
    res = 0
    ok = True
    for j in range(n):
        tmp = a[j]

        for k in range(m):
            if tmp == s:
                res += k
                break
            tmp = tmp[1:] + tmp[0]
        if tmp != s:
            ok = False
            break
    if ok:
        ans = min(ans, res)
        s = s[1:] + s[0]
    else:
        ans = -1
        break

print(ans)