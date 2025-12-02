n = input()

s = int(n)
ans = 0

while s >= 10:
    s = 0
    ans += 1
    for i in n:
        s += ord(i) - 48
    n = str(s)

print(ans)