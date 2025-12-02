import re

t = int(input())

while t > 0:
    a = list(map(int, re.findall(r"\d+", input())))
    print(min(a))
    t -= 1