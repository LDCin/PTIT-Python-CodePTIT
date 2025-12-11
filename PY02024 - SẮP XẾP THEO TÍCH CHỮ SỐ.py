from math import prod

t = int(input())

def sum_digits(x):
    return prod(int(i) for i in str(x))

while t > 0:
    n = int(input())

    a = list(map(int, input().split()))

    a.sort(key = lambda x: (sum_digits(x), x))
    for i in a:
        print(i, end = ' ')
    print()

    t -= 1
