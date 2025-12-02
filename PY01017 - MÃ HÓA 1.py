from itertools import groupby

t = int(input())

while t > 0:
    s = input()
    ans = "".join(f"{len(list(group))}{key}" for key, group in groupby(s))
    print(ans)
    t -= 1