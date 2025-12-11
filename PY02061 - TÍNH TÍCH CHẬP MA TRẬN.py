t = int(input())

while t > 0:
    n, m = map(int, input().split())

    a = [list(map(int, input().split())) for _ in range(n)]

    y = [[0] * m ]