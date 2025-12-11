n, m = map(int, input().split())

def check(n):
    s1 = str(n)
    if len(s1) < 2:
        return False
    s2 = s1[::-1]
    return s1 == s2

a = [list(map(int, input().split())) for _ in range(n)]
pos = {}
max = -1

for i in range(n):
    for j in range(m):
        if check(a[i][j]):
            if a[i][j] > max:
                max = a[i][j]
            if a[i][j] not in pos:
                pos[a[i][j]] = []
            pos[a[i][j]].append(f"Vi tri [{i}][{j}]")

if max != -1:
    print(max)
    for i in pos[max]:
        print(i)
else:
    print("NOT FOUND")
