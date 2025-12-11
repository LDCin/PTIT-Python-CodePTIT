class Rider:
    def __init__(self, name, team, time):
        self.name = name
        self.team = team
        tmp = time.split(":")
        self.time = float(int(tmp[0]) - 6 + float(tmp[1]) / 60)
        self.id = self.init_id()
        self.v = self.velocity()

    def init_id(self):
        ans = ''
        tmp = self.team.split()
        tmp.extend(self.name.split())
        for i in tmp:
            ans += i[0]
        return ans

    def velocity(self):
        return round(120 / self.time)

    def __str__(self):
        return f"{self.id} {self.name} {self.team} {self.v} Km/h"

n = int(input())
a = []
for i in range(n):
    name = input()
    team = input()
    time = input()
    a.append(Rider(name, team, time))

a.sort(key=lambda x: x.time)
for i in a:
    print(i)

