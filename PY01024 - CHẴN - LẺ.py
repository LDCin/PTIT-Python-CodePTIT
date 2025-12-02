t = int(input())

def checkS(n):
    ans = 0
    for i in range(0, len(n) - 1):
        a = int(n[i])
        b = int(n[i + 1])
        ans += a
        if abs(a - b) != 2:
            return False
    ans += int(n[len(n) - 1])
    if ans % 10 != 0:
        return False
    return True

while t > 0:
    n = input()
    if checkS(n):
        print("YES")
    else:
        print("NO")
    t -= 1