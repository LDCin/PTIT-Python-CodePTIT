t = int(input())
while t > 0:
    s = input()
    check = False
    for i in range(1, len(s), 1):
        if (int(s[i]) < int(s[i - 1])):
            print('NO')
            check = True
            break
    t -= 1
    if check == False:
        print('YES')
    else:
        continue
