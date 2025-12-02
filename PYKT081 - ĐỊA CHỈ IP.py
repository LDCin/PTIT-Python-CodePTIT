t = int(input())

def check(s):
    if len(s) != 4:
        return False
    for i in s:
        if not i.isdigit() or int(i) > 255 or int(i) < 0:
            return False
    return True

while t > 0:
    s = input().split('.')
    if check(s):
        print('YES')
    else:
        print('NO')
    t -= 1
