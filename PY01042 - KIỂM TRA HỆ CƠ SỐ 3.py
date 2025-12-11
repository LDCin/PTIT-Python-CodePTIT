t = int(input())

a = ['0', '1', '2']

def check(n):
    for i in range(0, len(n)):
        if not (n[i] in a):
            return False
    return True

while t > 0:
    n = input()
    if check(n):
        print('YES')
    else:
        print('NO')
    t -= 1