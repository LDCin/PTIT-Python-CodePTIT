n = input()

a = set(list(map(int, input().split())))
b = set(list(map(int, input().split())))

if len(a | b) == len(a):
    print("YES")
else:
    print("NO")