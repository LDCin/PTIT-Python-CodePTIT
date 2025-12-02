class SinhVien:
    def __init__(self, name, task, submit):
        self.name = name
        self.task = task
        self.submit = submit

    def __str__(self):
        return f"{self.name} {self.task} {self.submit}"

n = int(input())

a = []

for i in range(n):
    name = input()
    task, submit = map(int, input().split())
    a.append(SinhVien(name, task, submit))

a.sort(key=lambda x: (-x.task, x.submit, x.name))
for i in a:
    print(i)