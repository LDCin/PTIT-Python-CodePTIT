n = int(input())

a = set()

while n > 0:
    a.add(input())
    n -= 1

print(len(a))