import statistics

n = int(input())

a = list(map(float, input().split()))
a.sort()

min_a = a[0]
max_a = a[len(a) - 1]

a = [x for x in a if x != min_a and x != max_a]

print("%.2f" % statistics.mean(a))

