class Gamer:
    def __init__(self, id, name, st, et):
        self.id = id
        self.name = name
        self.st = st
        self.et = et
        self.tt = self.to_minutes(et) - self.to_minutes(st)

    def to_minutes(self, time):
        h, m = map(int, time.split(':'))
        return h * 60 + m

    def to_time(self):
        h = self.tt // 60
        m = self.tt - self.tt // 60 * 60
        return f"{h} gio {m} phut"

    def __str__(self):
        return f"{self.id} {self.name} {self.to_time()}"

n = int(input())

ans = []

for i in range(n):
    id = input()
    ten = input()
    st = input()
    et = input()
    gm = Gamer(id, ten, st, et)
    ans.append(gm)

ans.sort(key = lambda x: -x.tt)

for i in ans:
    print(i)