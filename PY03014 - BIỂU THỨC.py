from collections import deque

t = int(input())

while t > 0:
    s = input()
    ans = []
    a = []
    pos = 1
    for i in range(len(s)):
        if s[i] == '(':
            ans.append(pos)
            a.append(pos)
            pos += 1
        elif s[i] == ')':
            ans.append(a[-1])
            a.pop()
    print(*ans)
    t -= 1
