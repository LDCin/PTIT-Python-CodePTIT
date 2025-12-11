n = int(input())

a = []
while len(a) < n:
    a.extend(list(map(int, input().split())))

ok = False
for i in range(1, max(a)):
    if i not in a:
        ok = True
        print(i)
        a.append(i)

if not ok:
    print("Excellent!")