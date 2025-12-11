import re

a = list(re.findall("\\d\\d", input()))
b = []
for i in a:
    if i not in b:
        b.append(i)
print(*b)