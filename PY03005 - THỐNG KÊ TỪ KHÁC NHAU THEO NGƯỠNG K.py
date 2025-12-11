import re

n = int(input())
cnt = {}

for i in range(n):
    words = re.findall(r'[0-9a-zA-Z]+', input())
    for word in words:
        word = re.sub(r'\d+', '', word.lower())
        if word != "":
            cnt[word] = cnt.get(word, 0) + 1

for i in sorted(cnt.keys(), key=lambda x: (-cnt[x], x)):
    print(i, cnt[i])