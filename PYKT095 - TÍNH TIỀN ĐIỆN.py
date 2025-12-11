class KH:
    def __init__(self, id, name, type, sd, sc):
        self.id = id
        self.name = self.chuan_hoa_ten(name)
        self.type = type
        self.sd = sd
        self.sc = sc
        self.m1 = 0
        self.m2 = 0
        self.vat = 0
        self.total = 0
        self.cal()

    def __str__(self):
        return f"{self.id} {self.name} {self.m1} {self.m2} {self.vat} {self.total}"

    def cal(self):
        limit = limits[type]
        s = self.sc - self.sd
        self.m1 = 450 * s if s < limit else 450 * limit
        self.m2 = (s - limit) * 1000 if s > limit else 0
        self.vat = self.m2 // 20
        self.total = self.m1 + self.m2 + self.vat

    def chuan_hoa_ten(self, s):
        tmp = s.split()
        ans = ''
        for i in tmp:
            ans += i.capitalize() + " "
        return ans.strip()

limits = {
    "A": 100,
    "B": 500,
    "C": 200
}

n = int(input())
kh = []
for i in range(n):
    id = f"KH{i + 1:02d}"
    name = input()
    tmp = input().split()
    type = tmp[0]
    sd = int(tmp[1])
    sc = int(tmp[2])
    kh.append(KH(id, name, type, sd, sc))

kh.sort(key=lambda x: -x.total)
for i in kh:
    print(i)