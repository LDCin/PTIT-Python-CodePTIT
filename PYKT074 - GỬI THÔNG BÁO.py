t = int(input())

while t > 0:
    s = input().strip()
    if len(s) < 100:
        print(s)
    else:
        idx = 99
        while s[idx] != ' ':
            idx -= 1
        print(s[:idx])
    t -= 1