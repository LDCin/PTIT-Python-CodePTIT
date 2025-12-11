from math import gcd


class PhanSo:
    def __init__(self, tu, mau):
        self.tu = tu
        self.mau = mau
        self.rutgon()

    def rutgon(self):
        _gcd = gcd(self.tu, self.mau)
        self.tu //= _gcd
        self.mau //= _gcd

t, m = map(int, input().split())
ps = PhanSo(t, m)
print(str(ps.tu) + '/' + str(ps.mau))