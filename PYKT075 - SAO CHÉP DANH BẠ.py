class Person:
    def __init__(self, date, name, number):
        self.date = date
        self.name = name
        self.number = number

    def __str__(self):
        return f"{self.name}: {self.number} {self.date}"

a = []

with open("SOTAY.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f]

i = 0
n = len(lines)
current_date = ''

while i < n:
    if lines[i].startswith("Ngay"):
        current_date = lines[i][5:]
        i += 1
    else:
        date = current_date
        name = lines[i]
        number = lines[i + 1]
        a.append(Person(date, name, number))
        i += 2

a.sort(key = lambda x: x.name[-1])

with open("DIENTHOAI.txt", "w", encoding="utf-8") as f:
    for i in range(len(a)):
        f.write(str(a[i]))
        if i != len(a) - 1:
            f.write('\n')
