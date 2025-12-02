import sys

def count_three_sum_indexed(a):
    a.sort()
    n = len(a)
    ans = 0

    for i in range(n - 2):
        l = i + 1
        r = n - 1
        ai = a[i]

        while l < r:
            s = ai + a[l] + a[r]
            if s == 0:
                ans += 1
                l += 1
            elif s < 0:
                l += 1
            else:
                r -= 1

    return ans

data = list(map(int, sys.stdin.buffer.read().split()))
it = iter(data)
t = next(it)
out = []
for _ in range(t):
    n = next(it)
    a = [next(it) for _ in range(n)]
    out.append(str(count_three_sum_indexed(a)))
sys.stdout.write("\n".join(out))
