class KhachHang:
    def __init__(self, id, name, room, di, do, sv):
        self.id = id
        self.name = name
        self.room = room
        self.time = self.calculate_days(di, do)
        self.sv = sv
        self.bill = self.time * price[int(room[0])] + sv

    def calculate_days(self, checkin, checkout):
        d1, m1, y1 = parse_date(checkin)
        d2, m2, y2 = parse_date(checkout)
        days1 = date_to_days(d1, m1, y1)
        days2 = date_to_days(d2, m2, y2)
        return days2 - days1 + 1

    def __str__(self):
        return f"{self.id} {self.name} {self.room} {self.time} {self.bill}"

def parse_date(date_str):
    d, m, y = map(int, date_str.strip().split('/'))
    return d, m, y

def days_in_month(m, y):
    if m == 2:
        return 29 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 28
    if m in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    return 30

def date_to_days(d, m, y):
    days = d
    for year in range(0, y):
        days += 366 if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)) else 365
    for month in range(1, m):
        days += days_in_month(month, y)
    return days

n = int(input())
a = []
price = {
    1: 25,
    2: 34,
    3: 50,
    4: 80
}

for i in range(n):
    id = "KH" + f"{i + 1:02d}"
    name = input()
    room = input()
    floor = int(room[0])
    di = input()
    do = input()
    sv = int(input())
    a.append(KhachHang(id, name, room, di, do, sv))

a.sort(key=lambda x: (-x.bill, x.id))

print("\n".join(str(x) for x in a))