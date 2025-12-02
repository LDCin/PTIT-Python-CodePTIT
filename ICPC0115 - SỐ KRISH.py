from math import factorial

t = int(input())

def cal(n):
    tmp = str(n)
    sum = 0
    for i in range(len(tmp)):
        sum += factorial(int(tmp[i]))
    return sum

while t > 0:
    n = input()
    if  cal(n) == int(n):
        print('Yes')
    else:
        print('No')
    t -= 1