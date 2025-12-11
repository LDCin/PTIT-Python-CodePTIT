class KhachHang:
    def __init__(self, mkh, ten, sc, sm):
        self.mkh = mkh
        self.ten = ten
        self.sc = sc
        self.sm = sm
        self.tst = self.tong_tien()

    def tong_tien(self):
        sn = self.sm - self.sc
        if sn <= 50:
            return sn * 100 * (1 + 0.02)
        elif sn <= 100:
            return (50 * 100 + (sn - 50) * 150) * (1 + 0.03)
        else:
            return (50 * 100 + 50 * 150 + (sn - 100) * 200) * (1 + 0.05)

n = int(input())

ans = []

for i in range(n):
    ten = input()
    sc = int(input())
    sm = int(input())
    mkh = f"KH{i + 1:02d}"
    kh = KhachHang(mkh, ten, sc, sm)
    ans.append(kh)

ans.sort(key = lambda x: (-x.tst, x.mkh))

for i in ans:
    print("{} {} {}".format(i.mkh, i.ten, round(i.tst)))