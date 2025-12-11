def check(n):
    if len(set(n)) != 2:
        return False
    for i in range(0, len(n) - 2):
        if n[i] != n[i + 2]:
            return False
    return True

t = int(input())

while t > 0:
    n = input()
    if check(n):
        print('YES')
    else:
        print('NO')
    t -= 1