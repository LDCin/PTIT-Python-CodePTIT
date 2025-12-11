class GV:
    def __init__(self, id, name, mxt, dt, dcm):
        self.id = id
        self.name = name
        self.mxt = mxt
        self.dt = dt
        self.dcm = dcm
        if self.mxt[0] == "A":
            self.subject = "TOAN"
        elif self.mxt[0] == "B":
            self.subject = "LY"
        else:
            self.subject = "HOA"
        self.mark = self.cal_mark()
        self.result = "TRUNG TUYEN" if self.mark >= 18 else "LOAI"

    def cal_mark(self):
        return self.dt * 2 + self.dcm + mark[int(self.mxt[1])]

    def __str__(self):
        return f"{self.id} {self.name} {self.subject} {self.mark:.1f} {self.result}"

mark = {
    1: 2.0,
    2: 1.5,
    3: 1.0,
    4: 0.0
}

n = int(input())

a = []
for i in range(n):
    id = "GV" + f"{i + 1:02d}"
    name = input()
    mxt = input()
    dt = float(input())
    dcm = float(input())
    a.append(GV(id, name, mxt, dt, dcm))

a.sort(key=lambda x: -x.mark)
for i in a:
    print(i)