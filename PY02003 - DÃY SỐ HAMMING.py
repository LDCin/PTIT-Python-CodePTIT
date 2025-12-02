from bisect import bisect_left

t = int(input())

a = []
def generate():
    for i in range(60):
        for j in range(38):
            for k in range(26):
                a.append(2**i * 3**j * 5**k)
generate()
a.sort()


while t > 0:
    n = int(input())
    ans = bisect_left(a, n)
    if ans < len(a) and a[ans] == n:
        print(ans + 1)
    else:
        print("Not in sequence")
    t -= 1