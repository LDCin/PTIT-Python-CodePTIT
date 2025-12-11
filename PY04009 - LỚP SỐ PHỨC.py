class SoPhuc:
    def __init__(self, t, a):
        self.t = t
        self.a = a

    def sum(self, other):
        return SoPhuc(self.t + other.t, self.a + other.a)

    def prod(self, other):
        return SoPhuc(self.t * other.t - self.a * other.a, self.t * other.a + self.a * other.t)

t = int(input())

while t > 0:
    a, b, c, d = map(int, input().split())
    z1 = SoPhuc(a, b)
    z2 = SoPhuc(c, d)
    tmp = z1.sum(z2)
    ans1 = tmp.prod(z1)
    ans2 = tmp.prod(tmp)
    print(str(ans1.t), end = ' ')
    if ans1.a < 0:
        print('- ' + str(-ans1.a) + 'i,', end = ' ')
    else:
        print('+ ' + str(ans1.a) + 'i,', end = ' ')
    print(str(ans2.t), end = ' ')
    if ans2.a < 0:
        print('- ' + str(-ans2.a) + 'i')
    else:
        print('+ ' + str(ans2.a) + 'i')
    t -= 1

