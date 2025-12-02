import string

p = "ABCDEFGHIJKLMNOPQRSTUVWXYZ_."
while True:
    tmp = input()
    if tmp == "0":
        break;
    k, s = tmp.split()
    k = int(k)
    ans = ""
    for i in range(0, len(s)):
        ans += p[(p.index(s[i]) + k) % 28]
    print(ans[::-1])