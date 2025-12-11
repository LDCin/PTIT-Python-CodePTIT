class Phim:
    def __init__(self, ma, tl, ngay, ten, sl):
        self.ma = ma
        self.tl = tl
        self.ngay = ngay
        self.ten = ten
        self.sl = sl
        self.cmp_ngay = self.parse()

    def __str__(self):
        return f"{self.ma} {self.tl} {self.ngay} {self.ten} {self.sl}"

    def parse(self):
        day, month, year = map(int, self.ngay.split("/"))
        return (year, month, day)

n, m = map(int, input().split())
genre = {}
for i in range(n):
    tmp = input()
    genre[f"TL{i + 1:03d}"] = tmp

a = []
for i in range(m):
    ma = f"P{i + 1:03d}"
    mtl = input()
    tl = genre[mtl]
    ngay = input()
    ten = input()
    sl = int(input())
    a.append(Phim(ma, tl, ngay, ten, sl))

a.sort(key=lambda x: (x.cmp_ngay, x.ten, -x.sl))
for i in a:
    print(i)