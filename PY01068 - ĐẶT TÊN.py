from itertools import combinations

n, k = map(int, input().split())

a = sorted(set(input().split()))

for i in combinations(a, k):
    print(" ".join(i))