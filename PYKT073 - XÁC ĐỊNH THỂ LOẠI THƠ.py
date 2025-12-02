import re

n = int(input())

s = "".join(str(len(input().split())) for _ in range(n))

tmp = re.sub(r"(68)+", "1", s)
ans = re.sub(r"7777", "2", tmp)

print(len(ans))
print("\n".join(ans))