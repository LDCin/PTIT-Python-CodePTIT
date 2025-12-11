import math
import string
from decimal import Decimal, ROUND_HALF_UP


class SV:
    def __init__(self, id, name, d1, d2, d3):
        self.id = id
        self.name = string.capwords(name)
        self.gpa = math.ceil(((d1 * 3 + d2 * 3 + d3 * 2) / 8) * 100) / 100
        self.rank = 0

    def __str__(self):
        return f"{self.id} {self.name} {self.gpa:.2f} {self.rank}"


n = int(input())

a = []

for i in range(n):
    id = f"SV{i + 1:02d}"
    name = input()
    d1 = float(input())
    d2 = float(input())
    d3 = float(input())
    a.append(SV(id, name, d1, d2, d3))

a.sort(key=lambda x: (-x.gpa, x.id))
for i in range(len(a)):
    if i == 0:
        a[i].rank = 1
    else:
        if a[i].gpa != a[i - 1].gpa:
            a[i].rank = a[i - 1].rank + 1
        else:
            a[i].rank = a[i - 1].rank

for i in a:
    print(i)



