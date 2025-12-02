t = int(input())

while t > 0:
    s = input()
    s = "".join(sorted(s))
    ans = 0
    for i in s:
        if i.isdigit():
            ans += int(i)
        else:
            print(i, end='')
    print(str(ans))
    t -= 1