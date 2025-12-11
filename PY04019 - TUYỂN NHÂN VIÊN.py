class ThiSinh:
    def __init__(self, id, ten, lt, th):
        self.mts = 'TS0' + str(id)
        self.ten = ten
        self.lt = lt
        self.th = th
        self.mark = self.cal_mark()
        self.level = self.cal_level()

    def cal_mark(self):
        if self.lt > 10:
            self.lt /= 10
        if self.th > 10:
            self.th /= 10
        return (self.lt + self.th) / 2

    def cal_level(self):
        if self.mark < 5:
            return 'TRUOT'
        elif self.mark < 8:
            return 'CAN NHAC'
        elif self.mark < 9.5:
            return 'DAT'
        else:
            return 'XUAT SAC'

n = int(input())

ans = []

for i in range(n):
    ten = input()
    lt = float(input())
    th = float(input())
    ts = ThiSinh(i + 1, ten, lt, th)
    ans.append(ts)

ans.sort(key = lambda x: (-x.mark, x.mts))

for i in ans:
    print("{} {} {:.2f} {}".format(i.mts, i.ten, i.mark, i.level))