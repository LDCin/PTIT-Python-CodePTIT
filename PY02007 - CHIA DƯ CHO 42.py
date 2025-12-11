import sys

a = []

for line in sys.stdin:
    nums = map(int, line.split())
    a.extend(nums)
    if len(a) == 10:
        break

ans = set()
for i in range(0, len(a)):
    ans.add(a[i] % 42)
print(len(ans))
