t = int(input())

outside = ['2', '4', '6', '8']
inside = ['0', '2', '4', '6', '8']

ans = []

def generate2():
    for i in outside:
        ans.append(int(i + i))

def generate4():
    for i in outside:
        for j in inside:
            ans.append(int(i + j + j + i))

def generate6():
    for i in outside:
        for j in inside:
            for k in inside:
                ans.append(int(i + j + k + k + j + i))

generate2()
generate4()
generate6()

ans.sort()

while t > 0:
    n = int(input())
    for i in ans:
        if i < n:
            print(i, end = ' ')
    print()
    t -= 1