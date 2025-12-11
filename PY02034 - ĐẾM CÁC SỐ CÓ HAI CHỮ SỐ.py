import re
from collections import Counter

a = list(re.findall("\\d\\d", input()))
b = []
for i in a:
    if i not in b:
        b.append(i)
cnt = Counter(a)
for i in b:
    print(i, cnt[i])
