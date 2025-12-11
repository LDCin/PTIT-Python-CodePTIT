from itertools import permutations

t = int(input())

while t > 0:
    n = int(input())
    a = list(x for x in range(1, n + 1))
    ans = []
    for i in sorted(permutations(a), reverse=True):
        ans.append("".join(str(x) for x in i))
    print(len(ans))
    print(*ans)
    t -= 1