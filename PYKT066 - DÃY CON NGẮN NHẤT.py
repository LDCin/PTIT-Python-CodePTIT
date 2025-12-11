from math import gcd

t = int(input())

while t > 0:
    n, k = map(int, input().split())

    a = []
    while len(a) < n:
        my_list = input().split()
        for num in my_list: a.append(int(num))

    ans = 1e9+7
    if k in a:
        ans = 1
    else:
        for i in range(0, len(a) - 1):
            tmp = a[i]
            for j in range(i + 1, len(a)):
                tmp = gcd(a[j], tmp)
                if tmp < k:
                    break
                elif tmp == k:
                    ans = min(ans, j - i + 1)
                    break

    if ans == 1e9+7:
        ans = -1
    print(ans)

    t -= 1


