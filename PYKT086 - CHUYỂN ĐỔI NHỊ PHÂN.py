digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def convert_to_b(s):
    ans = ''
    while s != 0:
        ans = digits[s % b] + ans
        s //= b
    return ans

with open("DATA.in", "r", encoding="utf-8") as f:
    t = int(f.readline())
    while t > 0:
        b = int(f.readline())
        s = int(f.readline(), 2)
        print(convert_to_b(s))
        t -= 1
