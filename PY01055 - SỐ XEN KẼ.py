t = int(input())

def check(s):
    if len(s) % 2 == 0 or s[0] == s[1] or s[0] != s[len(s) - 1]:
        return False
    for i in range(0, len(s)):
        if i % 2 == 0 and (s[i] != s[0] or s[i] != s[len(s) - 1]):
            return False
    return True

while t > 0:
    s = input()
    if check(s):
        print('YES')
    else:
        print('NO')
    t -= 1
