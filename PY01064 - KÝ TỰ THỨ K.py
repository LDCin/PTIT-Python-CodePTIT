t = int(input())

def solve(n, k):
    while True:
        mid = 2**(n - 1)
        if k == mid:
            return ord('A') + n - 1
        elif k < mid:
            n -= 1
        else:
            k -= mid
            n -= 1

while t > 0:
    n, k = map(int, input().split())
    print(chr(solve(n, k)))
    t -= 1