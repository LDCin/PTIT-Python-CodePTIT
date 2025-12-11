t = int(input())

def count_substring(s, p):
    count = 0
    pos = s.find(p)
    while pos != -1:
        count += 1
        pos = s.find(p, pos + len(p))
    return count

while t > 0:
    s = input().strip()
    p = input().strip()
    print(count_substring(s, p))
    t -= 1