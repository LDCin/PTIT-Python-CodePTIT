def check(s):
    if s[0] != s[len(s) - 2] or s[1] != s[len(s) - 1]:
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