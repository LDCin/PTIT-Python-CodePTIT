s = input()

def convert_to_8(s):
    ans = ''
    res = 0
    cnt = '124'
    idx = 0
    for i in range(len(s) - 1, -1, -1):
        res += int(cnt[idx]) * int(s[i])
        idx += 1
        if idx == 3:
            idx = 0
            ans = str(res) + ans
            res = 0
    if res != 0:
        ans = str(res) + ans
    return ans

print(convert_to_8(s))

