class Xe:
    def __init__(self, id, name, seat, dir, date):
        self.id = id
        self.name = name
        self.seat = seat
        self.dir = dir
        self.date = date

price_table = {
    "Xe_con":{
        5: 10000,
        7: 15000
    },
    "Xe_tai":{
        2: 20000
    },
    "Xe_khach":{
        29: 50000,
        45: 70000
    }
}

n = int(input())
a = []
ans = []
for i in range(n):
    id, name, seat, dir, date = input().split()
    a.append(Xe(id, name, seat, dir, date))

a.sort(key=lambda x: x.date)
date = ''
tmp = 0
for i in range(n):
    if a[i].date != date:
        if date != '':
            print(f"{date}: {tmp}")
        date = a[i].date
        tmp = 0
    if a[i].dir == "IN":
        tmp += price_table[a[i].name][int(a[i].seat)]

if tmp != 0:
    print(f"{date}: {tmp}")