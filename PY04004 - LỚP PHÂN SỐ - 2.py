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

def sum(ps1, ps2):
    tu = ps1.tu * ps2.mau + ps2.tu * ps1.mau
    mau = ps1.mau * ps2.mau
    ps = PhanSo(tu, mau)
    return str(ps.tu) + '/' + str(ps.mau)

t1, m1, t2, m2 = map(int, input().split())
ps1 = PhanSo(t1, m1)
ps2 = PhanSo(t2, m2)
print(sum(ps1, ps2))