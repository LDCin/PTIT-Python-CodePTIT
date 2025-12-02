from itertools import permutations

n = int(input())

ans = []

def generate(A, B, C, cur):
    if A == 0 and B == 0 and C == 0:
        ans.append(cur)
        return
    if A > 0:
        generate(A - 1, B, C, cur + 'A')
    if B > 0:
        generate(A, B - 1, C, cur + 'B')
    if C > 0:
        generate(A, B, C - 1, cur + 'C')

for A in range(1, n + 1):
    for B in range(A, n + 1):
        for C in range(B, n + 1):
            L = A + B + C
            if L > n:
                break

            base = 'A' * A + 'B' * B + 'C' * C

            generate(A, B, C, "")

ans.sort(key=lambda x: (len(x), x))

for s in ans:
    print(s)
