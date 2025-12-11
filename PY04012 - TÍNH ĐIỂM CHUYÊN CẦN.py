from collections import Counter


class SinhVien:
    def __init__(self, id, name, grade):
        self.id = id
        self.name = name
        self.grade = grade
        self.ag = 0
        self.note = ''

    def __str__(self):
        return f"{self.id} {self.name} {self.grade} {self.ag} {self.note}"

n = int(input())

a = {}

for i in range(n):
    id = input()
    name = input()
    grade = input()
    a[id] = SinhVien(id, name, grade)

for i in range(n):
    id, ag = input().split()
    tmp = list(ag)
    cnt = Counter(tmp)
    tmp = 10 - cnt["m"] - cnt["v"] * 2
    if tmp <= 0:
        tmp = 0
    a[id].ag = tmp
    if tmp == 0:
        a[id].note = "KDDK"

for i in a:
    print(f"{a[i].id} {a[i].name} {a[i].grade} {a[i].ag} {a[i].note}")