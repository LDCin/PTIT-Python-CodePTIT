t = int(input())

fib = [0] * 93

def generate_fib():
    fib[0] = 1
    fib[1] = 1
    for i in range(2, 93):
        fib[i] = fib[i - 1] + fib[i - 2]

generate_fib()

while t > 0:
    a, b = map(int, input().split())
    for i in range (a, b):
        print(fib[i], end = ' ')
    print()
    t -= 1
