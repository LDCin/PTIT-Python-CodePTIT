from math import prod

t = int(input())

while t > 0:
    s = input()
    print(prod(int(ch) for ch in s if ch != '0'))
    t -= 1