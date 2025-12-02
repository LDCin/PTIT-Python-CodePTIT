n, m = map(int, input().split())

a = [list(map(int, input().split())) for _ in range(n)]

dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]
visited = [[False]*m for _ in range(n)]

def check_zone(i, j, row, col):
    if i < 0 or i >= row or j < 0 or j >= col:
        return False
    return True

ans = 0
for i in range(n):
    for j in range(m):
        if a[i][j] == -1:
            for k in range(0, 8):
                x = dx[k]
                y = dy[k]
                if check_zone(i + x, j + y, n, m) and not visited[i + x][j + y]:
                    tmp = a[i + x][j + y]
                    visited[i + x][j + y] = True
                    ans += tmp

print (ans)
