class Bill:
    def __init__(self, ma, ten, sl, gia, ck):
        self.ma = ma
        self.ten = ten
        self.sl = sl
        self.gia = gia
        self.ck = ck
        self.tt = sl * gia - ck

    def __str__(self):
        return f"{self.ma} {self.ten} {self.sl} {self.gia} {self.ck} {self.tt}"

n = int(input())
a = []
for i in range(n):
    ma = input()
    ten = input()
    sl = int(input())
    gia = int(input())
    ck = int(input())
    a.append(Bill(ma, ten, sl, gia, ck))

a.sort(key=lambda x: -x.tt)
for i in a:
    print(i)