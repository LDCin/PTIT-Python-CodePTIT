from math import sqrt

t = int(input())

def tsnt(n):
    print(str(1) + ' * ', end = '')
    for i in range(2, (int)(sqrt(n))):
        cnt = 0
        while n % i == 0:
            cnt += 1
            n //= i
        if cnt >= 1:
            print(str(i) + '^' + str(cnt), end = '')
            if n != 1:
                print(' * ', end = '')
    if n != 1:
        print(str(n) + '^' + str(1), end = '')
    print()

while t > 0:
    n = int(input())
    tsnt(n)
    t -= 1