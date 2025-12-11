while True:
    n = int(input())
    if n == 0:
        break

    a = [0] * n
    for i in range(n):
        a[i] = int(input())

    if len(set(a)) == 1:
        print("BANG NHAU")
        continue

    print(min(a), max(a))