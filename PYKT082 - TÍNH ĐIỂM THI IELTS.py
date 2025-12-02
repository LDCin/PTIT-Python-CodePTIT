t = int(input())

def ielts_band(x):
    if 39 <= x <= 40: return 9.0
    elif 37 <= x <= 38: return 8.5
    elif 35 <= x <= 36: return 8.0
    elif 33 <= x <= 34: return 7.5
    elif 30 <= x <= 32: return 7.0
    elif 27 <= x <= 29: return 6.5
    elif 23 <= x <= 26: return 6.0
    elif 20 <= x <= 22: return 5.5
    elif 16 <= x <= 19: return 5.0
    elif 13 <= x <= 15: return 4.5
    elif 10 <= x <= 12: return 4.0
    elif 7 <= x <= 9: return 3.5
    elif 5 <= x <= 6: return 3.0
    elif 3 <= x <= 4: return 2.5
    return None

while t > 0:
    r, l, s, w = map(float, input().split())
    r = ielts_band(r)
    l = ielts_band(l)
    x = (r + l + s + w) / 4
    tmp = x % 1
    if tmp < 0.25:
        x = int(x) + 0.0
    elif tmp > 0.75:
        x = int(x) + 1.0
    else:
        x = int(x) + 0.5
    print(x)
    t -= 1