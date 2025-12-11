class NV:
    def __init__(self, id, name, salary, days):
        self.id = id
        self.name = name
        self.salary = salary
        self.days = days
        self.department = None
        self.total_salary = self.salary * self.days * self.solve_id() * 1000

    def __str__(self):
        return f"{self.id} {self.name} {self.department} {self.total_salary}"

    def solve_id(self):
        group = self.id[0]
        year = int(self.id[1:3])
        self.department = department[self.id[-2:]]
        return self.find_value(group, year)

    def find_value(self, group, year):
        for (lo, hi), value in h[group].items():
            if hi is None:
                if year >= lo:
                    return value
            if lo <= year <= hi:
                return value
        return None

h = {
    "A":{
        (1, 3): 10,
        (4, 8): 12,
        (9, 15): 14,
        (16, None): 20
    },
    "B":{
        (1, 3): 10,
        (4, 8): 11,
        (9, 15): 13,
        (16, None): 16
    },
    "C":{
        (1, 3): 9,
        (4, 8): 10,
        (9, 15): 12,
        (16, None): 14
    },
    "D":{
        (1, 3): 8,
        (4, 8): 9,
        (9, 15): 11,
        (16, None): 13
    }
}

n = int(input())
department = {}
for i in range(n):
    tmp = input().split(maxsplit=1)
    department[tmp[0]] = tmp[1]

n = int(input())
nv = []
for i in range(n):
    id = input()
    name = input()
    salary = int(input())
    days = int(input())
    nv.append(NV(id, name, salary, days))

for i in nv:
    print(i)

