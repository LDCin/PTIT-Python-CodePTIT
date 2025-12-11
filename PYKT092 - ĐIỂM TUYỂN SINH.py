class TS:
    def __init__(self, id, ten, diem, dt, kv):
        self.id = id
        self.ten = self.chuan_hoa_ten(ten)
        self.diem = diem
        self.dt = dt
        self.kv = kv
        self.fdiem = self.diem + priority_area[kv] + (1.5 if self.dt != "Kinh" else 0)
        self.kq = "Do" if self.fdiem >= 20.5 else "Truot"

    def __str__(self):
        return f"{self.id} {self.ten} {self.fdiem} {self.kq}"

    def chuan_hoa_ten(self, s):
        tmp = list(s.split())
        ans = ''
        for i in tmp:
            ans += i.capitalize() + " "
        return ans.strip()

priority_area = {
    1: 1.5,
    2: 1.0,
    3: 0.0
}

n = int(input())
a = []
for i in range(n):
    id = f"TS{i + 1:02d}"
    ten = input()
    diem = float(input())
    dt = input()
    kv = int(input())
    a.append(TS(id, ten, diem, dt, kv))

a.sort(key=lambda x: (-x.fdiem, x.id))
for i in a:
    print(i)