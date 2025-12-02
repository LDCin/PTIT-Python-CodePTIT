import sys

def check(s):
    if len(s) > 0:
        for i in s:
            if i.isalnum():
                return True;
    return False

text = []

for x in sys.stdin.readlines():
    text += x.strip().split()

for i in range(len(text)):
    text[i] = text[i].lower()

ans = []
s = ''
for i in text:
    if i[-1] in '.!?':
        tmp = i[0:-1]
        s += tmp
        if check(s):
            s = s[0][0].upper() + s[1:]
            ans.append(s)
        s = ''
    else:
        s += i + ' '

print('\n'.join(ans))