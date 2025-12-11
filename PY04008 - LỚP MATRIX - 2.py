from sys import stdin


class Matrix:
    def __init__(self, n, m, a):
        self.n = n
        self.m = m
        self.a = a

    def prod_matrix(self, other):
        res = [[0] * other.m for _ in range(self.n)]
        for i in range(self.n):
            for j in range(other.m):
                for k in range(self.m):
                    res[i][j] += self.a[i][k] * other.a[k][j]
        return Matrix(self.n, self.n, res)

s = []
for line in stdin:
    tmp = list(map(int, line.split()))
    s.extend(tmp)

t = s[0]

idx = 1

while t > 0:
    n = s[idx]
    m = s[idx + 1]
    idx += 2
    a = [[0] * m for _ in range(n)]
    b = [[0] * n for _ in range(m)]
    for i in range(n):
        for j in range(m):
            a[i][j] = s[idx]
            idx += 1
    for i in range(m):
        for j in range(n):
            b[i][j] = a[j][i]
    m1 = Matrix(n, m, a)
    m2 = Matrix(m, n, b)

    ans = m1.prod_matrix(m2)

    for i in range(n):
        for j in range(n):
            print(ans.a[i][j], end = ' ')
        print()

    t -= 1