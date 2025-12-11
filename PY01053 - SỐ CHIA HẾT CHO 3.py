t = int(input())

while t > 0:
    s = input()
    if sum(map(int, s)) % 3 == 0:
        print('YES')
    else:
        print('NO')
    t -= 1