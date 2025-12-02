s = input()
ans = 0
for i in range(0, len(s), 1):
    if s[i] == '4' or s[i] == '7':
        ans += 1
if ans == 4 or ans == 7:
    print('YES')
else:
    print('NO')
