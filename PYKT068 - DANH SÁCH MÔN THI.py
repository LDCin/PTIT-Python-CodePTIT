class MonThi:
    def __init__(self, id, name, method):
        self.id = id
        self.name = name
        self.method = method

    def __str__(self):
        return f"{self.id} {self.name} {self.method}"

n = int(input())
a = []
for i in range(n):
    id = input()
    name = input()
    method = input()
    a.append(MonThi(id, name, method))

a.sort(key=lambda x: x.id)
for i in a:
    print(i)