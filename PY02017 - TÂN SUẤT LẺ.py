from collections import Counter

t = int(input())

while t > 0:
    n = int(input())
    a = list(map(int, input().split()))

    cnt = Counter(a)
    for i in a:
        if cnt[i] % 2 == 1:
            print(i)
            break

    t -= 1