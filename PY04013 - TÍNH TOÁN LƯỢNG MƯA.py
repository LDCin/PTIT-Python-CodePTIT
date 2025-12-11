class Tram:
    def __init__(self, t, st, et, lm):
        self.t = t
        self.st = st
        self.et = et
        self.lm = lm

def to_minutes(time_str):
    h, m = map(int, time_str.split(':'))
    return h * 60 + m

t = int(input())

a = []

while t > 0:
    ten = input()
    st = input()
    et = input()
    lm = int(input())
    a.append(Tram(ten, st, et, lm))
    t -= 1

total_rain = {}
total_time = {}
order = []
for i in a:
    if i.t not in total_rain:
        total_time[i.t] = to_minutes(i.et) - to_minutes(i.st)
        total_rain[i.t] = i.lm
        order.append(i.t)
    else:
        total_rain[i.t] += i.lm
        total_time[i.t] += to_minutes(i.et) - to_minutes(i.st)

for i in range(len(order)):
    ans = total_rain[order[i]] * 60 / total_time[order[i]]
    print(f"T{i + 1:02d} {order[i]} {ans:.2f}")