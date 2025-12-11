class HocSinh:
    def __init__(self, msv, ten, tn, tv, nn, vl, hh, sh, ls, dl, gd, cn):
        self.msv = msv
        self.ten = ten
        self.tn = tn
        self.tv = tv
        self.nn = nn
        self.vl = vl
        self.hh = hh
        self.sh = sh
        self.ls = ls
        self.dl = dl
        self.gd = gd
        self.cn = cn
        self.gpa = self.gpa()
        if self.gpa < 5:
            self.xl = 'YEU'
        elif self.gpa < 6.9:
            self.xl = 'TB'
        elif self.gpa < 7.9:
            self.xl = 'KHA'
        elif self.gpa < 8.9:
            self.xl = 'GIOI'
        else:
            self.xl = 'XUAT SAC'

    def gpa(self):
        return ((self.tn + self.tv) * 2 + self.nn + self.vl + self.hh + self.sh + self.ls + self.dl + self.gd + self.cn) / 12

t = int(input())

ans = []
idx = 1

while t > 0:
    ten = input()
    tn, tv, nn, vl, hh, sh, ls, dl, gd, cn = map(float, input().split())
    msv = f"HS{idx:02d}"
    hs = HocSinh(msv, ten, tn, tv, nn, vl, hh, sh, ls, dl, gd, cn)
    ans.append(hs)
    idx += 1
    t -= 1

ans.sort(key = lambda k: (-k.gpa, k.msv))

for i in ans:
    avg = int(i.gpa * 10 + 0.5) / 10
    print('{} {} {:.1f} {}'.format(i.msv, i.ten, avg, i.xl))
