from collections import Counter

word = []
with open("VANBAN.in", "r", encoding="utf-8") as f:
    for i in f.readlines():
        word.extend(list(map(str, i.split())))

cnt = Counter(word)

def check(s):
    tmp = s[::-1]
    return s == tmp

max_len = 0
max_str = ''
for i in cnt.keys():
    if check(i):
        if len(i) > max_len:
            max_len = len(i)
            max_str = i

ans = []
tmp = cnt[max_str]
for i in word:
    if len(i) == max_len and check(i):
        if i not in ans:
            ans.append(i)

for i in ans:
    print(i, cnt[i])