t = int(input())

while t > 0:
    n = int(input())

    a = list(map(int, input().split()))
    a.sort()

    cnt = [0] * 10**6

    max_cnt = -1
    for i in range(0, len(a)):
        cnt[a[i]] += 1
        if cnt[a[i]] > max_cnt:
            max_cnt = cnt[a[i]]

    if max_cnt > n / 2:
        for i in range(0, len(a)):
            if cnt[a[i]] == max_cnt:
                print(a[i])
                break
    else:
        print('NO')
    t -= 1
