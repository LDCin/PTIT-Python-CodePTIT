import re

ans = []

with open("DATA.in", "r", encoding="utf-8") as f:
    a = []
    for line in f.readlines():
        a.extend(list(line.split()))
    for i in a:
        if i.isalpha():
            ans.append(i)
        else:
            if len(i) > 9:
                ans.append(i)

ans.sort()
print(*ans)