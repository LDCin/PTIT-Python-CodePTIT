t = int(input())
while t != 0:
    s = int(input())
    ans = ""
    while s >= 10:
        if s % 10 >= 5:
            ans += "0"
            s //= 10
            s += 1
        else:
            ans += "0"
            s //= 10
    ans += str(s)
    ans = ans[::-1]
    print(ans)
    t -= 1
