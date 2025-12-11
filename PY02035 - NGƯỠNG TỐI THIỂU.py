import re
from collections import Counter

a = list(sorted(map(int, re.findall("\\d\\d", input()))))
k = int(input())
cnt = Counter(a)
ok = False
for i in cnt.keys():
    if cnt[i] >= k:
        ok = True
        print(i, cnt[i])
if not ok:
    print("NOT FOUND")