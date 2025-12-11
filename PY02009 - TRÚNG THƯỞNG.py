t = int(input())

while t > 0:
    n = int(input())
    a = []
    cnt = [0] * 1001
    max_cnt = -1
    for i in range(0, n):
        m = int(input())
        a.append(m)
        cnt[m] += 1
        if cnt[m] > max_cnt:
            max_cnt = cnt[m]
    a.sort()
    for i in range(0, len(a)):
        if cnt[a[i]] == max_cnt:
            print(a[i])
            break
    t -= 1

