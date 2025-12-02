import heapq
import re

t = int(input())

while t > 0:
    n = int(input())
    a = ' ' + input().replace(' ', '  ') + ' '
    s = ''
    i = -8
    d = []
    while i < 9 and len(d) < 4:
        s = '\\d' * abs(i) + ' '
        if i < 0:
            s = '-' + s
        elif i > 0:
            s = ' ' + s
        else:
            i += 1
            continue
        d += [int(x) for x in re.findall(s, a)]
        i += 1

    print(sum(heapq.nsmallest(3, d)))

    t -= 1