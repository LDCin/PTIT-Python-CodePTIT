from collections import Counter

t = int(input())

while t > 0:
    n, m, o = map(int, input().split())
    cnt1 = Counter(list(map(int, input().split())))
    cnt2 = Counter(list(map(int, input().split())))
    cnt3 = Counter(list(map(int, input().split())))
    ok = False
    for i in cnt1:
        if i in cnt2 and i in cnt3:
            ok = True
            for j in range(0, min(cnt1[i], cnt2[i], cnt3[i])):
                print(i, end=' ')
    if not ok:
        print("NO")
    else:
        print()
    t -= 1