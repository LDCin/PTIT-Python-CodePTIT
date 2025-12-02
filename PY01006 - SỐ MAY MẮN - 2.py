def check(s):
    for c in s:
        if c not in ('4', '7'):
            return False
    return True


t = int(input())
while t > 0:
    s = input()
    if check(s):
        print("YES")
    else:
        print("NO")
    t -= 1