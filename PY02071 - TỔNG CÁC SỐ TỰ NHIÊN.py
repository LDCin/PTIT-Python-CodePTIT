t = int(input())

def generate(n, idx, res, ans):
    if n == 0:
        ans.append("(" + " ".join(map(str, res)) + ")")
        return
    for i in range(idx, 0, -1):
        if n - i >= 0:
            generate(n - i, i, res + [i], ans)

while t > 0:
    n = int(input())
    ans = []
    s = 0
    res = []
    generate(n, n, res, ans)
    print(len(ans))
    print(*ans)
    t -= 1