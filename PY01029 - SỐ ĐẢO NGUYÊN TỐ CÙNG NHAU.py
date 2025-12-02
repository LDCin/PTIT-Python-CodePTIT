from math import gcd

t = int(input())

while t > 0:
    s = input()
    print("YES" if gcd(int(s), int(s[::-1])) == 1 else "NO")
    t -= 1
