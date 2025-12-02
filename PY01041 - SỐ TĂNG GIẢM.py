t = int(input())

def check(n):
    for i in range(1, len(n)):
        check1 = True
        for j in range(0, i):
            if n[j] >= n[j + 1]:
                check1 = False
                break
        check2 = True
        for j in range(i, len(n) - 1):
            if n[j] <= n[j + 1]:
                check2 = False
                break
        if check1 and check2:
            return True
    return False

while t > 0:
    n = input().strip()
    if check(n):
        print("YES")
    else:
        print("NO")
    t -= 1
